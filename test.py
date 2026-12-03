import socket
socket.has_ipv6 = False

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("LLM_API_KEY"),
    timeout=30.0,
)

resp = client.chat.completions.create(
    model="gemini-3.5-flash-lite",
    messages=[{"role": "user", "content": "Say hello in one line"}],
)

print(resp.choices[0].message.content)