import streamlit as st
import pandas as pd

# Konfigurasi halaman dashboard
st.set_page_config(page_title="Dashboard Analisis Jam Belajar", layout="wide")

st.title("📊 Dashboard Analisis Jam Belajar & Nilai Siswa")
st.write("Visualisasi interaktif berdasarkan dataset hasil pembersihan (`data_bersih_final.csv`).")

# 1. Baca Dataset Bersih (auto-fallback jika file berbeda)
try:
    df = pd.read_csv("data_bersih_final.csv")
except FileNotFoundError:
    df = pd.read_csv("student_study_hours.csv")

# Rapikan nama kolom dan pastikan bertipe angka
df.columns = [str(col).strip() for col in df.columns]
col_jam = df.columns[0]
col_nilai = df.columns[1]

df[col_jam] = pd.to_numeric(df[col_jam], errors="coerce")
df[col_nilai] = pd.to_numeric(df[col_nilai], errors="coerce")
df = df.dropna(subset=[col_jam, col_nilai])

# Buat kolom kategori jam belajar
def kategori_jam(jam):
    if jam < 4:
        return "Kurang (< 4 jam)"
    elif jam <= 7:
        return "Sedang (4-7 jam)"
    else:
        return "Tinggi (> 7 jam)"

df["Kategori_Belajar"] = df[col_jam].apply(kategori_jam)

# 2. Sidebar - Filter Interaktif
st.sidebar.header("Filter Data")
pilihan_kategori = st.sidebar.multiselect(
    "Pilih Kategori Jam Belajar:",
    options=df["Kategori_Belajar"].unique(),
    default=df["Kategori_Belajar"].unique()
)

min_jam, max_jam = float(df[col_jam].min()), float(df[col_jam].max())
rentang_jam = st.sidebar.slider(
    "Rentang Jam Belajar:",
    min_value=min_jam,
    max_value=max_jam,
    value=(min_jam, max_jam)
)

# Terapkan filter
df_filtered = df[
    (df["Kategori_Belajar"].isin(pilihan_kategori)) &
    (df[col_jam] >= rentang_jam[0]) &
    (df[col_jam] <= rentang_jam[1])
]

# 3. KPI (Key Performance Indicators)
st.subheader("📌 Ringkasan KPI Utama")
col1, col2, col3, col4 = st.columns(4)

if not df_filtered.empty:
    col1.metric("Total Siswa", len(df_filtered))
    col2.metric("Rata-rata Jam Belajar", f"{df_filtered[col_jam].mean():.2f} jam")
    col3.metric("Rata-rata Nilai", f"{df_filtered[col_nilai].mean():.2f}")
    col4.metric("Nilai Tertinggi", f"{df_filtered[col_nilai].max():.2f}")
else:
    st.warning("Tidak ada data yang sesuai dengan filter. Silakan ubah filter di sidebar.")

st.divider()

# 4. Visualisasi Berbasis Pertanyaan
col_grafik1, col_grafik2 = st.columns(2)

with col_grafik1:
    st.subheader("📈 Hubungan Jam Belajar vs Nilai")
    st.caption("Pertanyaan: Apakah semakin lama belajar membuat nilai semakin tinggi?")
    if not df_filtered.empty:
        st.scatter_chart(df_filtered, x=col_jam, y=col_nilai, color="Kategori_Belajar")

with col_grafik2:
    st.subheader("📊 Rata-rata Nilai per Kategori Belajar")
    st.caption("Pertanyaan: Kategori belajar mana yang menghasilkan rata-rata nilai paling tinggi?")
    if not df_filtered.empty:
        pivot_kategori = df_filtered.groupby("Kategori_Belajar")[col_nilai].mean()
        st.bar_chart(pivot_kategori)

# 5. Tabel Dataset Bersih
st.divider()
st.subheader("🗂️ Dataset Bersih (Sesuai Filter)")
st.dataframe(df_filtered, use_container_width=True)
