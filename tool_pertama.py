#Soal:
#Buat tool_pertama.py dengan TOOL BERNAMA calculator (operasi add, subtract, multiply, divide).
#Kirim pertanyaan ke Claude lewat DUA PANGGILAN API: panggilan pertama membawa tool, panggilan kedua membawa hasil tool sebagai tool_result.
#CETAK JAWABAN AKHIR CLAUDE (kalimat), BUKAN SEKEDAR hasil hitungan.
#Kalau Claude TIDAK MEMEKAI TOOL, CETAK jawabannya LALU BERENTI.
#Model: claude-haiku-4-5-20251001. .env tidak boleh ikut ke GitHub.


import os 
from dotenv import load_dotenv
import anthropic

load_dotenv()

if not os.getenv("ANTHROPIC_API_KEY"):
    raise SystemExit("Key belum terbaca")

client = anthropic.Anthropic()

def calculator(operation, operand1, operand2):
    if operation == "add":
        return operand1 + operand2
    elif operation == "subtract":
        return operand1 - operand2
    elif operation == "multiply":
        return operand1 * operand2
    elif operation == "divide":
        if operand2 == 0:
            raise ValueError("Cannot divide by 0")
        return operand1 / operand2
    else:
        raise ValueError(f"unsuported operation: {operation}")

calculator_tool = {
    "name": "calculator",
    "description": "simple calculator that performs basic arithmatics",
    "input_schema": {
        "type": "object",
        "properties": {
            "operation": {
                "type": "string",
                "enum": ["add", "subtract", "multiply", "divide"],
                "description": "the arithmatic opertion to perform"
            },
            "operand1": {
                "type": "number",
                "description": "the first operand"
            },
            "operand2": {
                "type": "number",
                "description": "the second operand"
            }
        },
        "required": ["operation", "operand1", "operand2"]
    }
}


def claude_calculator(prompt):
    messages = [{"role": "user", "content": prompt}]
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=messages,
        tools=[calculator_tool]
    )

    if response.stop_reason != "tool_use":
        print(response.content[0].text)
        return

    tool_use = response.content[-1]
    result = calculator(tool_use.input["operation"],
                        tool_use.input["operand1"],
                        tool_use.input["operand2"])

    messages.append({"role": "assistant", "content": response.content})
    messages.append({
        "role": "user",
        "content": [{
            "type": "tool_result",
            "tool_use_id": tool_use.id,
            "content": str(result)
        }]
    })

    response2 = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=messages,
        tools=[calculator_tool]
    )
    print(response2.content[0].text)

claude_calculator("What is 1984135 * 9343116?")
print()
claude_calculator("Tell me a joke")
print()
claude_calculator("What is 10 divided by 0?")