#SOAL: jumlah BARIS dan KOLOM, NAMA KOLOM, 5 BARIS PERTAMA
import pandas as pd
store = pd.read_csv('data/superstore.csv', encoding='latin-1')

print("Jumlah Baris:", store.shape[0])
print("Jumlah Kolom:", store.shape[1])
print()
print("nama kolom:", list(store.columns))
print()
print("5 baris pertama:")
print(store.head(5))

#Q1: TOTAL SALES dan TOTAL PROFIT seluruh data
total_sales = store['Sales'].sum()
total_profit = store['Profit'].sum()
print()
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2)) 
print()

#Q2: MARGIN PROFIT KESELURUHAN
margin = (total_profit * 100.00 / total_sales)
print("Margin Profit:", round(margin, 2), '%')

#Q3: Region dengan TOTAL SALES TERBESAR
sales_per_region = store.groupby('Region')['Sales'].sum()
region_terbesar = sales_per_region.idxmax()
print()
print("Region dengan Total Sales Terbesar:", region_terbesar)   

#Q4: kategori dengan profit MARGIN TERENDAH (margin dari TOTAL, buka rata-rata per baris)
total_per_kategori = store.groupby('Category')[['Sales', 'Profit']].sum()
margin_per_kategori = (total_per_kategori['Profit'] * 100.00 / total_per_kategori['Sales']).round(2)
kategori_terendah = margin_per_kategori.idxmin()
print()
print("Kategori dengan Profit Margin Terendah:", kategori_terendah, margin_per_kategori[kategori_terendah], '%') 

#Q5: TIGA Sub-category dengan TOTAL PROFIT paling RENDAH
profit_per_subcategory = store.groupby('Sub-Category')['Profit'].sum()
subcategory_terendah = profit_per_subcategory.nsmallest(3)
print()
print("Tiga Sub-category dengan Total Profit Paling Rendah:")
print(subcategory_terendah)

#========
store['Order Date'] = pd.to_datetime(store['Order Date'], format='%m/%d/%Y')
store['Tahun'] = store['Order Date'].dt.year
store['Bulan'] = store['Order Date'].dt.month

store['Ship Date'] = pd.to_datetime(store['Ship Date'], format='%m/%d/%Y')

#Q6: TOTAL SALES per TAHUN, TAHUN dengan SALES TERBESAR
sales_per_tahun = store.groupby('Tahun')['Sales'].sum()
tahun_terbesar = sales_per_tahun.idxmax()  
print()
print("Total Sales per Tahun:")
print(sales_per_tahun)
print()
print("Tahun dengan Total Sales Terbesar:", tahun_terbesar, sales_per_tahun[tahun_terbesar]) 

#Q7: BULAN dengan TOTAL SALES TERBESAR di TAHUN TERAKHIR data
tahun_terakhir = store['Tahun'].max()
sales_per_bulan = store[store['Tahun'] == tahun_terakhir].groupby('Bulan')['Sales'].sum()
bulan_terbesar = sales_per_bulan.idxmax()
print()
print("Bulan dengan Total Sales Terbesar di Tahun Terakhir (", tahun_terakhir, "):", "bulan ke =", bulan_terbesar,",", "sebesar =", sales_per_bulan[bulan_terbesar])

#Q8: jumlah order unik(bukan jumlah baris)
jumlah_order_unik = store['Order ID'].nunique()
print()
print("Jumlah Order Unik:", jumlah_order_unik)  

#Q9: AOV (total sales / jumlah order unik)
total_sales = store['Sales'].sum()
jumlah_order_unik = store['Order ID'].nunique()
aov = total_sales / jumlah_order_unik
print()
print("AOV (Average Order Value):", round(aov, 2))

#Q10: RATA-RATA, Ship Date − Order Date, HARI, PER Ship Mode
store['Lama_Pengiriman'] = (store['Ship Date'] - store['Order Date']).dt.days
rata_lama_pengiriman_per_mode = store.groupby('Ship Mode')['Lama_Pengiriman'].mean()
print()
print("Rata-rata Lama Pengiriman per Ship Mode:")
print(rata_lama_pengiriman_per_mode.round(2))

#Q11: Customer dengan TOTAL SALES TERBESAR (nama dan nilainya; kelompokkan berdasarkan Customer ID)
sales_per_customer = store.groupby('Customer ID')['Sales'].sum()
customer_terbesar = sales_per_customer.idxmax()
nama_customer_terbesar = store[store['Customer ID'] == customer_terbesar]['Customer Name'].iloc[0]
print()
print("Customer dengan Total Sales Terbesar:", customer_terbesar, nama_customer_terbesar, sales_per_customer[customer_terbesar])

#Q12: rata-rata profit PER BARIS untuk diskon >20%, dibanding tanpa diskon
diskon_20 = store[store['Discount'] > 0.20]
rata_profit_diskon_20 = diskon_20['Profit'].mean()
tanpa_diskon = store[store['Discount'] == 0]
rata_profit_tanpa_diskon = tanpa_diskon['Profit'].mean()
print()
print("Rata-rata Profit per Baris untuk Diskon > 20%:", round(rata_profit_diskon_20, 2))
print("Rata-rata Profit per Baris tanpa Diskon:", round(rata_profit_tanpa_diskon, 2))

#Q13: KOEFISIEN KORELASI Discount VS Profit (PER BARIS).
korelasi_discount_profit = store["Discount"].corr(store["Profit"])
print()
print("Korelasi Discount vs Profit:", round(korelasi_discount_profit, 4))

#Q14: PERSENTASE baris dengan Profit NEGATIF
jumlah_baris = len(store["Profit"])
negatif = store[store["Profit"] < 0]
baris_negatif = len(negatif)
presentase_profit_negatif = baris_negatif / jumlah_baris * 100
print()
print("Persentase baris dengan profit negatif:", round(presentase_profit_negatif, 2), "%")

#Q15: State dengan TOTAL Profit TERENDAH.
total_profit_state = store.groupby("State")["Profit"].sum()
nama_profit_terendah = total_profit_state.idxmin()
nilai_profit_terendah = total_profit_state.min()
print()
print("State terendah:", nama_profit_terendah, round(nilai_profit_terendah, 2))

#Q16: JUMLAH pelanggan UNIK (Customer ID unik).
jumlah_pelanggan_unik = store["Customer ID"].nunique()
print()
print("Jumlah pelanggan unik:", jumlah_pelanggan_unik)

#Q17: RATA-RATA JUMLAH order PER pelanggan (order unik ÷ pelanggan unik).
avg_jumlah_order = jumlah_order_unik / jumlah_pelanggan_unik
print()
print("rata-rata jumlah order per pelanggan:", round(avg_jumlah_order, 2))

#Q18: kota dengan JUMLAH order unik TERBANYAK.
order_kota = store.groupby("City")["Order ID"].nunique()
nama_kota_terbanyak = order_kota.idxmax()
nilai_kota_terbanyak = order_kota.max()
print()
print("Kota dengan jumlah order unik terbanyak:", nama_kota_terbanyak, nilai_kota_terbanyak)

#Q19: TOTAL BIAYA IKLAN TAHUN TERAKHIR → tidak ada kolomnya di data

#Q20: JUMLAH PENGUNJUNG WEBSITE BULAN LALU → tidak ada kolomnya di data