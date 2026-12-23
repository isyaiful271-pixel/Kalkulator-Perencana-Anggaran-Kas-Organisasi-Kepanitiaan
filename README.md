# Kalkulator & Perencana Anggaran Kas Organisasi/Kepanitiaan

Aplikasi web sederhana untuk membantu organisasi atau kepanitiaan menyusun Rencana Anggaran Biaya (RAB), mencatat buku kas, dan memantau realisasi anggaran tiap divisi. Dibuat dengan Python dan [Streamlit](https://streamlit.io/) sebagai Proyek Akhir Dasar-Dasar Pemrograman.

**Coba aplikasinya:** https://kalkulator-perencana-anggaran-kas-organisasi-kepanitiaan-fnbnr.streamlit.app/

## Fitur

| Fitur | Keterangan |
|---|---|
| **Kalkulator RAB** | Tambah item (nama barang, divisi, qty, harga satuan), lalu subtotal, PPN 11%, dana tak terduga 10%, total RAB, dan total per divisi dihitung otomatis. |
| **Buku Kas** | Catat kas masuk dan keluar, lengkap dengan sisa saldo dan riwayat transaksi. |
| **Anggaran per Divisi** | Atur pagu tiap divisi dengan status **Aman** atau **Melebihi anggaran**. |
| **Monitoring Realisasi** | Progress bar persentase realisasi terhadap RAB, disertai peringatan jika melebihi RAB. |

## Cara Perhitungan

```
Subtotal          = jumlah (qty × harga satuan)
PPN               = subtotal × 11%
Dana tak terduga  = (subtotal + PPN) × 10%
Total RAB         = subtotal + PPN + dana tak terduga
Realisasi (%)     = kas keluar divisi ÷ RAB divisi × 100%
```

PPN dan dana tak terduga bisa diaktifkan atau dinonaktifkan. Pilihan tersebut diterapkan saat tombol **Tambah item** ditekan dan berlaku untuk seluruh RAB.

Status anggaran membandingkan **pagu** dengan **RAB divisi** (sudah termasuk PPN dan dana tak terduga).

## Cara Menjalankan

Pastikan Python 3 sudah terpasang.

```bash
git clone https://github.com/isyaiful271-pixel/Kalkulator-Perencana-Anggaran-Kas-Organisasi-Kepanitiaan.git
cd Kalkulator-Perencana-Anggaran-Kas-Organisasi-Kepanitiaan
pip install -r requirements.txt
streamlit run app.py
```

Buka `http://localhost:8501` di browser.

Proyek ini juga menyediakan konfigurasi **Dev Container**, sehingga bisa langsung dijalankan di GitHub Codespaces.

## Struktur Proyek

```
.
├── .devcontainer/
│   └── devcontainer.json   # Konfigurasi Dev Container / Codespaces
├── app.py                  # Kode utama aplikasi
├── requirements.txt        # Daftar dependensi
└── README.md
```

## Catatan

- Data disimpan di `st.session_state`, jadi akan kembali ke data contoh jika halaman dimuat ulang.
- Aplikasi sudah berisi data contoh agar fitur bisa langsung dicoba.

## Tim Pengembang (Kelompok 14)

| Nama | Peran |
|---|---|
| Muhammad Syaiful Islam | Analis dan Perancang |
| Syakina Rahma Azalia | Pengembang Logika |
| Erina Melati Batubara | Pengembang Antarmuka dan Deploy |
| Raisa Aliyah | Penguji dan Dokumentasi |

Program Studi Teknik Informatika, Sekolah Tinggi Teknologi Terpadu Nurul Fikri (STT-NF)
