-- POIN 2: Tambahkan diri sendiri ke mahasiswa & ambil 3 matkul ke krs
INSERT INTO mahasiswa (nim, nama, prodi)
VALUES ('124140076', 'Aliefiandra Akbar Syahputra', 'Teknik Informatika');

INSERT INTO krs (nim, kode_matkul, semester) VALUES
('124140076', 'IF25-22036', 3),
('124140076', 'IF25-22037', 3),
('124140076', 'IF25-22039', 3);

-- POIN 3: Query KRS lengkap semester 3 dengan JOIN tiga tabel
SELECT
    m.nim,
    m.nama AS nama_mahasiswa,
    mk.kode AS kode_matkul,
    mk.nama AS nama_matkul,
    mk.sks,
    k.semester
FROM krs k
JOIN mahasiswa m ON k.nim = m.nim
JOIN matkul mk ON k.kode_matkul = mk.kode
WHERE k.semester = 3
ORDER BY m.nim, mk.kode;

-- POIN 4: Query total SKS per mahasiswa di atas 6 (GROUP BY & HAVING)
SELECT
    m.nim,
    m.nama AS nama_mahasiswa,
    SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON k.nim = m.nim
JOIN matkul mk ON k.kode_matkul = mk.kode
GROUP BY m.nim, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC;