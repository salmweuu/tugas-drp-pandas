import pandas as pd

# 1. Baca data dari hasil tahap 1
df = pd.read_csv("data_tanpa_duplikat.csv")

# 2. Standarisasi format angka (pembulatan 2 desimal agar konsisten)
df_final = df.round(2)

# 3. Simpan ke .csv final tanpa index
df_final.to_csv("data_bersih_final.csv", index=False)
print("Tahap 2 Selesai: File data_bersih_final.csv berhasil dibuat")