import requests

# === CONFIGURACIÓN ===
TOKEN = "EAAUt0hJDj0MBQatOzdzZCDo5LZCZBl4uKUNoTVBXI60AWGrZCvNn91UX9vSS2tHbPRxfYmyIQozQu4m6H0UC0hZAJAdCcjw1ylg4SkW4NhXZBRzaI3b6fmUKfdCZAtbjrEsZAyStR9sZAK6IUrn80WwBFVZCDPabCvyRSZAehJEEyEql7mJLu80z6j6lQtacgJBjMmmIoc5zoJLO92jIvkjKN6ZC0MQghIawcZAKZCzUxKn7PL1pUGqmDZAjRZBUOCbQ7ShGKepCWLGOzisAmRVdUxcGTosXX8EuDJA7XH0PKwZDZD"
PHONE_NUMBER_ID = "881511711720963"
TO_PHONE = "543513728287"

URL = f"https://graph.facebook.com/v22.0/{PHONE_NUMBER_ID}/messages"

# === HEADERS ===
headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

# === BODY ===
payload = {
    "messaging_product": "whatsapp",
    "to": "543513728287",
    "type": "template",
    "template": {
        "name": "hello_world",
        "language": {
            "code": "en_US"
        }
    }
}

# === REQUEST ===
response = requests.post(URL, headers=headers, json=payload)

# === RESULTADO ===
print("Status:", response.status_code)
print("Response:", response.json())
