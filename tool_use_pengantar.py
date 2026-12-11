import os
from dotenv import load_dotenv
import anthropic

load_dotenv()

if not os.getenv("ANTHROPIC_API_KEY"):
    raise SystemExit("Key belum terbaca. Cek file .env ada di folder ini.")

client = anthropic.Anthropic()

#Step 1: Provide Claude with tools and a user prompt (API request)
tool_definition = {
    "name": "get_stock_price",
    "description": "Retrieves the current stock price for a given company",
    "input_schema": {
        "type": "object",
        "properties": {
            "company":{
                "type": "string",
                "description": "The company name to fetch stock data for"
            }
        },
        "required": ["company"]
    }
}

#Step 2: Claude uses a tool (API response)
response = client.messages.create(
    model="claude-haiku-4-5-20251001",
    messages=[
        {"role": "user", "content": "How many shares of General Motors can i buy with $500?"}
    ],
    max_tokens=500,
    tools=[tool_definition]
)

print("Stop reason:", response.stop_reason)
print(response.content)