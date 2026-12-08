from sqlalchemy import select
from sqlalchemy.orm import Session
from app.database import engine
from app.model import Matkul

with Session(engine) as db:
    stmt = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)
    for m in db.scalars(stmt):
        print(m.kode, m.nama, m.sks)