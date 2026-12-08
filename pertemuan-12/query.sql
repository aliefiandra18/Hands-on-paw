-- ============================================================
-- Tugas Praktikum Minggu 12, Bagian 1
-- Database: krs_124140076
-- Nama: Aliefiandra Akbar Syahputra (NIM 124140076)
-- ============================================================

-- ------------------------------------------------------------
-- Soal 1: Jalankan schema.sql lalu seed.sql
-- (Database dibuat lewat pgAdmin: Create -> Database -> krs_124140076)
-- ------------------------------------------------------------
-- Cek data awal
SELECT * FROM mahasiswa;
SELECT * FROM matkul;
SELECT * FROM krs;

-- ------------------------------------------------------------
-- Soal 2: Tambahkan diri sendiri ke mahasiswa dan isi KRS
-- Catatan: saat ini semester 5, jadi KRS diisi dengan semester 5.
-- Id matkul (dari seed): 1 = Pengembangan Aplikasi Web,
-- 3 = Basis Data, 4 = Jaringan Komputer
-- Sesuaikan id dengan hasil SELECT * FROM matkul; bila berbeda.
-- ------------------------------------------------------------
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140076', 'Aliefiandra Akbar Syahputra');

INSERT INTO krs (mahasiswa_id, matkul_id, semester) VALUES
  ((SELECT id FROM mahasiswa WHERE nim = '124140076'), 1, 5),
  ((SELECT id FROM mahasiswa WHERE nim = '124140076'), 3, 5),
  ((SELECT id FROM mahasiswa WHERE nim = '124140076'), 4, 5);

-- Cek KRS sendiri
SELECT * FROM krs
WHERE mahasiswa_id = (SELECT id FROM mahasiswa WHERE nim = '124140076');

-- ------------------------------------------------------------
-- Soal 3: Query KRS lengkap semester 3 dengan JOIN tiga tabel
-- Catatan: soal meminta semester 3, sehingga query ini memakai 3.
-- Ganti menjadi 5 untuk melihat KRS semester 5 (termasuk milik sendiri).
-- ------------------------------------------------------------
SELECT m.nim,
       m.nama,
       mk.kode,
       mk.nama AS mata_kuliah,
       mk.sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk   ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

-- ------------------------------------------------------------
-- Soal 4: Total SKS per mahasiswa yang lebih dari 6
-- (GROUP BY dan HAVING)
-- ------------------------------------------------------------
SELECT m.nim,
       m.nama,
       SUM(mk.sks) AS total_sks
FROM mahasiswa m
JOIN krs k     ON k.mahasiswa_id = m.id
JOIN matkul mk ON mk.id = k.matkul_id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;
