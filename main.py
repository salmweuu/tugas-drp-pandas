import pandas as pd

# 1. Baca data CSV
df = pd.read_csv("student_study_hours.csv")

# 2. Cek ukuran data (baris, kolom)
print("Ukuran Data:", df.shape)

# 3. Cek 5 baris pertama
print("\n5 Baris Pertama:")
print(df.head())

# 4. Cek data kosong
print("\nJumlah Data Kosong:")
print(df.isna().sum())

# 5. Hapus data duplikat jika ada
df = df.drop_duplicates()

# 6. Ringkasan statistik data
print("\nRingkasan Statistik:")
print(df.describe())