import os
import streamlit as st
import pandas as pd
from recommender import FASILITAS, KAMPUS, load_data, rekomendasi

st.set_page_config(page_title="KOSIN | Rekomendasi Kos", page_icon="🏡", layout="wide")

DATA_PATH = os.path.join(os.path.dirname(__file__), "dataset_kos_banyuwangi_500.csv")

# ---------------------------------------------------------------------------
# Tema cream-merah (tanpa warna gelap/hitam)
# Font: Bricolage Grotesque (judul) + Plus Jakarta Sans (isi)
# ---------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

:root {
  --cream:#F7F0E6; --cream2:#FFFDF9; --sand:#EFE2D2; --line:#E2D0BC; --zebra:#FBF5EC;
  --red:#B04848; --maroon:#7A3338; --brick:#8E3B40;
  --ink:#3B2F28; --muted:#6B5B50; --onred:#FFF8EE;
  color-scheme: light;
}

/* ---------- Dasar ---------- */
html, body, .stApp { background:var(--cream) !important; color-scheme:light; }
.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea, .stApp button, .stApp td, .stApp th {
  font-family:'Plus Jakarta Sans', system-ui, sans-serif;
}
.stApp p, .stApp li, .stApp label,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stWidgetLabel"] p { color:var(--ink); }
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] p { color:var(--muted) !important; }
.stApp a { color:var(--red); font-weight:600; }
.stApp a:hover { color:var(--maroon); }
[data-testid="stHeader"] { background:transparent; }
.block-container { padding-top:2rem; padding-bottom:3rem; max-width:1250px; }

h1,h2,h3,h4 { font-family:'Bricolage Grotesque','Plus Jakarta Sans',sans-serif !important; letter-spacing:-0.01em; }
.stApp h1, .stApp h2, .stApp h3, .stApp h4 { color:var(--maroon) !important; }

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] { background:var(--sand) !important; border-right:1px solid var(--line); }
[data-testid="stSidebar"] h2 { font-size:1.4rem; }
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { color:var(--maroon); font-weight:600; }
[data-testid="stSidebar"] hr { border-color:var(--line); }
[data-testid="stSliderThumbValue"], [data-testid="stSlider"] [data-testid="stThumbValue"] { color:var(--red) !important; font-weight:700; }
[data-testid="stTickBarMin"], [data-testid="stTickBarMax"] { color:var(--muted) !important; }
[data-testid="stTooltipIcon"] svg { color:var(--red); fill:var(--red); }


//* ==========================================================
   DROPDOWN & MULTISELECT - KOSIN
   Cream, Dusty Rose, Terracotta, Maroon
   Tanpa warna hitam / abu-abu gelap
   ========================================================== */

/* Kotak dropdown */
div[data-baseweb="select"] > div {
    background-color: #B66B65 !important;
    border: 1px solid #B66B65 !important;
    border-radius: 9px !important;
    box-shadow: none !important;
}

/* Teks dropdown */
div[data-baseweb="select"] *,
div[data-baseweb="select"] input {
    color: #FFF9F5 !important;
    -webkit-text-fill-color: #FFF9F5 !important;
}

/* Ikon panah */
div[data-baseweb="select"] svg {
    fill: #FFF9F5 !important;
    color: #FFF9F5 !important;
}

/* Tag multiselect */
span[data-baseweb="tag"] {
    background-color: #C9877D !important;
    border-radius: 6px !important;
}

span[data-baseweb="tag"] * {
    color: #FFF9F5 !important;
}

/* ----------------------------------------------------------
   MENU DROPDOWN
   Bagian ini yang memperbaiki tampilan hitam sebelumnya
   ---------------------------------------------------------- */

/* Background menu */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] [data-baseweb="menu"],
div[data-baseweb="popover"] ul,
ul[role="listbox"] {
    background-color: #FFF9F5 !important;
    border-color: #E2D0BC !important;
    box-shadow: 0 5px 18px rgba(122, 51, 56, 0.12) !important;
}

/* Setiap pilihan dropdown */
div[data-baseweb="popover"] li,
div[data-baseweb="popover"] [role="option"],
ul[role="listbox"] li,
ul[role="listbox"] [role="option"] {
    background-color: #FFF9F5 !important;
    color: #71383A !important;
    -webkit-text-fill-color: #71383A !important;
    transition: background-color 0.2s ease;
}

/* Seluruh teks dalam pilihan */
div[data-baseweb="popover"] li *,
div[data-baseweb="popover"] [role="option"] *,
ul[role="listbox"] [role="option"] * {
    color: #71383A !important;
    -webkit-text-fill-color: #71383A !important;
}

/* Hover pilihan */
div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] [role="option"]:hover,
ul[role="listbox"] [role="option"]:hover {
    background-color: #EAD5C9 !important;
    color: #71383A !important;
}

/* Pilihan aktif / terpilih */
div[data-baseweb="popover"] [aria-selected="true"],
div[data-baseweb="popover"] [aria-selected="true"] *,
ul[role="listbox"] [aria-selected="true"],
ul[role="listbox"] [aria-selected="true"] * {
    background-color: #E8D2C5 !important;
    color: #71383A !important;
    -webkit-text-fill-color: #71383A !important;
}

/* Mencegah warna gelap bawaan browser */
html,
body,
.stApp {
    color-scheme: light !important;
}

/* ---------- Metrik, kartu, expander ---------- */
div[data-testid="stMetric"] { background:var(--cream2); border:1px solid var(--line); padding:16px 18px; border-radius:16px; }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p { color:var(--muted) !important; font-weight:600; }
[data-testid="stMetricValue"] { color:var(--maroon) !important; font-family:'Bricolage Grotesque',sans-serif; font-weight:800; }
div[data-testid="stVerticalBlockBorderWrapper"] { background:var(--cream2); border-color:var(--line); border-radius:18px; box-shadow:0 2px 10px rgba(122,51,56,.07); }
[data-testid="stExpander"] { background:var(--cream); border:1px solid var(--line) !important; border-radius:12px; }
[data-testid="stExpander"] summary { background:transparent; }
[data-testid="stExpander"] summary p { color:var(--maroon) !important; font-weight:600; }
[data-testid="stExpander"] summary svg { color:var(--maroon); fill:var(--maroon); }

/* ---------- Notifikasi ---------- */
div[data-testid="stAlert"], div[data-testid="stAlertContainer"] {
  background:#FBEEDF !important; border-radius:12px; border-left:5px solid var(--red);
}
div[data-testid="stAlert"] p, div[data-testid="stAlert"] li { color:var(--ink) !important; }

/* ---------- Tombol ---------- */
.stButton>button { background:var(--red); border:0; border-radius:10px; font-weight:600; padding:.45rem 1rem; }
.stButton>button, .stButton>button p { color:var(--onred) !important; }
.stButton>button:hover { background:var(--maroon); }

/* ---------- Tab ---------- */
div[data-baseweb="tab-list"] { gap:8px; border-bottom:1px solid var(--line); flex-wrap:wrap; }
button[data-baseweb="tab"] { background:var(--sand); border-radius:10px 10px 0 0; padding:10px 18px; }
button[data-baseweb="tab"] p { color:var(--maroon) !important; font-weight:600; }
button[data-baseweb="tab"][aria-selected="true"] { background:var(--red); }
button[data-baseweb="tab"][aria-selected="true"] p { color:var(--onred) !important; }
div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { background:transparent !important; }

/* ---------- Progress ---------- */
[data-testid="stProgress"] > div > div { background:#EBDCCB; }
[data-testid="stProgress"] > div > div > div { background:var(--red); }

/* ---------- Hero ---------- */
.kosin-hero { position:relative; overflow:hidden; margin-bottom:18px; padding:34px 36px; border-radius:22px;
  background:linear-gradient(120deg,var(--brick) 0%,#A5444A 55%,#C25555 100%); }
.kosin-hero::after { content:""; position:absolute; right:-70px; top:-70px; width:260px; height:260px; border-radius:50%;
  background:rgba(255,248,238,.12); }
.stApp .kosin-hero .kosin-eyebrow { display:inline-block; padding:4px 12px; border-radius:999px; font-size:13px; font-weight:600;
  color:var(--onred); background:rgba(255,248,238,.2); }
.stApp .kosin-hero h1 { color:var(--onred) !important; margin:14px 0 10px; padding:0;
  font-size:clamp(28px,4.2vw,46px); font-weight:800; line-height:1.1; }
.stApp .kosin-hero .kosin-sub { color:#FBEBDD; font-size:16px; max-width:620px; line-height:1.6; }

/* ---------- Kartu deskripsi singkat ---------- */
.kosin-about { background:var(--cream2); border:1px solid var(--line); border-left:5px solid var(--red);
  border-radius:14px; padding:16px 20px; margin-bottom:18px; }
.stApp .kosin-about .ka-title { color:var(--maroon); font-family:'Bricolage Grotesque',sans-serif; font-weight:700; font-size:17px; line-height:1.35; }
.stApp .kosin-about .ka-text { color:var(--ink); font-size:14px; line-height:1.65; margin-top:6px; }

.kosin-score { color:var(--red); font-family:'Bricolage Grotesque',sans-serif; font-weight:800; font-size:30px; line-height:1.1; }

/* ---------- Tabel perbandingan ---------- */
.kosin-table-wrap { overflow-x:auto; border:1px solid var(--line); border-radius:14px; background:var(--cream2); }
.stApp table.kosin-table { width:100%; border-collapse:collapse; font-size:14px; border:0; }
.stApp table.kosin-table th { background:var(--sand); color:var(--maroon); text-align:left; padding:11px 14px; font-weight:700; white-space:nowrap; border:0; }
.stApp table.kosin-table td { background:var(--cream2); color:var(--ink); padding:11px 14px; border:0; border-top:1px solid var(--line); white-space:nowrap; }
.stApp table.kosin-table tr:nth-child(even) td { background:var(--zebra); }

/* ---------- Footer ---------- */
.kosin-footer { margin-top:56px; padding:38px 38px 22px; border-radius:22px; background:var(--brick); }
.kosin-footer .kf-grid { display:grid; grid-template-columns:1.6fr 1fr 1fr 1fr; gap:32px; }
.stApp .kosin-footer .kf-brand { color:var(--onred); font-family:'Bricolage Grotesque',sans-serif; font-weight:800; font-size:30px; margin-bottom:8px; }
.stApp .kosin-footer .kf-text { color:#FBEBDD; font-size:14px; line-height:1.7; max-width:340px; }
.stApp .kosin-footer .kf-title { color:var(--onred); font-weight:700; font-size:15px; margin-bottom:10px; }
.stApp .kosin-footer ul { list-style:none; margin:0; padding:0; }
.stApp .kosin-footer li { color:#FBEBDD; font-size:14px; padding:3px 0; }
.stApp .kosin-footer .kf-bottom { margin-top:28px; padding-top:16px; border-top:1px solid rgba(255,248,238,.28);
  color:#F6DFCF; font-size:13px; line-height:1.6; }
@media (max-width:900px) { .kosin-footer .kf-grid { grid-template-columns:1fr 1fr; } }
@media (max-width:560px) {
  .kosin-footer .kf-grid { grid-template-columns:1fr; gap:22px; }
  .kosin-hero { padding:26px 22px; }
  .kosin-footer { padding:28px 22px 18px; }
}
</style>
""", unsafe_allow_html=True)

def rupiah(x):
    return f"Rp {x:,.0f}".replace(",", ".")

@st.cache_data
def muat():
    return load_data(DATA_PATH)

df = muat()
if "favorit" not in st.session_state:
    st.session_state.favorit = []
if "pilihan_banding" not in st.session_state:
    st.session_state.pilihan_banding = []

# ---------------------------------------------------------------------------
# Hero + deskripsi singkat
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="kosin-hero">'
    '<div class="kosin-eyebrow">KOSIN · Temukan tempat tinggalmu</div>'
    '<h1>Temukan kos yang paling cocok untukmu.</h1>'
    '<div class="kosin-sub">Rekomendasi berdasarkan anggaran, lokasi tujuan, tipe kos, dan fasilitas pilihanmu.</div>'
    '</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="kosin-about">'
    '<div class="ka-title">Sistem Rekomendasi Kos Berdasarkan Preferensi Pengguna Menggunakan Metode Content-Based Filtering</div>'
    '<div class="ka-text">Isi preferensimu di panel kiri. Sistem mencocokkannya dengan data kos, lalu menampilkan pilihan dengan kecocokan tertinggi. '
    'Bingung dengan istilahnya? Buka tab <b>Panduan</b>.</div>'
    '</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## Preferensi pencarian")
    kampus = st.selectbox("Kampus / lokasi tujuan", list(KAMPUS.keys()),
                          help="Jarak setiap kos dihitung dari lokasi ini.")
    harga_maks = st.slider("Anggaran maksimal per bulan", 300_000, 1_700_000, 800_000, 50_000, format="Rp %d",
                           help="Kos dengan harga di atas angka ini tidak masuk hasil utama.")
    jarak_maks = st.slider("Jarak maksimal", 1, 30, 10, format="%d km",
                           help="Kos yang lebih jauh dari batas ini tidak masuk hasil utama.")
    tipe = st.selectbox("Tipe kos", ["Semua", "Putra", "Putri", "Campur"],
                        help="Pilih 'Semua' untuk menampilkan semua tipe kos.")
    fasilitas = st.multiselect("Fasilitas yang dibutuhkan", FASILITAS, default=["WiFi", "Kamar Mandi Dalam"],
                               help="Semakin banyak fasilitas pilihanmu yang dimiliki sebuah kos, semakin tinggi skor fasilitasnya.")
    hanya_tersedia = st.checkbox("Hanya kos dengan kamar tersedia", True)
    st.divider()
    st.markdown("**Bobot rekomendasi**")
    st.caption("Atur prioritas penilaian. Bobot akan dinormalisasi otomatis.")
    w_f = st.slider("Fasilitas", 0.0, 1.0, 0.50, 0.05, help="Makin besar, makin diprioritaskan kelengkapan fasilitas.")
    w_h = st.slider("Harga", 0.0, 1.0, 0.25, 0.05, help="Makin besar, makin diprioritaskan harga yang murah.")
    w_j = st.slider("Jarak", 0.0, 1.0, 0.25, 0.05, help="Makin besar, makin diprioritaskan lokasi yang dekat.")
    top_n = st.slider("Jumlah rekomendasi", 3, 20, 10)
    urutan = st.selectbox("Urutkan hasil", ["Kecocokan tertinggi", "Harga termurah", "Jarak terdekat"])

bobot = (w_f, w_h, w_j)
hasil = rekomendasi(df, kampus, harga_maks, jarak_maks, tipe, fasilitas, top_n=500,
                    bobot=bobot, hanya_tersedia=hanya_tersedia, terapkan_batas=True)

# Simpan hasil ketat sebelum pengurutan agar alternatif tetap terpisah
if urutan == "Harga termurah":
    hasil = hasil.sort_values("harga", ascending=True)
elif urutan == "Jarak terdekat":
    hasil = hasil.sort_values("jarak_km", ascending=True)
else:
    hasil = hasil.sort_values("skor", ascending=False)
hasil = hasil.head(top_n).reset_index(drop=True)

def kartu_kos(r, idx, label="", key_prefix="hasil"):
    with st.container(border=True):
        a, b = st.columns([4, 1])
        with a:
            st.markdown(f"### {idx}. {r['nama_kos']}")
            st.caption(f"📍 {r['kecamatan']} · {r['jarak_km']:.1f} km dari {kampus} · Kos {r['jenis_kos']}")
            st.markdown(f"**{rupiah(r['harga'])}/bulan**  ·  {r['luas_kamar_m2']} m² · Kamar mandi {r['jenis_kamar_mandi'].lower()}")
            st.write("Fasilitas: " + (", ".join(r["daftar_fasilitas"]) if r["daftar_fasilitas"] else "Belum ada data fasilitas"))
            if fasilitas:
                st.caption(f"{int(r['fasilitas_terpenuhi'])} dari {len(fasilitas)} fasilitas pilihan terpenuhi · {r['kamar_tersedia']} kamar tersedia")
            st.markdown(f"[Lihat titik koordinat di Google Maps]({r['tautan_maps']})")
        with b:
            st.markdown(f'<div class="kosin-score">{r["kecocokan_persen"]:.1f}%</div>', unsafe_allow_html=True)
            st.caption("tingkat kecocokan")
            st.progress(min(max(float(r["skor"]), 0), 1))
            fid = str(r["id_kos"])
            if fid in st.session_state.favorit:
                if st.button("♥ Favorit", key=f"fav_{key_prefix}_{fid}"):
                    st.session_state.favorit.remove(fid)
                    st.rerun()
            else:
                if st.button("♡ Simpan", key=f"fav_{key_prefix}_{fid}"):
                    st.session_state.favorit.append(fid)
                    st.rerun()
        with st.expander("Lihat detail dan alasan rekomendasi"):
            st.write(r["deskripsi"])
            st.write(f"**Alamat:** {r['alamat']}")
            st.write(f"**Keamanan:** {r['keamanan']}")
            st.write(f"**Ketersediaan:** {r['kamar_tersedia']} dari {r['total_kamar']} kamar")
            st.markdown("**Rincian skor kecocokan**")
            for nama, kol in [("Fasilitas", "skor_fasilitas"), ("Harga", "skor_harga"), ("Jarak", "skor_jarak")]:
                nilai = float(r[kol]) * 100
                st.write(f"{nama}: **{nilai:.1f}%**")
                st.progress(min(max(nilai / 100, 0), 1))
            st.caption("Kontak dan foto pada dataset ini bersifat dummy/placeholder, sehingga tidak ditampilkan sebagai informasi nyata.")

tab_hasil, tab_favorit, tab_banding, tab_peta, tab_panduan, tab_tentang = st.tabs(
    ["🏠 Rekomendasi", "♥ Favorit", "⚖️ Bandingkan", "🗺️ Peta", "📖 Panduan", "ℹ️ Tentang sistem"])

with tab_hasil:
    if not hasil.empty:
        m1, m2, m3 = st.columns(3)
        m1.metric("Kos yang sesuai filter", len(hasil))
        m2.metric("Kecocokan tertinggi", f"{hasil['kecocokan_persen'].max():.1f}%")
        m3.metric("Rata-rata harga", rupiah(hasil["harga"].mean()))
        st.caption("Hasil diurutkan berdasarkan pilihanmu. Persentase menunjukkan skor gabungan fasilitas, harga, dan jarak.")
        for i, r in hasil.iterrows():
            kartu_kos(r, i + 1)
    else:
        st.info("Belum ada kos yang memenuhi seluruh batas preferensimu. Berikut alternatif terdekat; alternatif ini **tidak memenuhi semua batas ketat**.")
        alternatif = rekomendasi(df, kampus, harga_maks, jarak_maks, tipe, fasilitas, top_n=8,
                                 bobot=bobot, hanya_tersedia=hanya_tersedia, terapkan_batas=False)
        if alternatif.empty:
            st.warning("Belum ditemukan alternatif untuk tipe kos yang dipilih. Coba pilih tipe 'Semua' atau ubah preferensi.")
        else:
            for i, r in alternatif.iterrows():
                alasan = []
                if r["harga"] > harga_maks: alasan.append(f"harga lebih tinggi {rupiah(r['harga'] - harga_maks)} dari anggaran")
                if r["jarak_km"] > jarak_maks: alasan.append(f"jarak melebihi batas {r['jarak_km'] - jarak_maks:.1f} km")
                if hanya_tersedia and r["status_ketersediaan"] != "Tersedia": alasan.append("status kamar tidak tersedia")
                st.caption("Alternatif: " + ("; ".join(alasan) if alasan else "memiliki kecocokan preferensi, tetapi tidak masuk hasil utama"))
                kartu_kos(r, i + 1, "Alternatif")

with tab_favorit:
    favorit_df = df[df["id_kos"].astype(str).isin(st.session_state.favorit)].copy()
    if favorit_df.empty:
        st.info("Belum ada kos yang disimpan. Tekan ♡ Simpan pada kartu rekomendasi untuk menambah favorit.")
    else:
        st.write(f"**{len(favorit_df)} kos tersimpan**")
        for i, r in favorit_df.reset_index(drop=True).iterrows():
            # Hitung skor saat ini agar detail favorit menampilkan nilai yang konsisten
            satu = rekomendasi(df[df["id_kos"] == r["id_kos"]], kampus, harga_maks, jarak_maks,
                               tipe, fasilitas, top_n=1, bobot=bobot, hanya_tersedia=False,
                               terapkan_batas=False)
            if not satu.empty:
                kartu_kos(satu.iloc[0], i + 1, key_prefix="favorit")
            else:
                st.write(r["nama_kos"])

with tab_banding:
    sumber_banding = hasil if not hasil.empty else rekomendasi(
        df, kampus, harga_maks, jarak_maks, tipe, fasilitas, top_n=20,
        bobot=bobot, hanya_tersedia=hanya_tersedia, terapkan_batas=False)
    opsi = {f"{r.nama_kos} · {r.id_kos}": str(r.id_kos) for r in sumber_banding.itertuples()}
    pilihan = st.multiselect("Pilih maksimal 3 kos untuk dibandingkan", list(opsi.keys()),
                             max_selections=3, key="pilihan_banding_label")
    ids = [opsi[x] for x in pilihan]
    if ids:
        banding = rekomendasi(df[df["id_kos"].astype(str).isin(ids)], kampus, harga_maks, jarak_maks,
                              tipe, fasilitas, top_n=3, bobot=bobot, hanya_tersedia=False,
                              terapkan_batas=False)
        if not banding.empty:
            tampilan = banding[["nama_kos", "harga", "jarak_km", "jenis_kos", "jenis_kamar_mandi",
                               "luas_kamar_m2", "keamanan", "kamar_tersedia", "kecocokan_persen"]].copy()
            tampilan["harga"] = tampilan["harga"].apply(rupiah)
            tampilan["jarak_km"] = tampilan["jarak_km"].apply(lambda v: f"{v:.1f}")
            tampilan["kecocokan_persen"] = tampilan["kecocokan_persen"].apply(lambda v: f"{v:.1f}%")
            tampilan.columns = ["Nama kos", "Harga/bulan", "Jarak (km)", "Tipe", "Kamar mandi",
                                "Luas (m²)", "Keamanan", "Kamar tersedia", "Kecocokan"]
            # Tabel HTML bertema cream (tabel bawaan Streamlit ikut mode gelap)
            tabel_html = tampilan.to_html(index=False, border=0, classes="kosin-table", escape=True)
            tabel_html = "".join(line.strip() for line in tabel_html.splitlines())
            st.markdown(f'<div class="kosin-table-wrap">{tabel_html}</div>', unsafe_allow_html=True)
            st.caption("Perbandingan berdasarkan data yang tersedia pada dataset.")
    else:
        st.info("Pilih dua atau tiga kos dari daftar untuk melihat perbandingan.")

with tab_peta:
    peta = hasil if not hasil.empty else rekomendasi(df, kampus, harga_maks, jarak_maks, tipe,
        fasilitas, top_n=20, bobot=bobot, hanya_tersedia=hanya_tersedia, terapkan_batas=False)
    if not peta.empty:
        st.map(peta.rename(columns={"latitude": "lat", "longitude": "lon"})[["lat", "lon"]])
        st.caption("Peta menampilkan koordinat pada dataset simulasi, bukan titik kos terverifikasi.")
    else:
        st.info("Tidak ada titik lokasi untuk ditampilkan.")

# ---------------------------------------------------------------------------
# Panduan pengguna
# ---------------------------------------------------------------------------
with tab_panduan:
    st.markdown("### Cara menggunakan KOSIN")
    st.markdown("""
1. **Pilih lokasi tujuan** di panel kiri, misalnya kampus. Jarak setiap kos dihitung dari titik ini.
2. **Atur anggaran dan jarak maksimal.** Kos di atas batas itu tidak muncul di hasil utama.
3. **Pilih tipe kos dan fasilitas** yang kamu butuhkan, seperti WiFi, AC, atau kamar mandi dalam.
4. **Atur bobot** (opsional) kalau salah satu hal lebih penting bagimu, misalnya harga lebih penting daripada jarak.
5. **Lihat hasilnya** di tab Rekomendasi, lalu buka *Lihat detail* untuk melihat rincian skor.
6. **Simpan dan bandingkan.** Tekan ♡ Simpan untuk membuat daftar favorit, lalu bandingkan sampai 3 kos di tab Bandingkan.
""")
    st.markdown("### Istilah yang sering membingungkan")
    with st.expander("Apa arti persentase kecocokan?"):
        st.write("Nilai gabungan dari tiga hal: fasilitas, harga, dan jarak. Makin mendekati 100%, makin sesuai kos tersebut dengan preferensimu. "
                 "Angka ini bukan penilaian kualitas kos, hanya seberapa cocok dengan yang kamu isi.")
    with st.expander("Apa itu bobot rekomendasi?"):
        st.write("Bobot menentukan seberapa besar pengaruh tiap hal pada skor akhir. Contoh: bobot harga paling besar berarti kos murah akan lebih diutamakan. "
                 "Kamu tidak perlu membuat totalnya 1, sistem menyesuaikannya otomatis.")
    with st.expander("Kenapa hasilnya kosong atau muncul 'alternatif'?"):
        st.write("Artinya tidak ada kos yang memenuhi semua batas yang kamu tetapkan. Sistem lalu menampilkan kos terdekat dengan preferensimu, "
                 "disertai alasan mengapa kos itu belum memenuhi batas. Coba naikkan anggaran, perbesar jarak, atau kurangi fasilitas yang dipilih.")
    with st.expander("Apa maksud 'fasilitas terpenuhi'?"):
        st.write("Jumlah fasilitas pilihanmu yang dimiliki kos tersebut. Contoh: 2 dari 3 berarti kos punya dua dari tiga fasilitas yang kamu pilih.")
    with st.expander("Apa bedanya tipe kos Putra, Putri, dan Campur?"):
        st.write("Putra khusus laki-laki, Putri khusus perempuan, dan Campur bisa dihuni keduanya. Pilih *Semua* kalau tidak ingin membatasi.")
    with st.expander("Apakah data kos, kontak, dan koordinat di sini nyata?"):
        st.write("Belum. Dataset yang dipakai berupa data simulasi untuk demonstrasi, jadi nama, alamat, kontak, foto, dan koordinat tidak boleh dianggap sebagai informasi kos yang sebenarnya.")

# ---------------------------------------------------------------------------
# Tentang sistem
# ---------------------------------------------------------------------------
with tab_tentang:
    st.markdown("### Sistem Rekomendasi Kos Berdasarkan Preferensi Pengguna Menggunakan Metode Content-Based Filtering Berbasis Streamlit")
    st.markdown("""
**Topik:** Pengembangan Sistem Rekomendasi

**Studi kasus:** Kesulitan calon penghuni dalam menemukan tempat kos yang sesuai dengan kebutuhan, anggaran, lokasi, dan fasilitas yang diinginkan.
""")
    st.markdown("#### Deskripsi sistem")
    st.write("Sistem yang dikembangkan merupakan aplikasi berbasis web menggunakan Streamlit yang bertujuan membantu calon penghuni menemukan tempat kos sesuai preferensi masing-masing. "
             "Pengguna dapat menentukan kriteria pencarian, seperti harga maksimal, lokasi atau kampus tujuan, jarak maksimal, tipe kos, serta fasilitas yang diinginkan, "
             "seperti AC, WiFi, kamar mandi dalam, kasur, lemari, dan fasilitas lainnya.")
    st.write("Sistem akan mengolah preferensi pengguna dan mencocokkannya dengan dataset tempat kos menggunakan metode Content-Based Filtering. "
             "Hasil pencocokan kemudian digunakan untuk memberikan rekomendasi kos berdasarkan tingkat kecocokan tertinggi. "
             "Setiap rekomendasi dilengkapi dengan informasi harga, lokasi, fasilitas, dan persentase kecocokan agar pengguna dapat membandingkan pilihan kos dengan lebih mudah.")
    st.markdown("#### Tujuan")
    st.markdown("""
1. Membantu calon penghuni menemukan kos sesuai kebutuhan dan anggaran.
2. Menerapkan metode Content-Based Filtering pada sistem rekomendasi.
3. Menghasilkan rekomendasi berdasarkan kecocokan preferensi pengguna dengan karakteristik kos.
4. Mengimplementasikan sistem rekomendasi berbasis web menggunakan Streamlit dan mempublikasikannya agar dapat diakses secara umum.
""")
    st.markdown("#### Bagaimana rekomendasi dibuat?")
    st.write("Sistem menggunakan pendekatan Content-Based Filtering: karakteristik setiap kos dibandingkan dengan preferensi yang dimasukkan pengguna.")
    st.markdown(r"""
**Skor akhir = (bobot fasilitas × skor fasilitas) + (bobot harga × skor harga) + (bobot jarak × skor jarak)**

- **Fasilitas:** persentase fasilitas yang dipilih pengguna dan tersedia pada kos.
- **Harga:** skor semakin tinggi ketika harga semakin rendah dibanding anggaran maksimal.
- **Jarak:** skor semakin tinggi ketika lokasi kos semakin dekat dengan kampus tujuan.
- **Filter utama:** anggaran, jarak, tipe kos, dan ketersediaan kamar diterapkan sebelum hasil utama ditampilkan.
""")
    st.info("Bobot yang dimasukkan dinormalisasi otomatis agar totalnya menjadi 1. Jika tidak memilih fasilitas, bobot fasilitas dinonaktifkan dan bobot harga serta jarak disesuaikan.")
    st.markdown("#### Batasan data")
    st.write("Dataset bawaan merupakan data sintetis untuk demonstrasi. Sebelum digunakan untuk keputusan tempat tinggal nyata, data perlu diganti atau diverifikasi melalui survei langsung.")

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="kosin-footer">'
    '<div class="kf-grid">'
    '<div>'
    '<div class="kf-brand">KOSIN</div>'
    '<div class="kf-text">Sistem rekomendasi kos berbasis preferensi pengguna, dibuat untuk membantu calon penghuni menemukan kos yang sesuai anggaran, lokasi, dan fasilitas.</div>'
    '</div>'
    '<div>'
    '<div class="kf-title">Fitur</div>'
    '<ul><li>Rekomendasi kos</li><li>Simpan favorit</li><li>Bandingkan kos</li><li>Peta lokasi</li></ul>'
    '</div>'
    '<div>'
    '<div class="kf-title">Cara pakai</div>'
    '<ul><li>Isi preferensi di panel kiri</li><li>Lihat skor kecocokan</li><li>Simpan dan bandingkan</li><li>Baca tab Panduan</li></ul>'
    '</div>'
    '<div>'
    '<div class="kf-title">Teknologi</div>'
    '<ul><li>Content-Based Filtering</li><li>Python dan Pandas</li><li>Streamlit</li></ul>'
    '</div>'
    '</div>'
    '<div class="kf-bottom">© 2026 KOSIN. Sistem Rekomendasi Kos Banyuwangi, prototipe akademik. Data kos pada aplikasi ini berupa simulasi dan bukan informasi kos yang sebenarnya.</div>'
    '</div>', unsafe_allow_html=True)