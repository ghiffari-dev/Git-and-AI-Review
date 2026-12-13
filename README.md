# Helpdesk Kampus ISTN

Proyek aplikasi Helpdesk berbasis Python dan FastAPI yang disusun dengan disiplin repositori Git, pengujian otomatis, serta dokumentasi tertulis agar dapat diaudit dan direproduksi secara konsisten.

## 1. Setup & Prasyarat

Pastikan Python telah terpasang, lalu buat *virtual environment* dan pasang seluruh dependensi proyek:

```bash
# Membuat virtual environment
python -m venv venv

# Mengaktifkan virtual environment
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows

# Memasang dependensi
pip install -r requirements.txt
```

## 2. Menjalankan Aplikasi (Run)

Jalankan server pengembangan lokal menggunakan `uvicorn`:

```bash
uvicorn app.main:app --reload
```

## 3. Pengujian Sistem (Test)

Jalankan seluruh *suite* pengujian otomatis menggunakan `pytest`:

```bash
pytest
```

Untuk melihat detail setiap skenario uji (*verbose*):

```bash
pytest -v
```

## 4. Struktur Repositori

```text
helpdesk-project/
├── app/               # Kode utama aplikasi (routing, model data, logika bisnis, koneksi database)
├── tests/             # Berkas pengujian otomatis (pytest)
├── docs/              # Dokumentasi proyek (gambaran sistem, kebutuhan, dokumentasi API, perancangan)
├── data/              # Data dummy untuk pengembangan dan pengujian awal
├── evidence/          # Bukti pengerjaan berupa log berbasis teks agar mudah diaudit
├── README.md          # Panduan reproduksi proyek
└── requirements.txt   # Daftar dependensi proyek
```

## 5. Batasan Sistem (Known Limitations)

- Menggunakan data JSON *dummy* (`data/mock_tickets.json`).
- Belum terintegrasi ke database produksi PostgreSQL.

---

## Tim Pengembang (Kelompok 4)

- **Dira Rassya Alfatih** — 251635006 (Sistem Informasi)
- **Muhammad Ghiffari Rinaldi** — 251636005 (Teknik Informatika)
- **Dimas Aryo Diro Wicaksono** — 251636007 (Teknik Informatika)