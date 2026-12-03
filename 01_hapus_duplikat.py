import pandas as pd

# 1. Baca data mentah
df = pd.read_csv("student_study_hours.csv")

# 2. Hapus baris duplikat
df_clean = df.drop_duplicates()

# 3. Simpan ke .csv baru tanpa index
df_clean.to_csv("data_tanpa_duplikat.csv", index=False)
print("Tahap 1 Selesai: File data_tanpa_duplikat.csv berhasil dibuat!")