import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ==========================================
# 1. KONFIGURASI HALAMAN UTAMA
# ==========================================
st.set_page_config(
    page_title="SPK Pemilihan Tablet Terbaik - Metode SAW",
    page_icon="📱",
    layout="wide"
)

# ==========================================
# 2. KOMPONEN LAYOUT & STYLING (CSS)
# ==========================================
def load_custom_css():
    st.markdown("""
        <style>
        .header-banner {
            background: linear-gradient(90deg, #1E3A8A 0%, #3B82F6 100%);
            padding: 20px;
            border-radius: 10px;
            color: white;
            text-align: center;
            margin-bottom: 25px;
            box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.1);
        }
        .footer {
            position: fixed;
            left: 0;
            bottom: 0;
            width: 100%;
            background-color: #F3F4F6;
            color: #4B5563;
            text-align: center;
            padding: 10px;
            font-size: 0.85rem;
            border-top: 1px solid #E5E7EB;
            z-index: 100;
        }
        .sidebar-profile {
            text-align: center;
            padding: 10px;
            background-color: #F8FAFC;
            border-radius: 8px;
            margin-bottom: 20px;
            border: 1px solid #E2E8F0;
        }
        </style>
    """, unsafe_allow_html=True)

def render_header():
    st.markdown("""
        <div class="header-banner">
            <h1 style='margin:0; font-size:2rem;'>SISTEM PENDUKUNG KEPUTUSAN (SPK)</h1>
            <p style='margin:5px 0 0 0; font-size:1.1rem; opacity:0.9;'>Pemilihan Tablet Terbaik untuk Mahasiswa Menggunakan Metode Simple Additive Weighting (SAW)</p>
        </div>
    """, unsafe_allow_html=True)

def render_footer():
    st.markdown("""
        <div class="footer">
            <p style='margin:0;'>© 2026 - Sistem Pendukung Keputusan SAW Pemilihan Tablet Mahasiswa. All Rights Reserved.</p>
        </div>
    """, unsafe_allow_html=True)

# Memuat style dan header langsung
load_custom_css()
render_header()

# ==========================================
# 3. KOMPONEN SIDEBAR (Navigasi & Profil)
# ==========================================
st.sidebar.markdown("<h3 style='text-align: center; color: #1E3A8A;'>PANEL KONTROL</h3>", unsafe_allow_html=True)

st.sidebar.markdown("""
    <div class="sidebar-profile">
        <p style='margin:0; font-weight:bold; color:#1E3A8A;'>IDENTITAS PEMBUAT</p>
        <p style='margin:5px 0 0 0; font-size:0.9rem; color:#334155;'><b>Nama:</b> ARNANDA</p>
        <p style='margin:2px 0 0 0; font-size:0.9rem; color:#334155;'><b>NIM:</b> A123005</p>
    </div>
""", unsafe_allow_html=True)

menu = st.sidebar.radio("Navigasi Halaman", ["Dashboard & Infografis", "CRUD Alternatif", "Detail Perhitungan SAW"])

# ==========================================
# 4. INITIALISASI DATA (STATE MANAGEMENT)
# ==========================================
if 'criteria' not in st.session_state:
    st.session_state.criteria = pd.DataFrame([
        {"Kode": "C1", "Nama Kriteria": "Harga", "Bobot": 0.30, "Jenis": "Cost"},
        {"Kode": "C2", "Nama Kriteria": "RAM", "Bobot": 0.20, "Jenis": "Benefit"},
        {"Kode": "C3", "Nama Kriteria": "Penyimpanan", "Bobot": 0.15, "Jenis": "Benefit"},
        {"Kode": "C4", "Nama Kriteria": "Daya Tahan Baterai", "Bobot": 0.20, "Jenis": "Benefit"},
        {"Kode": "C5", "Nama Kriteria": "Kualitas Layar", "Bobot": 0.15, "Jenis": "Benefit"}
    ])

if 'alternatives' not in st.session_state:
    st.session_state.alternatives = pd.DataFrame([
        {"ID": 1, "Nama Tablet": "iPad Air M1", "C1": 9500000, "C2": 8, "C3": 64, "C4": 10, "C5": 5},
        {"ID": 2, "Nama Tablet": "Samsung Galaxy Tab S9 FE", "C1": 6800000, "C2": 6, "C3": 128, "C4": 12, "C5": 4},
        {"ID": 3, "Nama Tablet": "Xiaomi Pad 6", "C1": 4999000, "C2": 8, "C3": 256, "C4": 13, "C5": 4},
        {"ID": 4, "Nama Tablet": "iPad 10th Gen", "C1": 6200000, "C2": 4, "C3": 64, "C4": 10, "C5": 4},
        {"ID": 5, "Nama Tablet": "Huawei MatePad 11.5 S", "C1": 7499000, "C2": 8, "C3": 256, "C4": 11, "C5": 5},
        {"ID": 6, "Nama Tablet": "Samsung Galaxy Tab A9+", "C1": 3499000, "C2": 4, "C3": 64, "C4": 9, "C5": 3},
        {"ID": 7, "Nama Tablet": "Redmi Pad Pro", "C1": 4299000, "C2": 8, "C3": 256, "C4": 14, "C5": 4},
        {"ID": 8, "Nama Tablet": "Lenovo Tab P12", "C1": 6500000, "C2": 8, "C3": 128, "C4": 10, "C5": 4},
        {"ID": 9, "Nama Tablet": "iPad Pro M2", "C1": 15500000, "C2": 8, "C3": 128, "C4": 10, "C5": 5},
        {"ID": 10, "Nama Tablet": "Advan Sketsa 3", "C1": 2199000, "C2": 4, "C3": 128, "C4": 8, "C5": 2},
        {"ID": 11, "Nama Tablet": "Huawei MatePad SE 11", "C1": 2799000, "C2": 4, "C3": 128, "C4": 10, "C5": 3},
        {"ID": 12, "Nama Tablet": "Samsung Galaxy Tab S9 Ultra", "C1": 19999000, "C2": 12, "C3": 256, "C4": 14, "C5": 5},
        {"ID": 13, "Nama Tablet": "Oppo Pad Air", "C1": 3199000, "C2": 4, "C3": 64, "C4": 10, "C5": 3},
        {"ID": 14, "Nama Tablet": "Vivo Pad 3 Pro", "C1": 8500000, "C2": 12, "C3": 256, "C4": 12, "C5": 5},
        {"ID": 15, "Nama Tablet": "Infinix XPad", "C1": 2499000, "C2": 4, "C3": 128, "C4": 9, "C5": 3}
    ])

# ==========================================
# 5. ENGINE HITUNG METODE SAW
# ==========================================
def hitung_saw(df_alt, df_crit):
    matrix_r = df_alt.copy()
    for _, row in df_crit.iterrows():
        kode = row['Kode']
        jenis = row['Jenis']
        if jenis == 'Benefit':
            max_val = df_alt[kode].max()
            matrix_r[kode] = df_alt[kode] / max_val if max_val != 0 else 0
        else:
            min_val = df_alt[kode].min()
            matrix_r[kode] = min_val / df_alt[kode] if df_alt[kode].any() else 0
            
    matrix_v = matrix_r.copy()
    weights = dict(zip(df_crit['Kode'], df_crit['Bobot']))
    
    skor_akhir = []
    for idx, row in matrix_r.iterrows():
        total_skor = sum(row[kode] * weights[kode] for kode in weights.keys())
        skor_akhir.append(round(total_skor, 4))
        
    matrix_v['Skor Akhir'] = skor_akhir
    matrix_v['Ranking'] = matrix_v['Skor Akhir'].rank(ascending=False, method='min').astype(int)
    return matrix_r, matrix_v

matrix_r, matrix_v = hitung_saw(st.session_state.alternatives, st.session_state.criteria)
sorted_ranking = matrix_v.sort_values(by='Skor Akhir', ascending=False).reset_index(drop=True)

# ==========================================
# 6. FUNGSI HALAMAN (ROUTING VIEW)
# ==========================================
def show_dashboard(sorted_ranking):
    st.subheader("Infografis Hasil Rekomendasi")
    if len(sorted_ranking) > 0:
        best_tablet = sorted_ranking.iloc[0]['Nama Tablet']
        best_score = sorted_ranking.iloc[0]['Skor Akhir']
        st.success(f"**Rekomendasi Tablet Terbaik Berdasarkan Sistem:** {best_tablet} (Skor Preferensi Akhir: {best_score})")
    
    col1, col2 = st.columns([3, 2])
    with col1:
        st.write("**Grafik Ranking Skor Alternatif (SAW)**")
        fig_bar = px.bar(sorted_ranking, x='Skor Akhir', y='Nama Tablet', orientation='h', color='Skor Akhir', color_continuous_scale='Blues', text='Skor Akhir')
        fig_bar.update_layout(yaxis={'categoryorder':'total ascending'}, height=450)
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with col2:
        st.write("**Proporsi Bobot Kriteria**")
        fig_pie = px.pie(st.session_state.criteria, names='Nama Kriteria', values='Bobot', hole=0.3)
        st.plotly_chart(fig_pie, use_container_width=True)

    st.write("###Tabel Perankingan")
    st.dataframe(sorted_ranking[['Ranking', 'Nama Tablet', 'C1', 'C2', 'C3', 'C4', 'C5', 'Skor Akhir']], use_container_width=True, hide_index=True)

def show_crud():
    st.subheader("Manajemen Data Alternatif Tablet (CRUD)")
    st.dataframe(st.session_state.alternatives, use_container_width=True, hide_index=True)
    
    tab_tambah, tab_edit, tab_hapus = st.tabs(["Tambah (Create)", " Edit (Update)", " Hapus (Delete)"])
    
    with tab_tambah:
        with st.form("form_add"):
            nama = st.text_input("Nama Tablet Baru")
            c1 = st.number_input("Harga (Rp)", value=4000000)
            c2 = st.number_input("RAM (GB)", value=6)
            c3 = st.number_input("Penyimpanan (GB)", value=128)
            c4 = st.number_input("Baterai (Jam)", value=10)
            c5 = st.slider("Kualitas Layar (1-5)", 1, 5, 4)
            simpan = st.form_submit_button("Tambah Tablet")
            if simpan and nama:
                new_id = int(st.session_state.alternatives['ID'].max() + 1) if len(st.session_state.alternatives) > 0 else 1
                new_data = pd.DataFrame([{"ID": new_id, "Nama Tablet": nama, "C1": c1, "C2": c2, "C3": c3, "C4": c4, "C5": c5}])
                st.session_state.alternatives = pd.concat([st.session_state.alternatives, new_data], ignore_index=True)
                st.success("Data berhasil ditambahkan!")
                st.rerun()

    with tab_edit:
        if len(st.session_state.alternatives) > 0:
            pilihan_edit = st.selectbox("Pilih tablet yang ingin diedit", st.session_state.alternatives['Nama Tablet'].tolist())
            idx = st.session_state.alternatives[st.session_state.alternatives['Nama Tablet'] == pilihan_edit].index[0]
            row = st.session_state.alternatives.loc[idx]
            with st.form("form_edit"):
                nama_ed = st.text_input("Nama Tablet", value=row['Nama Tablet'])
                c1_ed = st.number_input("Harga (Rp)", value=int(row['C1']))
                c2_ed = st.number_input("RAM (GB)", value=int(row['C2']))
                c3_ed = st.number_input("Penyimpanan (GB)", value=int(row['C3']))
                c4_ed = st.number_input("Baterai (Jam)", value=int(row['C4']))
                c5_ed = st.slider("Kualitas Layar", 1, 5, value=int(row['C5']))
                update = st.form_submit_button("Simpan Perubahan")
                if update:
                    st.session_state.alternatives.loc[idx] = [row['ID'], nama_ed, c1_ed, c2_ed, c3_ed, c4_ed, c5_ed]
                    st.success("Data berhasil diperbarui!")
                    st.rerun()

    with tab_hapus:
        if len(st.session_state.alternatives) > 0:
            pilihan_hapus = st.selectbox("Pilih tablet yang ingin dihapus", st.session_state.alternatives['Nama Tablet'].tolist())
            if st.button("Hapus Data", type="primary"):
                st.session_state.alternatives = st.session_state.alternatives[st.session_state.alternatives['Nama Tablet'] != pilihan_hapus].reset_index(drop=True)
                st.success("Data berhasil dihapus!")
                st.rerun()

def show_calculations(matrix_r, matrix_v):
    st.subheader("Langkah Perhitungan")
    st.write("**Langkah 1: Matriks Keputusan Awal (X)**")
    st.dataframe(st.session_state.alternatives.set_index('Nama Tablet')[['C1', 'C2', 'C3', 'C4', 'C5']], use_container_width=True)
    st.write("**Langkah 2: Matriks Hasil Normalisasi (R)**")
    st.dataframe(matrix_r.set_index('Nama Tablet')[['C1', 'C2', 'C3', 'C4', 'C5']].style.format("{:.4f}"), use_container_width=True)
    st.write("**Langkah 3: Perkalian Bobot & Penjumlahan Skor Akhir (V)**")
    st.dataframe(matrix_v.set_index('Nama Tablet')[['C1', 'C2', 'C3', 'C4', 'C5', 'Skor Akhir', 'Ranking']].style.format({'Skor Akhir': '{:.4f}'}), use_container_width=True)

# ==========================================
# 7. ROUTER UTAMA
# ==========================================
if menu == "Dashboard & Infografis":
    show_dashboard(sorted_ranking)
elif menu == "CRUD Alternatif":
    show_crud()
elif menu == "Detail Perhitungan SAW":
    show_calculations(matrix_r, matrix_v)

render_footer()