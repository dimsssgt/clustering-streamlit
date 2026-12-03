# Clustering Pola Konsumsi Transportasi Online Indore OLA

Aplikasi web berbasis Streamlit untuk mengelompokkan pelanggan transportasi online Indore OLA dengan algoritma K-Means. Aplikasi ini menghitung fitur per pelanggan, memilih jumlah klaster (K) terbaik dengan Silhouette Score, lalu menampilkan hasilnya dalam bentuk ringkasan, grafik, dan tabel.

## Fitur

- **Clustering otomatis** dengan dataset bawaan, dijalankan saat aplikasi pertama dibuka.
- **Pemilihan K optimal** dari K = 2 sampai K = 10 berdasarkan Silhouette Score.
- **Ringkasan hasil**: jumlah pelanggan, rata-rata frekuensi, dan profil setiap klaster.
- **Visualisasi**: jumlah pelanggan per klaster, frekuensi perjalanan, heatmap tujuan perjalanan, komposisi klaster, dan sebaran frekuensi.
- **Evaluasi model**: grafik elbow (inertia) dan silhouette score, serta tabel perbandingan semua nilai K.
- **Data hasil**: tabel per pelanggan dengan filter klaster dan tujuan, pagination 20 baris per halaman, dan unduhan CSV.
- **Dataset kustom**: unggah file xlsx atau csv sendiri, dan opsional model PKL yang sudah dilatih.
- **Unduh dataset default** langsung dari sidebar.

## Struktur proyek

```
datmin final/
├── app.py                  # Titik masuk aplikasi dan navigasi bagian
├── clustering.py           # Alur clustering untuk dataset default dan kustom
├── data_loader.py          # Pemuatan dataset dan agregasi fitur per pelanggan
├── model.py                # Pra-proses, pencarian K, dan K-Means
├── config.py               # Konfigurasi, pemetaan tujuan, dan palet warna
├── sidebar.py              # Input pengguna di sidebar
├── styles.py               # CSS dan masthead
├── theme.py                # Gaya grafik, format angka, dan helper tampilan
├── tabs/
│   ├── ringkasan.py        # Bagian Ringkasan
│   ├── visualisasi.py      # Bagian Visualisasi
│   ├── evaluasi.py         # Bagian Evaluasi Model
│   └── data.py             # Bagian Data Hasil
├── .streamlit/
│   └── config.toml         # Tema dasar Streamlit
├── indore_ola_dataset_readable.xlsx
└── requirements.txt
```

## Dataset

Dataset bawaan adalah rekaman booking Indore OLA dengan sekitar 100.000 baris. Kolom yang dipakai antara lain `Customer Id`, `Booking Status`, dan `Drop Location`. Lokasi tujuan dipetakan ke empat kategori: Kerja / Meeting, Kuliah / Pendidikan, Perumahan / Residensial, dan Belanja / Hiburan.

Setiap pelanggan direpresentasikan oleh:

- **Frekuensi_Perjalanan**: jumlah perjalanan dengan status `Success`.
- **Tujuan**: kategori tujuan yang paling sering muncul.

Untuk dataset kustom, kolom yang diharapkan sama dengan dataset bawaan.

## Cara menjalankan

Persyaratan: Python 3.9 atau lebih baru, dan Streamlit 1.27 atau lebih baru.

```bash
# 1. Masuk ke folder proyek
cd "datmin final"

# 2. (Opsional) buat virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Pasang dependensi
pip install -r requirements.txt

# 4. Jalankan aplikasi
streamlit run app.py
```

Aplikasi akan terbuka di `http://localhost:8501`. Jalankan perintah dari dalam folder proyek agar file `.streamlit/config.toml` dan dataset terbaca.

## Catatan dan keterbatasan

- **Frekuensi per pelanggan hampir selalu 1.** Sebagian besar pelanggan hanya memiliki satu perjalanan sukses, sehingga fitur ini hampir konstan. Akibatnya, klaster yang terbentuk sebagian besar mengikuti kategori tujuan, dan Silhouette Score bisa mendekati 1,0. Nilai ini tidak menunjukkan pola perilaku yang kuat. Untuk penelitian lanjutan, disarankan menambah fitur lain, seperti jarak, nilai pemesanan, jenis kendaraan, atau tingkat pembatalan.
- **Sampling.** Clustering dijalankan pada sampel sekitar 1.000 pelanggan agar proses tetap cepat.
- **Pemuatan pertama lebih lama.** Membaca dataset xlsx hanya terjadi sekali, lalu disimpan dalam cache.

## Lisensi

Tambahkan lisensi sesuai kebutuhan, misalnya MIT.