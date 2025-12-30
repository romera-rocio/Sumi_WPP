from db import SessionLocal, Contact
from whatsapp import send_whatsapp_message

def send_broadcast(message: str):
    db = SessionLocal()
    contacts = db.query(Contact).all()
    for c in contacts:
        send_whatsapp_message(c.phone, message)
