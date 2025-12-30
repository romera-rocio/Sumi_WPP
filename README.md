# Sumi_WPP


# WhatsApp AI SaaS – Customer Support & Promotions Platform

Plataforma **SaaS multi-tenant** para automatizar la atención al cliente y el marketing conversacional por  **WhatsApp** , orientada a  **restaurantes y comercios** .

Cada negocio opera de forma aislada, con su propio contexto, clientes, IA y campañas.

---

## 🧩 Core Features (SaaS)

* WhatsApp AI Assistant por negocio
* Multi-tenant architecture (tenant = negocio)
* Contexto IA configurable por tenant
* Customer inbox unificado
* Difusiones promocionales segmentadas
* Persistencia de conversaciones
* Opt-in implícito (WhatsApp compliant)
* Preparado para billing y planes

---

## 🧠 Arquitectura SaaS

<pre class="overflow-visible! px-0!" data-start="933" data-end="1263"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>WhatsApp Users
     │
     ▼
WhatsApp Cloud API
     │ Webhooks
     ▼
API </span><span>Gateway</span><span></span><span>(Node.js)</span><span>
     │
     ├── Tenant Resolver
     ├── Auth / Rate Limiting
     │
     ├── Conversation Engine
     │     ├── Prompt Builder
     │     ├── OpenAI Client
     │
     ├── Broadcast Engine
     │
     └── Data </span><span>Layer</span><span></span><span>(PostgreSQL)</span><span>
</span></span></code></div></div></pre>

---

## 🏗️ Arquitectura lógica (capas)

### 1. Presentation

* WhatsApp (cliente final)
* Admin Panel (futuro)

### 2. Application Layer

* Webhooks
* Business Rules
* Routing
* Scheduling

### 3. Domain Layer

* Tenants
* Conversations
* Customers
* Campaigns
* AI Context

### 4. Infrastructure

* WhatsApp API
* OpenAI
* Database
* Hosting

---

## 🛠️ Stack Tecnológico

| Capa          | Tecnología           |
| ------------- | --------------------- |
| Runtime       | Node.js 18+           |
| Framework     | Express               |
| IA            | OpenAI API            |
| DB            | PostgreSQL (Supabase) |
| Messaging     | WhatsApp Cloud API    |
| Hosting       | Railway / Render      |
| Scheduler     | Cron / Queue          |
| Auth (futuro) | JWT / API Keys        |

---

## 📁 Estructura del proyecto (SaaS)

<pre class="overflow-visible! px-0!" data-start="1946" data-end="2491"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>src/
│
├── server.js
├── config/
│   ├── env.js
│   └── whatsapp.js
│
├── modules/
│   ├── tenants/
│   │   ├── tenant.model.js
│   │   └── tenant.service.js
│   │
│   ├── customers/
│   │   ├── customer.model.js
│   │   └── customer.service.js
│   │
│   ├── conversations/
│   │   ├── conversation.controller.js
│   │   └── conversation.service.js
│   │
│   ├── ai/
│   │   ├── prompt.builder.js
│   │   └── openai.client.js
│   │
│   └── broadcasts/
│       ├── broadcast.service.js
│
├── routes/
│   └── webhook.routes.js
│
└── utils/
</span></span></code></div></div></pre>

---

## 🧬 Multi-Tenancy Strategy

### Tenant Resolution

Cada mensaje entrante se asocia a un **tenant** usando:

* `phone_number_id`
* o mapping de número WhatsApp → tenant

<pre class="overflow-visible! px-0!" data-start="2668" data-end="2715"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-js"><span><span>tenant = </span><span>getTenantByPhoneId</span><span>(phoneId);
</span></span></code></div></div></pre>

---

## 🗄️ Modelo de datos (PostgreSQL)

### tenants

<pre class="overflow-visible! px-0!" data-start="2771" data-end="2823"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-sql"><span><span>id
name
whatsapp_phone_id
plan
created_at
</span></span></code></div></div></pre>

### customers

<pre class="overflow-visible! px-0!" data-start="2839" data-end="2889"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-sql"><span><span>id
tenant_id
phone
first_seen
last_seen
</span></span></code></div></div></pre>

### conversations

<pre class="overflow-visible! px-0!" data-start="2909" data-end="2972"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-sql"><span><span>id
tenant_id
customer_id
direction
message
</span><span>timestamp</span><span>
</span></span></code></div></div></pre>

### broadcasts

<pre class="overflow-visible! px-0!" data-start="2989" data-end="3048"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-sql"><span><span>id
tenant_id
message
segment
scheduled_at
status
</span></span></code></div></div></pre>

---

## 🧠 IA – Prompt dinámico por tenant

<pre class="overflow-visible! px-0!" data-start="3094" data-end="3331"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(--spacing(9)+var(--header-height))] @w-xl/main:top-9"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-txt"><span><span>You are the virtual assistant of {{business_name}}.

Business info:
- Hours: {{hours}}
- Address: {{address}}
- Menu: {{menu}}
- Payments: {{payments}}

Rules:
- Short answers
- Do not hallucinate
- Escalate to human if unsure
</span></span></code></div></div></pre>

Cada tenant tiene su propio  **context store** .

---

## 🔄 Flujo de mensaje (end-to-end)

1. Cliente escribe por WhatsApp
2. Webhook recibe evento
3. Se identifica tenant
4. Se identifica cliente
5. Se construye prompt dinámico
6. OpenAI responde
7. Se guarda conversación
8. Se responde por WhatsApp

---

## 📢 Broadcast Engine

* Segmentación:
  * All customers
  * Active
  * Inactive
* Scheduling
* Rate-limit safe
* WhatsApp policy compliant

---

## 🔐 Seguridad y Control

* Rate limiting por tenant
* Token validation
* Logging
* Anti-loop protection
* Prompt hardening

---

## 📈 Escalabilidad

Preparado para:

* Colas (BullMQ / SQS)
* Workers
* Horizontal scaling
* Feature flags por plan

---

## 💳 Monetización (SaaS-ready)

* Free / Trial
* Basic
* Pro

Features activables por plan:

* Número de conversaciones
* Difusiones
* IA avanzada
* Historial

---

## 🧪 Estado del proyecto

**SaaS MVP – Arquitectura productiva, lista para crecer**

---

## 🛣️ Roadmap

* Auth + Admin Panel
* Billing automático
* Multi-idioma
* Analytics
* Templates aprobados WhatsApp
* Integración pagos

---

## ⚠️ Compliance

* WhatsApp Business Policies
* Opt-in implícito
* Data isolation por tenant
* Logs auditables
