from openai import OpenAI
import os
from prompts import BUSINESS_CONTEXT

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_ai_response(user_message: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        temperature=0.3,
        messages=[
            {"role": "system", "content": BUSINESS_CONTEXT},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content
s