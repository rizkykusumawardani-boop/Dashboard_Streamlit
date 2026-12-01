import streamlit as st
import pandas as pd
# Memanggil Dataset
fakta = pd.read_excel("/content/13. Data Penjualan (Latihan).xlsx", sheet_name="Fakta Penjualan")
waktu = pd.read_excel("/content/13. Data Penjualan (Latihan).xlsx", sheet_name="Dimensi Waktu")
produk = pd.read_excel("/content/13. Data Penjualan (Latihan).xlsx", sheet_name="Dimensi Produk")
cabang = pd.read_excel("/content/13. Data Penjualan (Latihan).xlsx", sheet_name="Dimensi Cabang")
#Menggabungkan Dataset
data = fakta.merge(waktu, on="ID_Waktu")
data = data.merge(produk, on="ID_Produk")
data = data.merge(cabang, on="ID_Cabang")
#Desain halaman utama BI Dashboard
st.set_page_config(page_title="Dashboard Penjualan",layout="wide")
st.title("Dashboard Penjualan")
#Membuat Filter
col1, col2 = st.columns(2)
with col1:pilih_cabang = st.selectbox("Pilih Cabang",["Semua"] + cabang["Nama_Cabang"].tolist())
with col2:pilih_kategori = st.selectbox("Pilih Kategori",["Semua"] + produk["Kategori"].unique().tolist())
