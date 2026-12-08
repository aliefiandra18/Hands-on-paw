from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="KRS API — Pertemuan 11")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# BAGIAN 3 - POIN 1: Model Request & Response
# ==========================================
class MatkulIn(BaseModel):
    kode: str = Field(..., min_length=3, max_length=15, pattern=r"^[A-Z0-9-]+$", examples=["IF25-22041"])
    nama: str = Field(..., min_length=3, max_length=100, examples=["Pemrograman Web Lanjut"])
    sks: int = Field(..., ge=1, le=6, examples=[3])

class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int

daftar_matkul = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-22019", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-22021", "nama": "Kecerdasan Buatan", "sks": 3},
    {"kode": "IF25-22023", "nama": "Jaringan Komputer", "sks": 3},
    {"kode": "IF25-22025", "nama": "Organisasi Arsitektur Komputer", "sks": 2},
    {"kode": "IF25-22027", "nama": "Sistem Operasi", "sks": 3},
    {"kode": "IF25-22029", "nama": "Dasar Rekayasa Perangkat Lunak", "sks": 3},
    {"kode": "IF25-22031", "nama": "Keamanan Siber", "sks": 3},
    {"kode": "IF25-22033", "nama": "Karier Etika Kewirausahaan", "sks": 2},
    {"kode": "IF25-22035", "nama": "Pembelajaran Mesin", "sks": 3},
    {"kode": "IF25-22037", "nama": "Komputasi Awan", "sks": 3},
    {"kode": "IF25-22039", "nama": "Sistem Informasi Kesehatan", "sks": 3},
]

# ==========================================
# BAGIAN 1 & 2: Beranda & GET Endpoints
# ==========================================
@app.get("/")
def root():
    return {"pesan": "Selamat datang di API KRS ITERA!"}

@app.get("/matkul", response_model=list[MatkulOut])
def ambil_semua_matkul(sks: int | None = None, batas: int = 11):
    hasil = daftar_matkul
    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]
    return hasil[:batas]

@app.get("/matkul/{kode}", response_model=MatkulOut)
def ambil_detail_matkul(kode: str):
    for m in daftar_matkul:
        if m["kode"].lower() == kode.lower():
            return m
    raise HTTPException(status_code=404, detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan")

@app.get("/halo/{nama}")
def sapa_pengguna(nama: str):
    return {"pesan": f"Halo, {nama}! Selamat datang di sistem KRS."}

# ==========================================
# BAGIAN 3 - POIN 2: POST /matkul (201 & 409)
# ==========================================
@app.post("/matkul", response_model=MatkulOut, status_code=status.HTTP_201_CREATED)
def tambah_matkul(data: MatkulIn):
    for m in daftar_matkul:
        if m["kode"].lower() == data.kode.lower():
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Mata kuliah dengan kode '{data.kode}' sudah terdaftar"
            )
    matkul_baru = data.model_dump()
    daftar_matkul.append(matkul_baru)
    return matkul_baru

# ==========================================
# BAGIAN 3 - POIN 4: PUT /matkul/{kode} (404)
# ==========================================
@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, data: MatkulIn):
    for i, m in enumerate(daftar_matkul):
        if m["kode"].lower() == kode.lower():
            matkul_update = data.model_dump()
            daftar_matkul[i] = matkul_update
            return matkul_update
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan"
    )

# ==========================================
# BAGIAN 4 - POIN 1: DELETE /matkul/{kode} (204 & 404)
# ==========================================
@app.delete("/matkul/{kode}", status_code=status.HTTP_204_NO_CONTENT)
def hapus_matkul(kode: str):
    for i, m in enumerate(daftar_matkul):
        if m["kode"].lower() == kode.lower():
            daftar_matkul.pop(i)
            return
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan"
    )