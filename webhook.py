from fastapi import Request
from db import SessionLocal, Contact, Message
from whatsapp import send_whatsapp_message
from openai_service import get_ai_response

def is_human_request(text: str) -> bool:
    return "humano" in text.lower() or "persona" in text.lower()

async def handle_message(data: dict):
    message = data["entry"][0]["changes"][0]["value"]["messages"][0]
    phone = message["from"]
    text = message["text"]["body"]

    db = SessionLocal()

    contact = db.query(Contact).filter(Contact.phone == phone).first()
    if not contact:
        contact = Contact(phone=phone)
        db.add(contact)

    contact.last_message = text

    db.add(Message(phone=phone, text=text, direction="in"))
    db.commit()

    if is_human_request(text):
        reply = "Enseguida te atiende alguien 👋"
    else:
        reply = get_ai_response(text)

    send_whatsapp_message(phone, reply)
    db.add(Message(phone=phone, text=reply, direction="out"))
    db.commit()
