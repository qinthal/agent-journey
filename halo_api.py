import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

if not os.getenv("ANTHROPIC_API_KEY"):
    raise SystemExit("Key belum terbaca. Cek file .env ada di folder ini.")

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    max_tokens=200,
    messages=[
        {"role": "user", "content": "Halo! Jelaskan apa itu API dalam 2 kalimat."}
    ]
)

print(response.content[0].text)
print("Token input :", response.usage.input_tokens)
print("Token output:", response.usage.output_tokens)
print("Stop reason:", response.stop_reason)