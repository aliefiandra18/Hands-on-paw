from sqlalchemy import String, Text, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Matkul(Base):
    __tablename__ = "matkul"

    __table_args__ = (
        CheckConstraint(
            "sks BETWEEN 1 AND 6",
            name="matkul_sks_check"
        ),
        UniqueConstraint(
            "kode",
            name="matkul_kode_key"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), nullable=False)
    nama: Mapped[str] = mapped_column(Text, nullable=False)
    sks: Mapped[int] = mapped_column(nullable=False)

    deskripsi: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )