# KOSIN — Sistem Rekomendasi Kos Banyuwangi

Aplikasi Streamlit untuk memberikan rekomendasi kos berdasarkan preferensi pengguna dengan pendekatan Content-Based Filtering.

## Fitur
- Preferensi kampus/lokasi tujuan, anggaran, jarak, tipe kos, fasilitas, dan ketersediaan kamar.
- Rekomendasi dengan skor kecocokan dan rincian skor fasilitas, harga, serta jarak.
- Pengurutan berdasarkan kecocokan, harga, atau jarak.
- Detail informasi kos dan tautan Google Maps.
- Daftar favorit berbasis session.
- Perbandingan maksimal tiga kos.
- Peta lokasi hasil rekomendasi.
- Rekomendasi alternatif jika tidak ada hasil yang memenuhi seluruh batas.
- Tema antarmuka cream dan merah.

## Struktur
| File | Fungsi |
|---|---|
| `dataset_kos_banyuwangi_500.csv` | Dataset 500 kos (data sintetis/simulasi) |
| `recommender.py` | Perhitungan skor Content-Based Filtering |
| `rekomendasi_kos.ipynb` | Notebook eksplorasi dan evaluasi |
| `app.py` | Aplikasi Streamlit |
| `requirements.txt` | Dependensi |

## Menjalankan di Windows
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Publikasi
1. Unggah seluruh file proyek ke repository GitHub.
2. Buka https://share.streamlit.io dan login dengan GitHub.
3. Pilih **Create app**, tentukan repository, branch, dan `app.py`.
4. Klik **Deploy**.

## Catatan penting dataset
Dataset bawaan berisi data sintetis. Nama, alamat, kontak, foto, dan koordinat adalah data simulasi/dummy dan bukan informasi kos nyata yang telah diverifikasi. Untuk penggunaan publik, lakukan pendataan atau verifikasi terlebih dahulu. Koordinat kampus dan jarak merupakan acuan prototipe; jarak Haversine adalah jarak garis lurus, bukan estimasi waktu/rute perjalanan.
