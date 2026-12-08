import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import streamlit as st

from recommender import FASILITAS, KAMPUS, load_data, rekomendasi

st.set_page_config(page_title="KOSIN | Rekomendasi Kos", layout="wide")

DATA_PATH = os.path.join(os.path.dirname(__file__), "dataset_kos_banyuwangi_500.csv")
PENANDA = " (pencarian)"  # penanda lokasi yang diketik pengguna

# ---------------------------------------------------------------------------
# Tema cream-merah
# ---------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

:root {
  --cream:#F7F0E6; --cream2:#FFFDF9; --sand:#EFE2D2; --line:#E2D0BC; --zebra:#FBF5EC;
  --red:#B04848; --maroon:#7A3338; --brick:#8E3B40;
  --ink:#3B2F28; --muted:#6B5B50; --onred:#FFF8EE;
}

/* ---------- Dasar ---------- */
html { font-size:14px; }
html, body, .stApp { background:var(--cream) !important; color-scheme:light !important; }
.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp button, .stApp td, .stApp th {
  font-family:'Plus Jakarta Sans', system-ui, sans-serif;
}
.stApp p, .stApp li, .stApp label { color:var(--ink); }
.stApp [data-testid="stCaptionContainer"] p { color:var(--muted) !important; }
.stApp a { color:var(--red); font-weight:600; }
[data-testid="stHeader"] { background:transparent; }
.block-container { padding-top:2rem; padding-bottom:2rem; max-width:1150px; }
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {
  font-family:'Bricolage Grotesque',sans-serif !important; color:var(--maroon) !important;
}
.stApp h3 { font-size:1.25rem; }
.stApp h4 { font-size:1.1rem; }

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] { background:var(--sand) !important; border-right:1px solid var(--line); }
[data-testid="stSidebar"] h2 { font-size:1.2rem; }
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p { color:var(--maroon); font-weight:600; }

/* ---------- Input & dropdown ---------- */
div[data-baseweb="select"] > div, div[data-baseweb="input"], div[data-baseweb="base-input"], .stApp input {
  background-color:#FFF9F5 !important; color:#71383A !important;
}
div[data-baseweb="select"] > div { border:1px solid #D9B9A8 !important; border-radius:10px !important; }
div[data-baseweb="select"] svg { color:#B66B65 !important; fill:#B66B65 !important; }
div[data-baseweb="popover"] > div, div[data-baseweb="popover"] ul, ul[role="listbox"] {
  background-color:#FFF9F5 !important;
}
[role="option"], [role="option"] * { color:#71383A !important; }
[role="option"]:hover, [role="option"][aria-selected="true"] { background-color:#EAD5C9 !important; }
span[data-baseweb="tag"] { background-color:var(--red) !important; border-radius:7px !important; }
span[data-baseweb="tag"] * { color:var(--onred) !important; fill:var(--onred) !important; }

/* ---------- Metrik, kartu, expander, notifikasi ---------- */
div[data-testid="stMetric"] { background:var(--cream2); border:1px solid var(--line); padding:12px 14px; border-radius:14px; }
[data-testid="stMetricLabel"] p { color:var(--muted) !important; font-weight:600; }
[data-testid="stMetricValue"] { color:var(--maroon) !important; font-size:1.6rem; font-weight:800; }
div[data-testid="stVerticalBlockBorderWrapper"] { border-color:var(--line); border-radius:16px; }
[data-testid="stExpander"] { background:var(--cream); border-radius:12px; }
[data-testid="stExpander"] summary p { color:var(--maroon) !important; font-weight:600; }
div[data-testid="stAlertContainer"] { background:#FBEEDF !important; border-radius:12px; }
div[data-testid="stAlertContainer"] p { color:var(--ink) !important; }

/* ---------- Tombol, tab, progress ---------- */
.stButton>button { background:var(--red); border:0; border-radius:10px; font-weight:600; }
.stButton>button p { color:var(--onred) !important; }
.stButton>button:hover { background:var(--maroon); }
div[data-baseweb="tab-list"] { gap:6px; flex-wrap:wrap; }
button[data-baseweb="tab"] { background:var(--sand); border-radius:9px; padding:6px 14px; height:auto; }
button[data-baseweb="tab"] p { color:var(--maroon) !important; font-weight:600; }
button[data-baseweb="tab"][aria-selected="true"] { background:var(--red); }
button[data-baseweb="tab"][aria-selected="true"] p { color:var(--onred) !important; }
div[data-baseweb="tab-highlight"], div[data-baseweb="tab-border"] { background:transparent !important; }
[data-testid="stProgress"] > div > div > div > div { background-color:var(--red); }

/* ---------- Hero ---------- */
.kosin-hero { margin-bottom:14px; padding:26px 28px; border-radius:18px;
  background:linear-gradient(120deg,var(--brick),#C25555); }
.stApp .kosin-hero .kosin-eyebrow { color:#FBEBDD; font-size:12px; font-weight:600; }
.stApp .kosin-hero h1 { color:var(--onred) !important; margin:6px 0; padding:0; font-size:clamp(22px,3.4vw,34px); line-height:1.2; }
.stApp .kosin-hero .kosin-sub { color:#FBEBDD; font-size:14px; line-height:1.55; }

/* ---------- Kartu deskripsi ---------- */
.kosin-about { background:var(--cream2); border:1px solid var(--line); border-left:4px solid var(--red);
  border-radius:12px; padding:12px 16px; margin-bottom:14px; }
.stApp .kosin-about .ka-title { color:var(--maroon); font-weight:700; font-size:14px; line-height:1.4; }
.stApp .kosin-about .ka-text { color:var(--ink); font-size:13px; line-height:1.6; margin-top:4px; }
.kosin-score { color:var(--red); font-family:'Bricolage Grotesque',sans-serif; font-weight:800; font-size:24px; }

/* ---------- Tabel perbandingan ---------- */
.kosin-table-wrap { overflow-x:auto; border:1px solid var(--line); border-radius:12px; background:var(--cream2); }
.stApp table.kosin-table { width:100%; border-collapse:collapse; font-size:13px; }
.stApp table.kosin-table th { background:var(--sand); color:var(--maroon); text-align:left; padding:9px 12px; white-space:nowrap; border:0; }
.stApp table.kosin-table td { color:var(--ink); padding:9px 12px; border:0; border-top:1px solid var(--line); white-space:nowrap; }
.stApp table.kosin-table tr:nth-child(even) td { background:var(--zebra); }

/* ---------- Footer ---------- */
.kosin-footer { margin-top:36px; padding:20px; border-radius:16px; background:var(--brick); text-align:center; }
.stApp .kosin-footer div { color:#FBEBDD; font-size:13px; line-height:1.7; }
.stApp .kosin-footer .kf-brand { color:var(--onred); font-family:'Bricolage Grotesque',sans-serif; font-weight:800; font-size:20px; }

/* ---------- Mobile ---------- */
@media (max-width:640px) {
  html { font-size:13px; }
  .block-container { padding:3rem .8rem 1.5rem; }
  .kosin-hero { padding:18px 16px; }
  .stApp .kosin-hero h1 { font-size:20px; }
  .stApp .kosin-hero .kosin-sub, .stApp .kosin-about .ka-title { font-size:12.5px; }
  .stApp .kosin-about .ka-text, .stApp .kosin-footer div { font-size:12px; }
  .stApp h3 { font-size:1.1rem; }
  button[data-baseweb="tab"] { padding:5px 10px; }
  [data-testid="stMetricValue"] { font-size:1.35rem; }
  .kosin-score { font-size:20px; }
  .stApp table.kosin-table { font-size:12px; }
}
</style>
""", unsafe_allow_html=True)


def rupiah(x):
    return f"Rp {x:,.0f}".replace(",", ".")


@st.cache_data
def muat():
    return load_data(DATA_PATH)


@st.cache_data(show_spinner="Mencari lokasi...")
def cari_lokasi(nama):
    # 1. Cari di OpenStreetMap, dibatasi wilayah sekitar Banyuwangi
    params = urlencode({"q": nama, "format": "json", "limit": 1,
                        "viewbox": "113.9,-7.9,114.6,-8.8", "bounded": 1})
    req = Request(f"https://nominatim.openstreetmap.org/search?{params}",
                  headers={"User-Agent": "KOSIN-prototipe-akademik"})
    with urlopen(req, timeout=10) as res:
        data = json.load(res)
    if data:
        return float(data[0]["lat"]), float(data[0]["lon"]), data[0]["display_name"]

    # 2. Kalau tidak ketemu, pakai nama kecamatan yang ada di ketikan
    data_kos = muat()
    for kec in data_kos["kecamatan"].dropna().unique():
        if kec.lower() in nama.lower():
            area = data_kos[data_kos["kecamatan"] == kec]
            return (float(area["latitude"].mean()), float(area["longitude"].mean()),
                    f"perkiraan titik tengah Kecamatan {kec}")
    return None


df = muat()
if "favorit" not in st.session_state:
    st.session_state.favorit = []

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
    '<div class="ka-text">Isi preferensimu di panel samping. Sistem mencocokkannya dengan data kos, lalu menampilkan pilihan dengan kecocokan tertinggi. '
    'Bingung dengan istilahnya? Buka tab <b>Panduan</b>.</div>'
    '</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## Preferensi pencarian")
    daftar_kampus = [k for k in KAMPUS if not k.endswith(PENANDA)]
    kampus = st.selectbox("Kampus / lokasi tujuan", daftar_kampus + ["Lainnya"],
                          help="Jarak setiap kos dihitung dari lokasi ini.")

    if kampus == "Lainnya":
        ketik = st.text_input("Ketik lokasi tujuan", placeholder="Contoh: Stasiun Rogojampi").strip()
        kampus = daftar_kampus[0]
        ditemukan = False
        if ketik:
            try:
                lokasi = cari_lokasi(ketik)
                if lokasi:
                    kampus = ketik + PENANDA
                    KAMPUS[kampus] = lokasi[:2]
                    ditemukan = True
                    st.caption(f"Ditemukan: {lokasi[2]}")
                else:
                    st.warning("Lokasi tidak ditemukan. Coba nama yang lebih umum.")
            except (OSError, ValueError):
                st.error("Gagal mencari lokasi. Periksa koneksi internet.")
        if not ditemukan:
            st.info(f"Sementara jarak dihitung dari {kampus}.")

    harga_maks = st.slider("Anggaran maksimal per bulan", 300_000, 1_700_000, 800_000, 50_000, format="Rp %d",
                           help="Kos dengan harga di atas angka ini tidak masuk hasil utama.")
    jarak_maks = st.slider("Jarak maksimal", 1, 30, 10, format="%d km",
                           help="Kos yang lebih jauh dari batas ini tidak masuk hasil utama.")
    tipe = st.selectbox("Tipe kos", ["Semua", "Putra", "Putri", "Campur"],
                        help="Pilih 'Semua' untuk menampilkan semua tipe kos.")
    fasilitas = st.multiselect("Fasilitas yang dibutuhkan", FASILITAS, default=["WiFi", "Kamar Mandi Dalam"],
                               help="Semakin banyak fasilitas pilihanmu yang dimiliki kos, semakin tinggi skornya.")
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

if urutan == "Harga termurah":
    hasil = hasil.sort_values("harga", ascending=True)
elif urutan == "Jarak terdekat":
    hasil = hasil.sort_values("jarak_km", ascending=True)
else:
    hasil = hasil.sort_values("skor", ascending=False)
hasil = hasil.head(top_n).reset_index(drop=True)


def kartu_kos(r, idx, key_prefix="hasil"):
    with st.container(border=True):
        a, b = st.columns([4, 1])
        with a:
            st.markdown(f"### {idx}. {r['nama_kos']}")
            st.caption(f"{r['kecamatan']} · {r['jarak_km']:.1f} km dari {kampus} · Kos {r['jenis_kos']}")
            st.markdown(f"**{rupiah(r['harga'])}/bulan**  ·  {r['luas_kamar_m2']} m² · Kamar mandi {r['jenis_kamar_mandi'].lower()}")
            st.write("Fasilitas: " + (", ".join(r["daftar_fasilitas"]) if r["daftar_fasilitas"] else "Belum ada data fasilitas"))
            if fasilitas:
                st.caption(f"{int(r['fasilitas_terpenuhi'])} dari {len(fasilitas)} fasilitas pilihan terpenuhi · {r['kamar_tersedia']} kamar tersedia")
            st.markdown(f"[Lihat titik koordinat di Google Maps]({r['tautan_maps']})")
        with b:
            st.markdown(f'<div class="kosin-score">{r["kecocokan_persen"]:.1f}%</div>', unsafe_allow_html=True)
            st.caption("tingkat kecocokan")
            st.progress(min(max(float(r["skor"]), 0.0), 1.0))
            fid = str(r["id_kos"])
            tersimpan = fid in st.session_state.favorit
            if st.button("Hapus favorit" if tersimpan else "Simpan", key=f"fav_{key_prefix}_{fid}"):
                if tersimpan:
                    st.session_state.favorit.remove(fid)
                else:
                    st.session_state.favorit.append(fid)
                st.rerun()
        with st.expander("Lihat detail dan alasan rekomendasi"):
            st.write(r["deskripsi"])
            st.write(f"**Alamat:** {r['alamat']}")
            st.write(f"**Keamanan:** {r['keamanan']}")
            st.write(f"**Ketersediaan:** {r['kamar_tersedia']} dari {r['total_kamar']} kamar")
            st.markdown("**Rincian skor kecocokan**")
            for nama, kol in [("Fasilitas", "skor_fasilitas"), ("Harga", "skor_harga"), ("Jarak", "skor_jarak")]:
                nilai = float(r[kol])
                st.write(f"{nama}: **{nilai * 100:.1f}%**")
                st.progress(min(max(nilai, 0.0), 1.0))


tab_hasil, tab_panduan, tab_favorit, tab_banding, tab_peta, tab_tentang = st.tabs(
    ["Rekomendasi", "Panduan", "Favorit", "Bandingkan", "Peta", "Tentang sistem"])

with tab_hasil:
    if not hasil.empty:
        m1, m2, m3 = st.columns(3)
        m1.metric("Kos yang ditampilkan", len(hasil))
        m2.metric("Kecocokan tertinggi", f"{hasil['kecocokan_persen'].max():.1f}%")
        m3.metric("Rata-rata harga", rupiah(hasil["harga"].mean()))
        st.caption("Hasil diurutkan berdasarkan pilihanmu. Persentase menunjukkan skor gabungan fasilitas, harga, dan jarak.")
        for i, r in hasil.iterrows():
            kartu_kos(r, i + 1)
    else:
        st.info("Belum ada kos yang memenuhi seluruh batas preferensimu. Berikut alternatif terdekat; alternatif ini **tidak memenuhi semua batas**.")
        alternatif = rekomendasi(df, kampus, harga_maks, jarak_maks, tipe, fasilitas, top_n=8,
                                 bobot=bobot, hanya_tersedia=hanya_tersedia, terapkan_batas=False)
        if alternatif.empty:
            st.warning("Belum ditemukan alternatif. Coba pilih tipe 'Semua' atau ubah preferensi.")
        else:
            for i, r in alternatif.reset_index(drop=True).iterrows():
                alasan = []
                if r["harga"] > harga_maks:
                    alasan.append(f"harga lebih tinggi {rupiah(r['harga'] - harga_maks)} dari anggaran")
                if r["jarak_km"] > jarak_maks:
                    alasan.append(f"jarak melebihi batas {r['jarak_km'] - jarak_maks:.1f} km")
                if hanya_tersedia and r["status_ketersediaan"] != "Tersedia":
                    alasan.append("status kamar tidak tersedia")
                st.caption("Alternatif: " + ("; ".join(alasan) if alasan else "tidak masuk hasil utama"))
                kartu_kos(r, i + 1)

with tab_favorit:
    favorit_df = df[df["id_kos"].astype(str).isin(st.session_state.favorit)]
    if favorit_df.empty:
        st.info("Belum ada kos yang disimpan. Tekan tombol Simpan pada kartu rekomendasi.")
    else:
        st.write(f"**{len(favorit_df)} kos tersimpan**")
        for i, r in favorit_df.reset_index(drop=True).iterrows():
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
            tabel_html = tampilan.to_html(index=False, border=0, classes="kosin-table", escape=True)
            tabel_html = "".join(line.strip() for line in tabel_html.splitlines())
            st.markdown(f'<div class="kosin-table-wrap">{tabel_html}</div>', unsafe_allow_html=True)
            st.caption("Perbandingan berdasarkan data yang tersedia pada dataset.")
    else:
        st.info("Pilih dua atau tiga kos dari daftar untuk melihat perbandingan.")

with tab_peta:
    peta = hasil if not hasil.empty else rekomendasi(
        df, kampus, harga_maks, jarak_maks, tipe, fasilitas, top_n=20,
        bobot=bobot, hanya_tersedia=hanya_tersedia, terapkan_batas=False)
    if not peta.empty:
        st.map(peta.rename(columns={"latitude": "lat", "longitude": "lon"})[["lat", "lon"]])
        st.caption("Peta menampilkan koordinat pada dataset simulasi, bukan titik kos terverifikasi.")
    else:
        st.info("Tidak ada titik lokasi untuk ditampilkan.")

with tab_panduan:
    st.markdown("### Cara menggunakan KOSIN")
    st.caption("Ikuti langkah berikut dari atas ke bawah. Di HP, buka panel preferensi lewat tombol panah di pojok kiri atas.")

    st.markdown("""
#### Langkah 1: Isi preferensi
- **Kampus / lokasi tujuan:** tempat yang sering kamu datangi. Kalau tidak ada di daftar, pilih **Lainnya**, ketik nama tempatnya, lalu tekan Enter.
- **Anggaran maksimal:** biaya kos paling mahal yang sanggup kamu bayar per bulan.
- **Jarak maksimal:** jarak terjauh dari lokasi tujuan yang masih kamu terima.
- **Tipe kos:** Putra, Putri, Campur, atau Semua.
- **Fasilitas:** centang atau pilih yang benar-benar kamu butuhkan.
- **Hanya kos dengan kamar tersedia:** biarkan aktif agar kos yang penuh tidak ditampilkan.

#### Langkah 2: Tentukan prioritas (boleh dilewati)
Geser **bobot** Fasilitas, Harga, dan Jarak. Makin besar angkanya, makin penting hal itu dalam penilaian.

#### Langkah 3: Baca hasilnya
Buka tab **Rekomendasi**. Setiap kartu menampilkan harga, jarak, fasilitas, dan persentase kecocokan.
Klik **Lihat detail dan alasan rekomendasi** untuk melihat alamat dan rincian skor.

#### Langkah 4: Simpan dan bandingkan
- Tekan **Simpan** pada kartu, lalu lihat daftarnya di tab **Favorit**. Daftar ini hilang kalau halaman dimuat ulang.
- Di tab **Bandingkan**, pilih 2 sampai 3 kos untuk melihat perbedaannya dalam satu tabel.
- Di tab **Peta**, lihat sebaran lokasi kos hasil pencarian.
""")

    st.markdown("### Contoh pencarian")
    st.info("Kamu mahasiswi dengan anggaran Rp 700.000 dan butuh WiFi. Pilih kampusmu, geser anggaran ke 700.000, "
            "pilih tipe **Putri**, lalu pilih fasilitas **WiFi**. Kalau ingin yang paling hemat, "
            "ubah **Urutkan hasil** menjadi **Harga termurah**.")

    st.markdown("### Pertanyaan yang sering muncul")
    with st.expander("Apa arti persentase kecocokan?"):
        st.markdown("""
Angka yang menunjukkan **seberapa sesuai** sebuah kos dengan isianmu. Makin mendekati 100%, makin sesuai.
Angka ini bukan penilaian bagus atau buruknya kos.
""")
    with st.expander("Bagaimana cara kerja bobot?"):
        st.markdown("""
Misalnya bobot Fasilitas 0,50, Harga 0,25, dan Jarak 0,25. Sebuah kos mendapat skor
fasilitas 100%, harga 60%, dan jarak 80%.

**Kecocokan = (0,50 × 100) + (0,25 × 60) + (0,25 × 80) = 85%**

Total bobot tidak harus 1 karena sistem menyesuaikannya otomatis.
""")
    with st.expander("Apa maksud '1 dari 2 fasilitas terpenuhi'?"):
        st.write("Kamu memilih 2 fasilitas, dan kos tersebut hanya memiliki 1 di antaranya.")
    with st.expander("Kenapa yang muncul kos 'alternatif'?"):
        st.markdown("""
Tidak ada kos yang memenuhi semua batasmu. Di atas setiap kartu tertulis alasannya, misalnya harga melebihi anggaran.

Coba salah satu cara ini:
- Naikkan anggaran.
- Perbesar jarak maksimal.
- Ubah tipe kos menjadi **Semua**.
""")
    with st.expander("Kenapa lokasi yang saya ketik tidak ditemukan?"):
        st.write("Tidak semua tempat terdaftar di peta yang dipakai sistem. Ketik nama yang lebih umum, "
                 "atau tambahkan nama kecamatannya. Pencarian lokasi juga membutuhkan internet.")
    with st.expander("Apa bedanya kos Putra, Putri, dan Campur?"):
        st.write("Putra khusus laki-laki, Putri khusus perempuan, dan Campur bisa dihuni keduanya.")

with tab_tentang:
    st.markdown("### Sistem Rekomendasi Kos Berdasarkan Preferensi Pengguna Menggunakan Metode Content-Based Filtering Berbasis Streamlit")
    st.markdown("""
**Topik:** Pengembangan Sistem Rekomendasi

**Studi kasus:** Kesulitan calon penghuni dalam menemukan tempat kos yang sesuai dengan kebutuhan, anggaran, lokasi, dan fasilitas yang diinginkan.
""")
    st.markdown("#### Deskripsi sistem")
    st.write("Sistem yang dikembangkan merupakan aplikasi berbasis web menggunakan Streamlit yang bertujuan membantu calon penghuni menemukan tempat kos sesuai preferensi masing-masing. "
             "Pengguna dapat menentukan harga maksimal, lokasi atau kampus tujuan, jarak maksimal, tipe kos, serta fasilitas yang diinginkan.")
    st.write("Sistem mencocokkan preferensi pengguna dengan dataset tempat kos menggunakan metode Content-Based Filtering, "
             "lalu memberikan rekomendasi berdasarkan tingkat kecocokan tertinggi.")
    st.markdown("#### Tujuan")
    st.markdown("""
1. Membantu calon penghuni menemukan kos sesuai kebutuhan dan anggaran.
2. Menerapkan metode Content-Based Filtering pada sistem rekomendasi.
3. Menghasilkan rekomendasi berdasarkan kecocokan preferensi pengguna dengan karakteristik kos.
4. Mengimplementasikan sistem rekomendasi berbasis web menggunakan Streamlit.
""")
    st.markdown("#### Bagaimana rekomendasi dibuat?")
    st.markdown("""
**Skor akhir = (bobot fasilitas × skor fasilitas) + (bobot harga × skor harga) + (bobot jarak × skor jarak)**

- **Fasilitas:** persentase fasilitas pilihan pengguna yang tersedia pada kos.
- **Harga:** skor semakin tinggi ketika harga semakin rendah dibanding anggaran maksimal.
- **Jarak:** skor semakin tinggi ketika kos semakin dekat dengan lokasi tujuan.
- **Filter utama:** anggaran, jarak, tipe kos, dan ketersediaan kamar.
""")
    st.info("Bobot dinormalisasi otomatis agar totalnya 1. Jika tidak memilih fasilitas, bobot fasilitas dinonaktifkan.")
    st.markdown("#### Batasan data")
    st.write("Dataset bawaan merupakan data sintetis untuk demonstrasi. Sebelum digunakan untuk keputusan nyata, data perlu diverifikasi melalui survei langsung.")

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="kosin-footer">'
    '<div class="kf-brand">KOSIN</div>'
    '<div>Tugas Akhir / Final Project Sistem Pendukung Keputusan</div>'
    '<div>Naura Ulfatin Nadya · Shavira Nindya Putriawan · Rahma Titis Pratiwi · Moh. Andy Yusril</div>'
    '</div>', unsafe_allow_html=True)