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
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    cur = conn.cursor()

    try:
        cur.execute(query)
        kolom = [d[0] for d in cur.description]
        hasil = cur.fetchmany(100)
        return json.dumps({"kolom": kolom, "baris": hasil})
    except sqlite3.Error as e:
        return f"Error SQL: {e}"
    finally:
        conn.close()

tool_sql = {
    "name": "run_sql",
    "description": (
        "Menjalankan satu query SQL SELECT (SQLite) pada database superstore "
        "dan mengembalikan nama kolom serta baris hasilnya. Hanya SELECT. "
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
	"Discount"	REAL    (discount berupa desimal 0 sampai 0.8, bukan persen),
	"Profit"	REAL,
	"tahun"	INTEGER (kolom berisi tahun dari "Order Date")
)
kolom yang mengandung spasi atau "-" wajib ditulis dengan kutip ganda.
Jangan menebak angka; selalu ambil dari hasil query.
Hasil query dibatasi 100 baris, jadi gunakan agregat (COUNT, SUM, GROUP BY) untuk menghitungnya."""

# LOOP: WHILE stop_reason == "tool_use"
# BATAS 10 LANGKAH, kalau habis CETAK pesan
# AMBIL SEMUA blok tool_use pakai FOR + IF (bukan content[-1])
# CETAK SQL tiap langkah
# ERROR SQL dikirim balik sebagai tool_result, BUKAN crash

MAKS_LANGKAH = 10

def tanya_agent(pertanyaan):
    messages = [{"role": "user", "content": pertanyaan}]
    langkah = 0
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=SKEMA,
        tools=[tool_sql],
        messages=messages
    )

    while response.stop_reason == "tool_use":
        langkah += 1
        if langkah > MAKS_LANGKAH:
            return "batas 10 langkah sudah tercapai."
        messages.append({"role": "assistant", "content": response.content})
        hasil_semua = []
        for blok in response.content:
            if blok.type == "tool_use":
                print(f"[langkah {langkah}] {blok.name} {blok.input}")
                hasil = run_sql(blok.input["query"])
                hasil_semua.append({
                    "type": "tool_result",
                    "tool_use_id": blok.id,
                    "content": hasil
                })
        messages.append({"role": "user", "content": hasil_semua})
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=SKEMA,
            tools=[tool_sql],
            messages=messages
        )
    for blok in response.content:
        if blok.type == "text":
            return blok.text
    return "Tidak ada jawaban teks"

#Q-A: berapa JUMLAH BARIS yang SHIP MODE nya "SAME DAY"
print(tanya_agent("""Berapa jumlah baris yang Ship Mode-nya "Same Day"?"""))
print()

#Q-B: Sub category yang TOTAL Quantity PALING BESAR? dan dari sub category tersebut berapa baris yang PROFIT nya NEGATIF
print(tanya_agent("Sub-Category apa yang total Quantity-nya paling besar? Dari Sub-Category itu, berapa baris yang Profit-nya negatif?"))
print()

#Q-C: TOTAL "Shipping Cost" untuk region WEST
print(tanya_agent("""Berapa total "Shipping Cost" untuk Region West?"""))