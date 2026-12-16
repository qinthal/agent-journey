#ada BERAPA jenis SHIP MODE yang BERBEDA dan APA SAJA?

import os
import json
import sqlite3
from dotenv import load_dotenv
import anthropic

load_dotenv()

if not os.getenv("ANTHROPIC_API_KEY"):
    raise SystemExit("Key belum terbaca. Cek file .env ada di folder ini.")

client = anthropic.Anthropic()
MODEL = "claude-haiku-4-5-20251001"
DB = "data/superstore.db"

def run_sql(query):
    if not query.strip().upper().startswith("SELECT"):
        return "Ditolak: hanya query SELECT yang boleh."

    try:
        conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
        cursor = conn.cursor()
        cursor.execute(query)
        kolom = [d[0] for d in cursor.description]
        hasil = cursor.fetchall()
        conn.close()
        return json.dumps({"kolom": kolom, "baris": hasil})
    except sqlite3.Error as e:
        return f"Error SQL: {e}"

tool_sql = {
    "name": "run_sql",
    "description": (
        "Menjalankan satu query SQL SELECT (SQLite) pada database superstore "
        "dan mengembalikan nama kolom serta baris hasilnya. hanya SELECT. "
        "Kolom yang namanya mengandung spasi atau '-' wajib ditulis dengan kutip ganda."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "Satu query SQL SELECT yang valid untuk SQLite."
            }
        },
        "required": ["query"]
    }
}

SKEMA = """Kamu analis data. Jawab pertanyaan dengan memanggil tool run_sql.
Database SQLite berisi satu tabel:

tabel: superstore (
	"Row ID"	INTEGER,
	"Order ID"	TEXT,
	"Order Date"	TEXT    (YYYY-MM-DD),
	"Ship Date"	TEXT (YYYY-MM-DD),
	"Ship Mode"	TEXT,
	"Customer ID"	TEXT,
	"Customer Name"	TEXT,
	"Segment"	TEXT,
	"Country"	TEXT,
	"City"	TEXT,
	"State"	TEXT,
	"Postal Code"	INTEGER,
	"Region"	TEXT,
	"Product ID"	TEXT,
	"Category"	TEXT,
	"Sub-Category"	TEXT,
	"Product Name"	TEXT,
	"Sales"	REAL,
	"Quantity"	INTEGER,
	"Discount"	REAL    (discount berupa desimal, desimal 0 sampai 0.8, bukan persen),
	"Profit"	REAL,
	"tahun"	INTEGER (kolom berisi tahun dari "Order Date")
)
kolom yang mengandung spasi atau "-" wajib ditulis dengan kutip ganda.
Jangan menebak angka; selalu ambil dari hasil query."""

pertanyaan = "Ada berapa jenis Ship Mode yang berbeda, dan apa saja?"
messages = [{"role": "user", "content": pertanyaan}]

response = client.messages.create(
    model=MODEL,
    max_tokens=500,
    system=SKEMA,
    tools=[tool_sql],
    messages=messages
)
print("stop_reason 1:", response.stop_reason)

blok_tool = None
for blok in response.content:
    if blok.type == "tool_use":
        blok_tool = blok

if blok_tool is None:
    print("Claude tidak memanggil tool:", response.content[0].text)
else:
    query = blok_tool.input["query"]
    print("SQL dari Claude:", query)
    hasil = run_sql(query)
    print("Hasil:", hasil)

    messages.append({"role": "assistant", "content": response.content})
    messages.append({
        "role": "user",
        "content": [{
            "type": "tool_result",
            "tool_use_id": blok_tool.id,
            "content": hasil,
        }]
    })

    response2 = client.messages.create(
        model=MODEL,
        max_tokens=500,
        system=SKEMA,
        tools=[tool_sql],
        messages=messages,
    )
    print("stop_reason 2:", response2.stop_reason)
    print("Hasil akhir:", response2.content[0].text)