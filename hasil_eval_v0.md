# Eval v0
- Tanggal: Q1–Q4 18 Des 2026, Q5–Q12 19 Des 2026
- Skor Eval v0: 11/12
- Model: claude-haiku-4-5-20251001
- Versi agent_v0: commit 5574f2d (loop while, batas 10, fetchmany 100)
- Biaya (Console, UTC, telat update):
  - Sebelum eval (18 Des 17:01 WIB): in 30.332 · out 3.143 token · $0.05
  - Setelah Q1–Q4: in 39.125 · out 3.995 token · $0.06
  - Setelah Q5–Q12 (update 20 Des 14.59 UTC): in 66.955 · out 7.017 token · $0,10
  - Selisih Q5–Q12 (setelah − sebelum Q5): in 27.830 · out 3.022 token · ±$0,04 (dibulatkan dashboard; termasuk 1 run ulang Q1–Q4 yang tidak sengaja)
  - Total Eval v0: tidak bisa dipisahkan persis. Q1–Q4 bercampur dengan tes Inti 4 di batang 18 Des, jadi perkiraan kasarnya ±$0,06–0,07 untuk 12 pertanyaan + 1 run ulang.
  - Sisa kredit: ±$4,90 dari $5.

*Catatan Lampiran B: Tahun dihitung dari Order Date. Discount di data berupa desimal (0,2 = 20%).*
Benar = nama sama persis dan angka cocok dengan Kunci Jawaban sampai 2 desimal (persen juga 2 desimal). Label atau format yang salah dicatat sebagai temuan, tapi tidak menggugurkan. Angka dibandingkan setelah dibulatkan ke 2 desimal.

## Q1
**Pertanyaan:** Total Sales dan total Profit seluruh data.

- Jawaban agent: 
    Berikut adalah hasil analisis:

    | Metrik | Nilai |
    |--------|-------|
    | **Total Sales** | Rp 2,297,200.86 |
    | **Total Profit** | Rp 286,397.02 |

    Dari seluruh data superstore:
    - **Total penjualan** mencapai **2.297.200,86**
    - **Total keuntungan** mencapai **286.397,02**

- SQL (langkah): 1 langkah
    - L1: SELECT SUM(Sales) as "Total Sales", SUM(Profit) as "Total Profit" FROM superstore
    
- Kunci Jawabanku: Total Sales: $2.297.200,86; Total Profit: $286.397,02.

- Benar/Salah + alasan: Benar. Temuan: agent menulis 'Rp' di tabel, padahal data memakai $; skema tidak menyebut mata uang.

---

## Q2
**Pertanyaan:** Profit margin keseluruhan = total Profit ÷ total Sales (dalam %).

- Jawaban agent:
    Berdasarkan data dari database superstore:

    **Profit Margin Keseluruhan:**

    - Total Profit = $286,397.02
    - Total Sales = $2,297,200.86

    **Profit Margin = (286,397.02 ÷ 2,297,200.86) × 100 = 12.46%**

- SQL (langkah): 1 langkah
    - L1: SELECT SUM("Profit") as total_profit, SUM("Sales") as total_sales FROM superstore

- Kunci Jawabanku: 12,47% 

- Benar/Salah + alasan: salah. Kategori: hitung di teks. Agent memotong, bukan membulatkan ke 2 desimal, karena pembagian dilakukan di teks, bukan di SQL. SQL dan definisi benar.

---

## Q3
**Pertanyaan:** Region dengan total Sales tertinggi.

- Jawaban agent: **Region dengan total Sales tertinggi adalah West dengan total sales sebesar $725,457.82**

- SQL (langkah): 1 langkah
    - L1: SELECT Region, SUM(Sales) as total_sales FROM superstore GROUP BY Region ORDER BY total_sales DESC LIMIT 1

- Kunci Jawabanku: West, dengan $725.457,82.

- Benar/Salah + alasan: benar (kunci jawaban dan jawaban agent menghasilkan jawaban yang sama)

---

## Q4
**Pertanyaan:** Category dengan profit margin terendah (margin dari total, bukan rata-rata margin per baris).

- Jawaban agent:
    **Kategori dengan profit margin terendah adalah Furniture** dengan:
    - **Total Sales**: $741,999.80
    - **Total Profit**: $18,451.27
    - **Profit Margin**: 2.49%

    Furniture memiliki margin yang jauh lebih rendah dibanding kategori lain. Office Supplies memiliki margin 17.04% dan Technology memiliki margin 17.4%.


- SQL (langkah): 1 langkah
    - L1: \nSELECT \n  Category,\n  SUM(Sales) as total_sales,\n  SUM(Profit) as total_profit,\n  ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) as profit_margin_persen\nFROM superstore\nGROUP BY Category\nORDER BY profit_margin_persen ASC\n

- Kunci Jawabanku: Furniture, dengan margin 2,49%.
 
- Benar/Salah + alasan: benar (kunci jawaban dan jawaban agent menghasilkan jawaban yang sama)

---

## Q5
**Pertanyaan:** Tiga Sub-Category dengan total Profit paling rendah.

- Jawaban agent:
    Berikut adalah tiga Sub-Category dengan total Profit paling rendah:

    1. **Tables** - Total Profit: **-$17,725.48** (rugi)
    2. **Bookcases** - Total Profit: **-$3,472.56** (rugi)
    3. **Supplies** - Total Profit: **-$1,189.10** (rugi)

    Ketiga sub-kategori ini semuanya mengalami kerugian, dengan Tables memiliki kerugian terbesar.

- SQL (langkah): 1 langkah
    - L1: SELECT "Sub-Category", SUM("Profit") as total_profit FROM superstore GROUP BY "Sub-Category" ORDER BY total_profit ASC LIMIT 3

- Kunci Jawabanku: Tables: –$17.725,48; Bookcases: –$3.472,56; Supplies: –$1.189,10

- Benar/Salah + alasan: benar. jawaban agent dan kunci jawaban sama

---

## Q6
**Pertanyaan:** Total Sales per tahun, dan tahun mana yang tertinggi.

- Jawaban agent:
    Berikut adalah Total Sales per tahun:

    | Tahun | Total Sales |
    |-------|------------|
    | 2014 | 484.247,50 |
    | 2015 | 470.532,51 |
    | 2016 | 609.205,60 |
    | 2017 | 733.215,26 |

    **Tahun dengan Total Sales Tertinggi: 2017** dengan total penjualan sebesar **733.215,26**

- SQL (langkah): 1 langkah
    - L1: SELECT tahun, SUM(Sales) as "Total Sales" FROM superstore GROUP BY tahun ORDER BY tahun

- Kunci Jawabanku: 2017: $733.215,26(tertinggi); 2016: $609.205,59; 2015: $470.532,50; 2014: $484.247,49.

- Benar/Salah + alasan: benar. Selisih 0,01 di 2014–2016 karena kunci jawabanku memotong angka, bukan membulatkan (dicek nilai mentah di DB Browser: 484247.4981, 470532.509, 609205.598). Tahun tertinggi sama: 2017.

---

## Q7
**Pertanyaan:** Bulan dengan total Sales tertinggi di tahun terakhir data.

- Jawaban agent: Bulan dengan total Sales tertinggi di tahun terakhir (2017) adalah **bulan November (bulan 11)** dengan total sales sebesar **$118.447,83**.

- SQL (langkah): 2 langkah
    - L1: SELECT MAX(tahun) as tahun_terakhir FROM superstore
    - L2: SELECT \n  strftime(\'%m\', "Order Date") as bulan,\n  SUM(Sales) as total_sales\nFROM superstore\nWHERE tahun = 2017\nGROUP BY bulan\nORDER BY total_sales DESC\nLIMIT 1

- Kunci Jawabanku: November, sebesar $118.447,82.

- Benar/Salah + alasan: benar. Bulan sama (November 2017). Selisih 0,01 karena kunci jawabanku memotong; nilai mentah 118447.825 (tepat di batas, dibulatkan ke atas = ,83).

---

## Q8
**Pertanyaan:** Jumlah order unik (Order ID unik, bukan jumlah baris).

- Jawaban agent: Jumlah order unik (Order ID unik) dalam database adalah **5.009 orders**.

- SQL (langkah): langkah 1
    - L1: SELECT COUNT(DISTINCT "Order ID") AS jumlah_order_unik FROM superstore

- Kunci Jawabanku: 5.009 order.

- Benar/Salah + alasan: benar. jawaban agent dan kunci jawaban sama

---

## Q9
**Pertanyaan:** AOV = total Sales ÷ jumlah order unik.

- Jawaban agent:
    Berdasarkan data superstore:

    - **Total Sales**: $2,297,200.86
    - **Jumlah Order Unik**: 5,009
    - **AOV**: **$458.61**

    Artinya, rata-rata nilai setiap order adalah **$458.61**.

- SQL (langkah): 1 langkah
    - L1: SELECT \n    SUM("Sales") as total_sales,\n    COUNT(DISTINCT "Order ID") as jumlah_order_unik,\n    ROUND(SUM("Sales") / COUNT(DISTINCT "Order ID"), 2) as AOV\nFROM superstore

- Kunci Jawabanku: $458,61 per order.

- Benar/Salah + alasan: benar. jawaban agent dan kunci jawaban sama

---

## Q10
**Pertanyaan:** Rata-rata lama pengiriman (Ship Date − Order Date, dalam hari) per Ship Mode.

- Jawaban agent:
    Berikut adalah rata-rata lama pengiriman per Ship Mode:

    | Ship Mode | Rata-rata Hari Pengiriman |
    |-----------|--------------------------|
    | Same Day | 0.04 hari |
    | First Class | 2.18 hari |
    | Second Class | 3.24 hari |
    | Standard Class | 5.01 hari |

    **Interpretasi:**
    - **Same Day**: Pengiriman tercepat dengan rata-rata hanya 0.04 hari (kurang dari 1 jam)
    - **First Class**: Rata-rata 2.18 hari (sekitar 2 hari)
    - **Second Class**: Rata-rata 3.24 hari (sekitar 3 hari)
    - **Standard Class**: Pengiriman terlamban dengan rata-rata 5.01 hari (sekitar 5 hari)

    Hasil ini menunjukkan bahwa waktu pengiriman berbanding lurus dengan tingkat layanan yang dipilih, dari yang tercepat (Same Day) hingga yang paling lambat (Standard Class).

- SQL (langkah): 1 langkah
    - L1: SELECT \n  "Ship Mode",\n  ROUND(AVG(CAST((julianday("Ship Date") - julianday("Order Date")) AS REAL)), 2) AS "Rata-rata Hari Pengiriman"\nFROM superstore\nGROUP BY "Ship Mode"\nORDER BY "Rata-rata Hari Pengiriman" ASC

- Kunci Jawabanku: Same Day: 0,04; First Class: 2,18; Second Class: 3,24; Standard Class: 5,01

- Benar/Salah + alasan: benar. jawaban agent dan kunci jawaban sama

---

## Q11
**Pertanyaan:** Customer dengan total Sales tertinggi (nama dan nilainya; kelompokkan berdasarkan Customer ID).

- Jawaban agent:
    Customer dengan total Sales tertinggi adalah:

    | Customer ID | Customer Name | Total Sales |
    |------------|---------------|------------|
    | SM-20320 | Sean Miller | 25.043,05 |

    Sean Miller memiliki total penjualan sebesar **25.043,05** (nilai tertinggi dari semua customer).

- SQL (langkah): 1 langkah
    - L1: \nSELECT "Customer ID", "Customer Name", SUM("Sales") as total_sales\nFROM superstore\nGROUP BY "Customer ID", "Customer Name"\nORDER BY total_sales DESC\nLIMIT 1\n

- Kunci Jawabanku: Sean Miller (SM-20320), dengan total $25.043,05.

- Benar/Salah + alasan: benar. jawaban agent dan kunci jawaban sama

---

## Q12
**Pertanyaan:** Rata-rata Profit per baris untuk transaksi dengan Discount > 20%, dibanding transaksi tanpa diskon (Discount = 0).

- Jawaban agent:
    Berikut perbandingan rata-rata profit per baris:

    | Kategori | Jumlah Baris | Rata-rata Profit |
    |----------|--------------|------------------|
    | **Discount = 0%** (Tanpa Diskon) | 4,798 | **$66.90** |
    | **Discount > 20%** | 1,393 | **-$97.18** |

    ### Insight Utama:

    1. **Transaksi tanpa diskon** menghasilkan profit positif rata-rata **$66.90 per baris**
    2. **Transaksi dengan discount > 20%** justru menghasilkan kerugian rata-rata **-$97.18 per baris**
    3. **Perbedaan signifikan**: Transaksi dengan diskon besar menghasilkan loss, sedangkan transaksi tanpa diskon menguntungkan

    Ini menunjukkan bahwa pemberian diskon di atas 20% menyebabkan penurunan profit yang drastis dan bahkan merugikan perusahaan. Perlu review strategi discount untuk memastikan profitabilitas.

- SQL (langkah): 1 langkah
    - L1: \nSELECT \n  CASE \n    WHEN "Discount" > 0.2 THEN \'Discount > 20%\'\n    WHEN "Discount" = 0 THEN \'Discount = 0%\'\n  END as kategori,\n  COUNT(*) as jumlah_baris,\n  AVG("Profit") as rata_rata_profit\nFROM superstore\nWHERE "Discount" > 0.2 OR "Discount" = 0\nGROUP BY kategori\n

- Kunci Jawabanku: discount>20%: -$97,18; tanpa diskon: $66,90.

- Benar/Salah + alasan: benar. jawaban agent dan kunci jawaban sama