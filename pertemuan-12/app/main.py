
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db
from app.model import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)


# Model untuk menerima data dari pengguna
class MatkulCreate(BaseModel):
    kode: str = Field(max_length=12)
    nama: str
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


# Model untuk menampilkan hasil
class MatkulResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


# GET /matkul
@app.get("/matkul", response_model=list[MatkulResponse])
def get_matkul(db: Session = Depends(get_db)):
    stmt = select(Matkul).order_by(Matkul.nama)
    return db.scalars(stmt).all()


# POST /matkul
@app.post(
    "/matkul",
    response_model=MatkulResponse,
    status_code=201
)
def create_matkul(
    data: MatkulCreate,
    db: Session = Depends(get_db)
):
    # Memeriksa apakah kode sudah ada
    existing = db.scalar(
        select(Matkul).where(Matkul.kode == data.kode)
    )

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Kode mata kuliah sudah terdaftar"
        )

    # Membuat objek mata kuliah
    matkul_baru = Matkul(
        kode=data.kode,
        nama=data.nama,
        sks=data.sks,
        deskripsi=data.deskripsi
    )

    db.add(matkul_baru)

    try:
        db.commit()
        db.refresh(matkul_baru)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Kode mata kuliah sudah terdaftar"
        )

    return matkul_baru
