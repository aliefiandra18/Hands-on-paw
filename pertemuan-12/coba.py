import os
os.environ["DISABLE_SQLALCHEMY_CEXT"] = "1"

from sqlalchemy.exc import IntegrityError
from database import SessionLocal
from models import Matkul

db = SessionLocal()

try:
    # POIN 2: Cetak mata kuliah ber-SKS 3 urut nama
    print("=== DAFTAR MATA KULIAH BER-SKS 3 (URUT NAMA) ===")
    daftar_matkul = (
        db.query(Matkul)
        .filter(Matkul.sks == 3)
        .order_by(Matkul.nama.asc())
        .all()
    )
    for m in daftar_matkul:
        print(f"{m.kode} | {m.nama} ({m.sks} SKS)")

    # POIN 3: Tambahkan satu mata kuliah & jalankan dua kali
    matkul_baru = Matkul(
        kode="IF25-22041",
        nama="Pemrograman Web Lanjut",
        sks=3
    )
    db.add(matkul_baru)
    db.commit()
    print("\nBerhasil menambahkan mata kuliah baru ke database!")

except IntegrityError as e:
    db.rollback()
    print("\n[ERROR DUPLIKAT] Data dengan kode IF25-22041 sudah tersimpan permanen di PostgreSQL!")
    print("Detail:", e.orig)
finally:
    db.close()