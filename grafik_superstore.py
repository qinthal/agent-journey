#Soal Grafik 1: Buat line chart TOTAL Sales per bulan, satu titik untuk tiap bulan di tiap tahun. Judul berisi kesimpulan.
#Simpan ke grafik/grafik1.png.
#KATA KUNCI: TOTAL sales per BULAN. satu titi untuk TIAP BULAN di TIAP TAHUN. judul berisi KESIMPULAN

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

store = pd.read_csv("data/superstore.csv", encoding="latin-1")
print(store.shape)

store['Order Date'] = pd.to_datetime(store['Order Date'], format='%m/%d/%Y')
store["Bulan"] = store["Order Date"].dt.to_period("M").dt.to_timestamp()
sales_per_bulan = store.groupby("Bulan")["Sales"].sum()
print(sales_per_bulan.sum())

plt.figure(figsize=(12, 5))
sns.lineplot(data=sales_per_bulan)
plt.title("Sales cenderung memuncak tiap September–Desember")
plt.xlabel("Bulan")
plt.ylabel("Total sales (USD)")
plt.tight_layout()
plt.savefig("grafik/grafik1.png")
plt.show()


#soal grafik 2: Buat bar chart TOTAL Profit per Sub-Category, TERURUT dari yang tertinggi. Judul berisi kesimpulan.
#Simpan ke grafik/grafik2.png.
#KATA KUNCI: BAR CHART, TOTAL profit PER sub-category, terurut deri yang tertinggi. isi judul KESIMPULAN.

total_profit = store.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 7))
sns.barplot(x=total_profit.values, y=total_profit.index)
plt.title("Copiers paling untung, Tables paling rugi")
plt.xlabel("Total profit (USD)")
plt.ylabel("Sub-Category")
plt.tight_layout()
plt.savefig("grafik/grafik2.png")
plt.show()