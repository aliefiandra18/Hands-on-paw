INSERT INTO mahasiswa (nim, nama, prodi) VALUES
('124140001', 'Budi Santoso', 'Teknik Informatika'),
('124140002', 'Siti Aminah', 'Teknik Informatika'),
('124140003', 'Andi Wijaya', 'Teknik Informatika');

INSERT INTO matkul (kode, nama, sks) VALUES
('IF25-22036', 'Pengembangan Aplikasi Web', 3),
('IF25-22037', 'Basis Data Lanjut', 3),
('IF25-22038', 'Jaringan Komputer', 3),
('IF25-22039', 'Sistem Operasi', 3),
('IF25-22040', 'Rekayasa Perangkat Lunak', 3);

INSERT INTO krs (nim, kode_matkul, semester) VALUES
('124140001', 'IF25-22036', 3),
('124140001', 'IF25-22037', 3),
('124140001', 'IF25-22038', 3),
('124140002', 'IF25-22036', 3);