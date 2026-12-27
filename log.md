# Log Mingguan

## Minggu 1 (12–18 Okt 2026)
- Jam terpakai: 9,8 jam
- Yang dipelajari: Agregasi bersyarat (SUMIFS/COUNTIFS/AVERAGEIFS), Pivot Table, dan basic excel
- Yang bikin stuck (dan bagaimana keluar): salah prompt: awalnya bilang ke Claude aku udah bisa Excel, jadi materinya terlalu cepat. Keluar dengan jujur bilang mulai dari nol → rencana direvisi ke Excel inti + contoh lengkap.
- Skor eval terbaru (kalau ada): Tes claude 12/12 (kunci jawaban 12/12 terisi)
- Ide bisnis minggu ini: belum ada
- Target minggu depan: Python dari nol: sertifikat Kaggle Intro to Programming, Kaggle Python 1–3, gambar loop agent di repo.

## Minggu 2 (19–25 Okt 2026)
- Jam terpakai: 12,9 jam
- Yang dipelajari: Selesai Kaggle Intro to Programming (lesson 1–5) dan dapat sertifikatnya. Kaggle Python lesson 1–3 (syntax, variable assignment, calling dan define function, getting help, booleans dan conditionals). Baca artikel Anthropic "Building effective agents" dan gambar loop agent: pertanyaan → model → minta tool → kode jalankan tool → hasil kembali ke model → jawaban akhir.
- Yang bikin stuck (dan bagaimana keluar): Bingung istilah query dan tool waktu menggambar loop agent. Keluar dengan minta contoh lengkap, lalu gambar versiku sendiri. Foto dari iPhone formatnya HEIC, jadi diubah ke JPEG lewat Preview sebelum diupload ke GitHub.
- Skor eval terbaru (kalau ada): belum ada
- Ide bisnis minggu ini: belum ada
- Target minggu depan: Python lesson 4–7 + sertifikat Python (ringan, jelang UTS). Kamis–Jumat libur untuk persiapan UTS.

## Minggu 3 dan 4 (26 Okt - 8 Nov 2026) - UTS (Minggu minimum)
- Jam terpakai: 1,85 jam
- Yang dipelajari: Kaggle Python lesson 4 (lists)
- catatan: fokus belajar untuk UTS

## Minggu 5 (9 - 15 Nov)
- Jam terpakai: 10 jam
- yang dipelajari:
  - Python 5 (for loop + list comprehension), Python 6 (string mutable, dictionary key-value, fungsi bisa dipanggil lagi), Python 7 (module, submodule, library eksternal; yang dipanggil pakai () cuma fungsinya).
  - Latihan ringkasan list of dict: loop tiap dict, ambil nilai pakai t["key"], jumlahkan pakai +=, hitung margin sekali di luar loop dari total profit ÷ total sales, filter pakai if di dalam loop.
  - For loop butuh wadah yang dibuat sebelum loop: += 1 menghitung banyaknya data, += p menjumlahkan nilainya.
  - Dict lewat loop ("kelompokkan lalu jumlahkan") dan review pivot table Excel.
- Yang bikin stuck (dan bagaimana keluar): tes diagnosa Python 2/7. Nyangkut di for loop + penghitung, lupa simpan hasil ke variabel (penghitung, dict), dan ( ) vs [ ]. Keluar: contoh lengkap, lalu tulis ulang sendiri 5a dan soal 6 sampai beres. Jangan pakai nama variabel sama untuk dua loop bersarang.
- Skor eval terbaru (kalau ada): belum ada eval agent. Tes diagnosa Python 2/7 ✅ (13 Nov).
- ide bisnis minggu ini: belum ada
- Target minggu depan: Minggu 6 (Level 20, ±20 jam): SQLBolt 1–12, Superstore ke SQLite, 12 pertanyaan via SQL, Checkpoint 1 (batas Min 22 Nov). Pemanasan Python 20' Sel–Rab.

## Minggu 6 (16–22 Nov 2026)
- Jam terpakai (level 20 / 17 / 15): 11,73 jam (Level 20)
- Tugas inti selesai (x/5): 5/5
- Cuti dipakai minggu ini / tabungan cuti: 0 / 1
- Level minggu depan: 17
- Yang dipelajari: SQLBolt 1–12 (SELECT, WHERE, ORDER BY, JOIN, NULL, GROUP BY, HAVING). Superstore masuk SQLite dan Kunci Jawaban SQL 12/12 cocok dengan Excel; answer_key.sql di repo. Hal baru: kolom bersimbol pakai kutip ganda, strftime untuk tahun/bulan, COUNT(DISTINCT) untuk order unik, julianday() untuk selisih tanggal. WHERE menyaring baris sebelum dikelompokkan, HAVING menyaring kelompok sesudahnya. Python: tes dict per region dengan loop + += lulus tanpa bantuan; menggabungkan dua dict per kunci dan .values() dipelajari lewat contoh. Margin total (total profit ÷ total sales) ≠ rata-rata margin per region, karena rata-rata menganggap semua region sama berat, jadi region kecil dengan margin tinggi menarik angkanya ke atas.
- Yang bikin stuck (dan bagaimana keluar): Sering salah baca detail soal (>= vs >, ORDER BY lupa, tertinggi vs terendah di Q5). Keluar: tulis soal sebagai komentar dulu dan garis bawahi kata kuncinya sebelum menulis query. Tanggal teks langsung dikurangi → hasilnya selisih tahun; keluar: pakai julianday().
- Skor eval terbaru (kalau ada): — (eval mulai Minggu 13)
- Ide bisnis minggu ini: belum ada
- Target minggu depan: Minggu 7 (Level 17): setup Mac (Terminal, Python, VS Code, git, venv) + Kaggle Pandas 1–3 + script baca_superstore.py dengan Q1–Q2.

## Minggu 7 (23–29 Nov 2026)
- Jam terpakai (level 17): 13,2 jam (Sen 2 · Sel 1,5 · Rab 2,5 · Kam 2,5 · Jum 1 · Sab 3,7)
- Tugas inti selesai (x/5): 5/5
- Cuti dipakai minggu ini / tabungan cuti: 0 / tabungan 2
- Level minggu depan: 17 (naik ke 20 kalau Minggu 8 juga 5/5)
- Yang dipelajari: Terminal dasar, git dari Terminal (add-commit-push, .gitignore), venv, Kaggle Pandas 1–3, baca_superstore.py + Q1–Q2 cocok. Rasio dihitung dari total, bukan rata-rata per baris. Gabung dua dict pakai dua loop; max() pada dict membandingkan key, jadi pakai key=dict.get.
- Yang bikin stuck (dan bagaimana keluar): path relatif (Python membaca dari folder Terminal, bukan folder script); map vs apply; Q5 lupa SUM karena kata TOTAL tidak ditulis di komentar → kebiasaan baru: salin soal ke komentar kata per kata.
- Skor eval terbaru: belum ada (eval mulai Minggu 13)
- Ide bisnis minggu ini: –
- Target minggu depan: pandas 12/12 + panggilan API pertama (kredit $5, auto-reload OFF)

## Minggu 8 (30 Nov – 6 Des 2026)
- Jam terpakai (level 17): 10,1 jam (Sen 0 cuti · Sel 1,5 · Rab 2,4 · Kam 2 · Jum 2 · Sab 2,2)
- Tugas inti selesai (x/5): 4/5. Inti 5: pandas selesai; panggilan API menunggu kartu debit Visa/Mastercard (kode halo_api.py siap, error 400 saldo = key terbaca)
- Cuti dipakai minggu ini / tabungan cuti: 1 (Sen 30 Nov) / 2
- Level minggu depan: 15 (10,1 jam < 13)
- Yang dipelajari: groupby + sort_values untuk total per kelompok; tanggal teks harus diubah ke datetime dulu (format dicocokkan ke data) baru .dt bisa dipakai; concat menumpuk baris, merge mencocokkan lewat kolom, join lewat index; rata-rata per order = sum ÷ nunique, bukan .mean() per baris; kelompokkan per ID, bukan per nama, karena nama bisa kembar. Kunci Jawaban pandas 12/12.
- Yang bikin stuck (dan bagaimana keluar): ValueError format tanggal → baca contoh data, format jadi %Y-%m-%d; set_index dipakai untuk "index name" → rename_axis; Q11–Q12 komentar soal tidak disalin sampai habis → Q11 dua kali revisi, Q12 awalnya tanpa kelompok Discount = 0 (solusi: salin soal sampai habis + KATA KUNCI huruf besar); kartu debit cuma GPN → kode API disiapkan dulu, beli kredit setelah kartu Visa jadi.
- Skor eval terbaru (kalau ada): — (eval mulai Minggu 13). Kunci Jawaban pandas 12/12 (syarat pandas Checkpoint 2 terpenuhi)
- Ide bisnis minggu ini: —
- Target minggu depan: dict bersarang + JSON, try/except, fungsi sebagai nilai, decorator/async, kursus Tool use → tool_pertama.py; beli kredit $5 + jalankan halo_api.py setelah kartu aktif (Rab 9 Des, paling lambat Jum 11 Des)

## Minggu 9 (7–13 Des 2026)
- Jam terpakai (Level 15): Sen 2 · Sel 2 · Rab 2,2 · Kam 2 · Jum 1,8 · Sab 3 (perkiraan) = 13,0 jam
- Tugas inti selesai (x/5): 5/5
  Catatan: sisa Minggu 8 (panggilan API pertama, halo_api.py) selesai Rab 9 Des;
  bukan tugas inti tambahan Minggu 9.
- Cuti dipakai / tabungan cuti: 0 dipakai / tabungan 2 (jatah minggu ini tidak terpakai, hangus karena tabungan sudah maksimal)
- Level minggu depan: 15 (baru 5/5 pertama di Level 15)
- Yang dipelajari: dict bersarang + JSON; try/except dan raise; fungsi sebagai nilai (tool registry); decorator + async (level baca); API pertama (halo_api.py, usage, stop_reason); alur tool use + tool_result; tool_pertama.py (calculator, dua panggilan API)
- Yang bikin stuck (dan bagaimana keluar): "jelaskan balik" sering baru dikirim setelah ditagih; dict diindeks dengan 3 kunci sekaligus (KeyError) → ambil satu per satu
- Skor eval terbaru: belum ada (Eval v0 mulai Minggu 10; pandas 12/12 sejak 5 Des)
- Ide bisnis minggu ini: —
- Target minggu depan: agent_v0.py (loop tulis tangan, run_sql read-only) + Eval v0 12 pertanyaan; Checkpoint 2 Sab 19 Des

## Minggu 10 (14–20 Des 2026)
- Jam terpakai (level 15): 13,5 jam (Sen 2,5 · Sel 2,5 · Rab 3 · Kam 1 · Jum 4,5 · Sab 0). Sesi Sabtu dikerjakan Jumat malam karena Sabtu untuk IM, jadi masuk ke angka Jumat.
- Tugas inti selesai (x/5): 5/5
- Cuti dipakai minggu ini / tabungan cuti: 0 / 2 (jatah minggu ini hangus, tabungan sudah maksimal)
- Level minggu depan: Minggu 11 tetap Level 15. Dua minggu berturut-turut 5/5 di Level 15 → layak Level 17, dipastikan Sab 26 Des.
- Yang dipelajari: loop agent pakai while + batas 10 langkah, ambil semua blok tool_use pakai for + if; sqlite3 dari Python (execute, fetchmany, cursor.description); read-only dua lapis (mode=ro + cek SELECT) karena query-nya ditulis Claude, bukan aku; skema tabel ditulis di system prompt karena Claude tidak bisa menebak nama kolom; error SQL dikirim balik sebagai tool_result supaya agent bisa memperbaiki sendiri.
- Yang bikin stuck (dan bagaimana keluar): latihan_loop.py baru jalan setelah 3 perbaikan dari review. Q-C: query PRAGMA ditolak cek SELECT, dan agent pulih sendiri dengan query lain. Q2 eval salah karena pembagian dihitung di teks lalu dipotong; Q12 benar tapi juga dibulatkan di teks (untung-untungan). Pelajaran: angka harus dihitung dan dibulatkan di SQL.
- Skor eval terbaru (kalau ada): Eval v0 11/12 (Q2 salah: dihitung di teks, memotong). Checkpoint 2 LULUS 18 Des. Biaya ±$0,06–0,07, sisa kredit ±$4,90. Eval dijalankan dengan 5574f2d + baris pemanggil; pemanggil di-commit 21 Des (d2327de) dan sekarang dikomentari semua.
- Ide bisnis minggu ini: di Superstore, transaksi dengan diskon >20% rata-rata rugi per baris, sementara tanpa diskon rata-rata untung. Untuk usaha sendiri nanti: hitung margin dulu sebelum kasih diskon besar.
- Target minggu depan: Khan Academy statistik (deskriptif sampai korelasi) + Kaggle Data Visualization + 3 grafik Superstore. Rapikan file latihan ke folder latihan/ + .gitignore (±10 menit). Sab 26 Des: bahas track pasar + susun rencana Minggu 12–13.

## Minggu 11 (21–27 Des 2026)
- Jam terpakai (level 15): 7,2
- Tugas inti selesai (x/5): 2/5 (penutup Minggu 10, statistik). Belum: Kaggle Data Viz, 3 grafik Superstore, track pasar
- Cuti dipakai minggu ini / tabungan cuti: 0 / 2 (dibekukan)
- Level minggu depan: 15
- Yang dipelajari: mean vs median (mean ketarik nilai ekstrem), STD vs IQR, notasi sigma, N vs N-1, korelasi r, korelasi bukan berarti sebab-akibat
- Yang bikin stuck (dan bagaimana keluar): (1) alasan korelasi vs sebab-akibat belum lengkap: r lemah tidak otomatis berarti tidak ada sebab-akibat, dan faktor ketiga harus memengaruhi dua-duanya; beres setelah review. (2) Sel-Kam 0 jam roadmap; sisa materi masuk Minggu 12
- Skor eval terbaru (kalau ada): Eval v0 11/12 (18 Des)
- Ide bisnis minggu ini: [ISI]
- Target minggu depan: Kaggle Data Viz, 3 grafik Superstore, kunci Q13-Q20 + questions.csv, putuskan track pasar