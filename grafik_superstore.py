#Buat line chart TOTAL Sales per bulan, satu titik untuk tiap bulan di tiap tahun. Judul berisi kesimpulan.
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