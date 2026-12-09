# Jurnal Latihan Olahraga | Aliefiandra Akbar Syahputra 124140076

Pasang Python 3.10+ dan Node 22. Jalankan pip install -r requirements.txt, salin .env.example menjadi .env lalu jalankan uvicorn main:app. Di terminal kedua masuk web, jalankan npm install lalu npm run dev. Buka http://localhost:3000 untuk kategori, /ringkas untuk pengumuman dan http://localhost:8000/docs untuk API.

Mode tiruan menunggu dua detik dan memakai contoh tetap atau kata kunci. Untuk model asli ubah LLM_MODE=asli, isi URL dasar kompatibel Chat Completions, model dan kunci bila diperlukan, lalu mulai ulang API. Jangan unggah .env. Skor adalah perkiraan model. Di bawah 70% pengguna memilih sendiri. Batal menghentikan penantian browser. Koreksi hanya berlaku di halaman.

## Menerapkan manual di VS Code

Ekstrak paket di lokasi terpisah. Buka folder asli. Klik kanan file asli > Select for Compare, lalu klik kanan versi paket > Compare with Selected. Salin perubahan yang diperlukan. Pertahankan .env pribadi dan jangan ikutkan dalam commit.

1. main.py tetap memakai A=6. Tambahkan validasi poin, jeda tiruan, penanganan respons rusak, /mode dan /kategori.
2. web/app/ringkas/page.js menambah batas input, pilihan kategori yang bisa diedit dan status proses. Starter sudah memiliki AbortController.
3. Tambahkan web/app/page.js untuk jurnal. Jika sudah ada halaman utama, taruh di web/app/latihan/page.js dan sesuaikan tautan. Gabungkan layout dan dependensi jika sudah punya proyek Next.js.
4. Uji sebelum memilih file di Source Control. Setelah push manual, buka commit di GitHub dan salin URL lengkap untuk setiap jawaban kode. Periksa juga URL repo pada PDF.
