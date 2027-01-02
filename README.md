# Sistem Pemesanan

API sederhana untuk menyimpan dan melihat pesanan.
Proyek latihan backend.

## Teknologi
Python, FastAPI, PostgreSQL, psycopg

## Fitur
- GET /products : daftar produk aktif
- POST /orders : membuat pesanan
- GET /orders/{order_id} : rincian pesanan beserta barangnya
- PATCH /orders/{order_id}/status : mengubah status pesanan
- Validasi input dan penanganan error
- Harga diambil dari database
- GET /orders : melihat daftar pesanan

## Cara menjalankan
1. Buat database PostgreSQL bernama highbury, lalu jalankan: psql -U postgres -d highbury -f schema.sql
2. Buat file .env berisi DB_PASSWORD
3. python -m venv .venv
4. .\.venv\Scripts\python -m pip install -r requirements.txt
5. .\.venv\Scripts\python -m uvicorn api:app --reload