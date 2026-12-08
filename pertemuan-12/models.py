from sqlalchemy import Column, String, Integer, CheckConstraint
from database import Base

class Matkul(Base):
    __tablename__ = "matkul"

    kode = Column(String(15), primary_key=True, index=True)
    nama = Column(String(100), nullable=False)
    sks = Column(Integer, nullable=False)

    __table_args__ = (
        CheckConstraint("sks BETWEEN 1 AND 6", name="matkul_sks_check"),
    )