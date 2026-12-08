from sqlalchemy.orm import Session
from app.database import engine
from app.model import Matkul

with Session(engine) as db:
    matkul_baru = Matkul(
        kode="IF25-88888",
        nama="Tes Tanpa Commit",
        sks=3
    )

    db.add(matkul_baru)

    print("Objek berhasil ditambahkan ke session.")