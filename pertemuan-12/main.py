import os
os.environ["DISABLE_SQLALCHEMY_CEXT"] = "1"

from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from database import get_db
from models import Matkul

app = FastAPI(
    title="API KRS Mata Kuliah (PostgreSQL + SQLAlchemy)",
    description="Praktikum Pertemuan 12 PAW"
)


# ==========================================
# Pydantic Schemas
# ==========================================
class MatkulCreate(BaseModel):
    kode: str = Field(..., min_length=3, max_length=15, example="IF25-22050")
    nama: str = Field(..., min_length=3, max_length=100, example="Pemrograman Mobile")
    sks: int = Field(..., ge=1, le=6, example=3)
    deskripsi: Optional[str] = Field(None, example="Mata kuliah pengembangan aplikasi Android & iOS")


class MatkulUpdate(BaseModel):
    nama: str = Field(..., min_length=3, max_length=100, example="Pemrograman Mobile Lanjut")
    sks: int = Field(..., ge=1, le=6, example=4)
    deskripsi: Optional[str] = Field(None, example="Materi lanjutan pengembangan mobile")


class MatkulResponse(BaseModel):
    kode: str
    nama: str
    sks: int
    deskripsi: Optional[str] = None

    class Config:
        from_attributes = True


# ==========================================
# Endpoints Utama (Poin 3: GET & POST)
# ==========================================
@app.get("/matkul", response_model=List[MatkulResponse], tags=["Mata Kuliah"])
def get_semua_matkul(db: Session = Depends(get_db)):
    return db.query(Matkul).order_by(Matkul.kode.asc()).all()


@app.post("/matkul", response_model=MatkulResponse, status_code=status.HTTP_201_CREATED, tags=["Mata Kuliah"])
def tambah_matkul(payload: MatkulCreate, db: Session = Depends(get_db)):
    existing = db.query(Matkul).filter(Matkul.kode == payload.kode).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Mata kuliah dengan kode '{payload.kode}' sudah terdaftar."
        )

    matkul_baru = Matkul(
        kode=payload.kode,
        nama=payload.nama,
        sks=payload.sks,
        deskripsi=payload.deskripsi
    )
    db.add(matkul_baru)
    db.commit()
    db.refresh(matkul_baru)
    return matkul_baru


# ==========================================
# Pengayaan: PUT & DELETE dengan 404
# ==========================================
@app.put("/matkul/{kode}", response_model=MatkulResponse, tags=["Mata Kuliah"])
def update_matkul(kode: str, payload: MatkulUpdate, db: Session = Depends(get_db)):
    matkul = db.query(Matkul).filter(Matkul.kode == kode).first()
    if not matkul:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan."
        )

    matkul.nama = payload.nama
    matkul.sks = payload.sks
    matkul.deskripsi = payload.deskripsi
    db.commit()
    db.refresh(matkul)
    return matkul


@app.delete("/matkul/{kode}", status_code=status.HTTP_200_OK, tags=["Mata Kuliah"])
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = db.query(Matkul).filter(Matkul.kode == kode).first()
    if not matkul:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Mata kuliah dengan kode '{kode}' tidak ditemukan."
        )

    db.delete(matkul)
    db.commit()
    return {"message": f"Mata kuliah '{kode}' berhasil dihapus."}