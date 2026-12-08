from sqlalchemy.orm import Session
from app.database import engine
from app.model import Matkul

with Session(engine) as db:
    matkul_baru = Matkul(
        kode="IF25-99999",
        nama="Tes Persistensi",
        sks=3
    )

    db.add(matkul_baru)
    db.commit()

    print("Mata kuliah berhasil ditambahkan.")