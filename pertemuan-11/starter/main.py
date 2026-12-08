from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="KRS API — Pertemuan 11")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data contoh mata kuliah (13 data agar terlihat batas bawaan 11)
daftar_matkul = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-22019", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-22021", "nama": "Kecerdasan Buatan", "sks": 3},
    {"kode": "IF25-22023", "nama": "Jaringan Komputer", "sks": 3},
    {"kode": "IF25-22025", "nama": "Interaksi Manusia dan Komputer", "sks": 2},
    {"kode": "IF25-22027", "nama": "Sistem Operasi", "sks": 3},
    {"kode": "IF25-22029", "nama": "Rekayasa Perangkat Lunak", "sks": 3},
    {"kode": "IF25-22031", "nama": "Keamanan Informasi", "sks": 2},
    {"kode": "IF25-22033", "nama": "Kewirausahaan Teknologi", "sks": 2},
    {"kode": "IF25-22035", "nama": "Pembelajaran Mesin", "sks": 3},
    {"kode": "IF25-22037", "nama": "Komputasi Awan", "sks": 3},
    {"kode": "IF25-22039", "nama": "Sistem Terdistribusi", "sks": 3},
]

@app.get("/")
def root():
    return {"pesan": "Selamat datang di API KRS ITERA!"}

# TODO 1: GET /matkul dengan query sks opsional dan batas bawaan 5 + A (5 + 6 = 11)
@app.get("/matkul")
def ambil_semua_matkul(sks: int | None = None, batas: int = 11):
    hasil = daftar_matkul
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:batas]

# TODO 2: GET /matkul/{kode} yang membalas 404 bila tidak ada
@app.get("/matkul/{kode}")
def ambil_detail_matkul(kode: str):
    for m in daftar_matkul:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan")

# Poin 4: Tambahkan GET /halo/{nama} yang membalas pesan sapaan
@app.get("/halo/{nama}")
def sapa_pengguna(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di sistem KRS."}