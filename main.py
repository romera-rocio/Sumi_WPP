from fastapi import FastAPI, Request
import os
from webhook import handle_message

app = FastAPI()

@app.get("/webhook")
async def verify(
    hub_mode: str,
    hub_challenge: str,
    hub_verify_token: str
):
    if hub_verify_token == os.getenv("VERIFY_TOKEN"):
        return int(hub_challenge)
    return "Error de verificación"

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    if "messages" in data["entry"][0]["changes"][0]["value"]:
        await handle_message(data)
    return {"status": "ok"}
