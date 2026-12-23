# TeknikKarya

Website edukasi teknik berbahasa Indonesia, dimulai dari CNC dan permesinan.

## Stack
Python 3.12, FastAPI, Jinja2, HTML/CSS/JavaScript, Pytest, GitHub Actions, Docker, Railway.

## Fitur
- Beranda responsif Android/desktop.
- Artikel dasar CNC turning dan rumus RPM mesin bubut.
- Kalkulator RPM: n = (1000 × Vc) / (π × D).
- Health check di `/health`.
- `robots.txt` dan `sitemap.xml`.
- Tes otomatis saat push atau pull request ke `main`.

## Pengujian lokal
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install pytest httpx
uvicorn app.main:app --reload
```
Buka `http://127.0.0.1:8000`. Jalankan tes: `pytest -q`.

## Deploy Railway
Hubungkan repository ini ke Railway pada branch `main`. Railway menggunakan Dockerfile. Tambahkan variabel `SITE_URL` berisi domain publik Railway dan gunakan health check path `/health`.

Catatan: artikel adalah materi awal untuk ditinjau. Halaman layanan masih placeholder; jangan dianggap sebagai penawaran jasa aktif sebelum detail dan kontak dikonfirmasi.
