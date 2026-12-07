"""Mesin Content-Based Filtering untuk rekomendasi kos Banyuwangi."""
import numpy as np
import pandas as pd

FASILITAS_KOLOM = {
    "AC": "AC",
    "WiFi": "wifi",
    "Kamar Mandi Dalam": "kamar_mandi_dalam",
    "Tempat Tidur": "tempat_tidur",
    "Lemari": "lemari",
    "Parkir": "parkir",
    "Dapur Bersama": "dapur",
    "Laundry": "laundry",
    "Listrik Termasuk": "listrik_termasuk",
    "Air Termasuk": "air_termasuk",
    "Akses 24 Jam": "akses_24_jam",
}
FASILITAS = list(FASILITAS_KOLOM.keys())

KAMPUS = {
    "Politeknik Negeri Banyuwangi": (-8.29539, 114.30729),
    "STIKES Banyuwangi": (-8.20704, 114.36002),
    "STIKOM PGRI Banyuwangi": (-8.22124, 114.36797),
    "Universitas PGRI Banyuwangi": (-8.22719, 114.37234),
    "Sekolah Tinggi Islam Blambangan Banyuwangi": (-8.41309, 114.25022),
    "Sekolah Tinggi Ekonomi Syariah Ihya Ulumiddin": (-8.29398, 114.24628),
    "STAI Darul Ulum Banyuwangi": (-8.48105, 114.33643),
    "Akademi Kesehatan Rustida": (-8.29741, 114.03033),
}


def haversine_km(lat1, lon1, lat2, lon2):
    """Menghitung jarak garis lurus dua koordinat dalam kilometer."""
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dp = p2 - p1
    dl = np.radians(lon2) - np.radians(lon1)
    a = np.sin(dp / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


def load_data(path):
    df = pd.read_csv(path)
    df["kamar_mandi_dalam"] = (df["jenis_kamar_mandi"] == "Dalam").astype(int)
    df["daftar_fasilitas"] = df.apply(
        lambda r: [nama for nama, kol in FASILITAS_KOLOM.items() if int(r[kol]) == 1], axis=1)
    df["tautan_maps"] = (
        "https://www.google.com/maps/search/?api=1&query="
        + df["latitude"].astype(str) + "," + df["longitude"].astype(str)
    )
    return df


def rekomendasi(df, kampus, harga_maks, jarak_maks_km, tipe, fasilitas_dipilih,
                top_n=10, bobot=(0.5, 0.25, 0.25), hanya_tersedia=True,
                terapkan_batas=True):
    """
    Content-Based Filtering berbasis karakteristik kos.

    Skor fasilitas mengukur proporsi fasilitas pilihan pengguna yang tersedia.
    Skor harga dan jarak dinormalisasi terhadap batas preferensi. Bobot dinormalisasi
    sehingga jumlahnya 1. Filter ketat dapat dimatikan khusus untuk menampilkan alternatif.
    """
    hasil = df.copy()
    lat_k, lon_k = KAMPUS[kampus]
    hasil["jarak_km"] = haversine_km(
        hasil["latitude"], hasil["longitude"], lat_k, lon_k
    )

    if terapkan_batas:
        mask = (hasil["harga"] <= harga_maks) & (hasil["jarak_km"] <= jarak_maks_km)
        if tipe != "Semua":
            mask &= hasil["jenis_kos"] == tipe
        if hanya_tersedia:
            mask &= hasil["status_ketersediaan"] == "Tersedia"
        hasil = hasil[mask].copy()
    else:
        if tipe != "Semua":
            hasil = hasil[hasil["jenis_kos"] == tipe].copy()
        if hanya_tersedia:
            hasil = hasil[hasil["status_ketersediaan"] == "Tersedia"].copy()

    if hasil.empty:
        return hasil

    fasilitas_dipilih = list(fasilitas_dipilih or [])
    if fasilitas_dipilih:
        # Coverage: tidak menghukum kos karena memiliki fasilitas tambahan.
        hasil["fasilitas_terpenuhi"] = [
            len(set(fasilitas_dipilih) & set(d)) for d in hasil["daftar_fasilitas"]
        ]
        hasil["skor_fasilitas"] = hasil["fasilitas_terpenuhi"] / len(fasilitas_dipilih)
    else:
        hasil["fasilitas_terpenuhi"] = 0
        hasil["skor_fasilitas"] = 1.0

    # Harga yang mencapai batas memperoleh skor 0.5; harga lebih murah memperoleh skor lebih tinggi.
    hasil["skor_harga"] = (1 - 0.5 * hasil["harga"] / max(float(harga_maks), 1)).clip(0, 1)
    # Untuk alternatif di luar batas, skor tetap dibatasi pada 0 agar tidak negatif.
    hasil["skor_jarak"] = (1 - hasil["jarak_km"] / max(float(jarak_maks_km), 0.001)).clip(0, 1)

    w_f, w_h, w_j = [max(float(x), 0.0) for x in bobot]
    if not fasilitas_dipilih:
        w_f = 0.0
    total = w_f + w_h + w_j
    if total == 0:
        w_h, w_j, total = 0.5, 0.5, 1.0
    w_f, w_h, w_j = w_f / total, w_h / total, w_j / total

    hasil["sim_fasilitas"] = hasil["skor_fasilitas"]
    hasil["skor"] = (
        w_f * hasil["skor_fasilitas"]
        + w_h * hasil["skor_harga"]
        + w_j * hasil["skor_jarak"]
    )
    hasil["kecocokan_persen"] = (hasil["skor"] * 100).round(1)
    return hasil.sort_values("skor", ascending=False).head(top_n).reset_index(drop=True)
