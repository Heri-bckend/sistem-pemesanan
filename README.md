# Sistem Pemesanan

API sederhana untuk menyimpan dan melihat pesanan.
Proyek latihan backend.

## Teknologi
Python, FastAPI, PostgreSQL, psycopg

## Fitur
- POST /orders : membuat pesanan
- GET /orders/{order_id} : melihat pesanan
- Validasi input dan penanganan error
- Harga diambil dari database

## Cara menjalankan
1. Siapkan database PostgreSQL bernama highbury beserta tabelnya
2. Buat file .env berisi DB_PASSWORD
# Sistem Pemesanan

API sederhana untuk menyimpan dan melihat pesanan.
Proyek latihan backend.

## Teknologi
Python, FastAPI, PostgreSQL, psycopg

## Fitur
- POST /orders : membuat pesanan
- GET /orders/{order_id} : melihat pesanan
- Validasi input dan penanganan error
- Harga diambil dari database

## Cara menjalankan
1. Buat database PostgreSQL bernama highbury, lalu jalankan: psql -U postgres -d highbury -f schema.sql
2. Buat file .env berisi DB_PASSWORD
3. python -m venv .venv
4. .\.venv\Scripts\python -m pip install -r requirements.txt
5. .\.venv\Scripts\python -m uvicorn api:app --reload