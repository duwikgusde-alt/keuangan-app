# Sistem Manajemen Keuangan
## Deskripsi Proyek

Sistem Manajemen Keuangan adalah aplikasi web berbasis backend API yang digunakan untuk mengelola keuangan pribadi pengguna. Aplikasi ini memungkinkan pengguna untuk mencatat pengeluaran, mengelola kategori, serta membuat laporan keuangan berdasarkan periode tertentu. Backend dibangun menggunakan **FastAPI** dengan konsep RESTful API, sedangkan frontend menggunakan **HTML, CSS, dan JavaScript** untuk menampilkan antarmuka pengguna.

Aplikasi ini dirancang dengan arsitektur terpisah antara frontend dan backend sehingga mudah dikembangkan, diuji, dan dipelihara. Seluruh proses pengolahan data dilakukan di sisi backend dan diakses melalui API.

## Tujuan Pengembangan

Tujuan dari pengembangan sistem ini adalah:

* Membantu pengguna mengelola dan memantau keuangan pribadi secara terstruktur.
* Menerapkan konsep backend development menggunakan FastAPI.
* Mengimplementasikan autentikasi pengguna dan manajemen data berbasis database.
* Menyediakan API yang aman dan tervalidasi untuk diakses oleh frontend.

## Fitur

* Autentikasi Pengguna (Register & Login)
* Dashboard Statistik Keuangan
* Manajemen Kategori Pengeluaran
* Manajemen Laporan Keuangan per Periode
* Manajemen Pengeluaran berdasarkan Kategori

## Teknologi yang Digunakan

### Backend

* FastAPI (Python)
* SQLAlchemy (ORM)
* SQLite (Database)
* Pydantic (Validasi Data)
* Uvicorn (ASGI Server)

### Frontend

* HTML5
* CSS3
* Vanilla JavaScript

## Arsitektur Sistem

Aplikasi ini menggunakan arsitektur **client-server** dengan konsep REST API:

1. Frontend mengirim request HTTP (GET, POST, PUT, DELETE) ke backend.
2. Backend memproses request menggunakan FastAPI.
3. Data divalidasi menggunakan Pydantic.
4. Operasi database dilakukan menggunakan SQLAlchemy.
5. Backend mengembalikan response dalam format JSON.

## Struktur Folder (Laravel Style)
keuangan-app/

── app/
── models/          # Definisi tabel database (SQLAlchemy Models)
-─ schemas/         # Skema request & response (Pydantic)
── routes/          # Endpoint API / Controller
── database/        # Konfigurasi database & session
── utils/           # Utility (hash password, security, dll)
── public/              # File frontend statis
── css/
── js/
── index.html
── config/              # File konfigurasi aplikasi
── storage/             # Database & log
── requirements.txt     # Dependency Python

## Alur Kerja Backend

1. Pengguna melakukan registrasi atau login.
2. Backend memvalidasi data dan menyimpan password dalam bentuk hash.
3. Pengguna membuat kategori pengeluaran.
4. Pengguna membuat laporan keuangan berdasarkan periode.
5. Pengguna mencatat pengeluaran yang terhubung dengan laporan dan kategori.
6. Sistem menghitung total pengeluaran dan menampilkannya di dashboard.

# Instalasi dan Menjalankan Aplikasi

 1. Clone Repository

git clone <repository-url>
cd keuangan-app

 2. Buat Virtual Environment

python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

 3. Install Dependencies

pip install -r requirements.txt

 4. Buat Folder Storage

mkdir -p storage/database

5. Konfigurasi Environment

cp .env.example .env

Sesuaikan konfigurasi jika diperlukan:

6. Jalankan Aplikasi

python app/main.py atau uvicorn app.main:app --reload

Aplikasi berjalan di: `http://localhost:8000`

# Dokumentasi API

FastAPI menyediakan dokumentasi otomatis:

Swagger UI: `http://localhost:8000/docs`
ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Authentication

* POST `/api/auth/register` – Registrasi pengguna
* POST `/api/auth/login` – Login pengguna
* GET `/api/auth/users/{user_id}` – Ambil data pengguna

### Kategori

* POST `/api/kategori/{id_pengguna}` – Tambah kategori
* GET `/api/kategori/{id_pengguna}` – List kategori
* GET `/api/kategori/detail/{id_kategori}` – Detail kategori
* PUT `/api/kategori/{id_kategori}` – Update kategori
* DELETE `/api/kategori/{id_kategori}` – Hapus kategori

### Laporan

* POST `/api/laporan/{id_pengguna}` – Buat laporan
* GET `/api/laporan/{id_pengguna}` – List laporan
* GET `/api/laporan/detail/{id_laporan}` – Detail laporan
* PUT `/api/laporan/{id_laporan}` – Update laporan
* DELETE `/api/laporan/{id_laporan}` – Hapus laporan

### Pengeluaran

* POST `/api/pengeluaran/{id_laporan}` – Tambah pengeluaran
* GET `/api/pengeluaran/{id_laporan}` – List pengeluaran
* GET `/api/pengeluaran/detail/{id_pengeluaran}` – Detail pengeluaran
* PUT `/api/pengeluaran/{id_pengeluaran}` – Update pengeluaran
* DELETE `/api/pengeluaran/{id_pengeluaran}` – Hapus pengeluaran

## Database Schema

### Tabel Pengguna

* id (Primary Key)
* nama
* email (Unique)
* password (Hashed)

### Tabel Kategori

* id (Primary Key)
* id_pengguna (Foreign Key)
* kategori
* deskripsi

### Tabel Laporan

* id (Primary Key)
* id_pengguna (Foreign Key)
* periode_awal
* periode_akhir
* total_pengeluaran

### Tabel Pengeluaran

* id (Primary Key)
* id_laporan (Foreign Key)
* id_kategori (Foreign Key)
* jumlah
* keterangan
* tanggal

## Keamanan Sistem

* Password di-hash menggunakan algoritma hashing
* Validasi input menggunakan Pydantic
* ORM SQLAlchemy mencegah SQL Injection
* CORS diaktifkan untuk kebutuhan development

Cara Penggunaan:

1. Pengguna melakukan registrasi akun
2. Login ke sistem
3. Menambahkan kategori pengeluaran
4. Membuat laporan keuangan
5. Mencatat pengeluaran
6. Melihat statistik pada dashboard

## Lisensi

MIT License
## Developer

Aplikasi ini dikembangkan sebagai project backend menggunakan FastAPI dan JavaScript.