import pandas as pd


try:
    df = pd.read_csv("data_bersih_final.csv")
    if len(df.columns) < 2:
        df = pd.read_csv("student_study_hours.csv")
except:
    df = pd.read_csv("student_study_hours.csv")

# Pastikan nama kolom seragam
df.columns = [str(col).strip() for col in df.columns]

# Ambil kolom ke-0 (jam) dan kolom ke-1 (nilai)
col_jam = df.columns[0]
col_nilai = df.columns[1]

# 2. Pemetaan & Kolom Turunan (Kategori Jam Belajar)
def kategori_jam(jam):
    try:
        jam = float(jam)
    except:
        return "Kurang (< 4 jam)"
        
    if jam < 4:
        return "Kurang (< 4 jam)"
    elif jam <= 7:
        return "Sedang (4-7 jam)"
    else:
        return "Tinggi (> 7 jam)"

df["Kategori_Belajar"] = df[col_jam].apply(kategori_jam)

# Pastikan kolom nilai berbentuk angka
df[col_nilai] = pd.to_numeric(df[col_nilai], errors='coerce')
df[col_jam] = pd.to_numeric(df[col_jam], errors='coerce')

# 3. Perhitungan KPI Utama
kpi_summary = pd.DataFrame({
    "Metric": [
        "Total Siswa",
        "Rata-rata Jam Belajar",
        "Rata-rata Nilai",
        "Nilai Terbesar",
        "Nilai Terendah",
        "Rata-rata Nilai per Jam Belajar"
    ],
    "Value": [
        len(df),
        round(df[col_jam].mean(), 2),
        round(df[col_nilai].mean(), 2),
        df[col_nilai].max(),
        df[col_nilai].min(),
        round((df[col_nilai] / df[col_jam]).mean(), 2)
    ]
})

# 4. Pengelompokan (Grouping) per Kategori Belajar
grouping_kategori = df.groupby("Kategori_Belajar").agg(
    Jumlah_Siswa=(col_nilai, "count"),
    Rata_Rata_Jam=(col_jam, "mean"),
    Rata_Rata_Nilai=(col_nilai, "mean")
).reset_index()

grouping_kategori = grouping_kategori.sort_values(by="Rata_Rata_Nilai", ascending=False)

# 5. Tampilkan Hasil di Terminal
print("=== RINGKASAN KPI UTAMA ===")
print(kpi_summary)
print("\n=== ANALISIS PER KATEGORI BELAJAR ===")
print(grouping_kategori)

# 6. Simpan Hasil ke Format .csv
kpi_summary.to_csv("kpi_summary.csv", index=False)
grouping_kategori.to_csv("analisis_per_kategori.csv", index=False)
print("\n[SUKSES] File kpi_summary.csv dan analisis_per_kategori.csv berhasil disimpan")