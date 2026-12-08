"use client";
import { useState, useEffect } from "react";

type Matkul = {
  kode: string;
  nama: string;
  sks: number;
};

const daftarMatkul: Matkul[] = [
  { kode: "IF25-22014", nama: "Pengembangan Aplikasi Web", sks: 3 },
  { kode: "IF25-22017", nama: "Pengembangan Aplikasi Mobile", sks: 3 },
  { kode: "IF25-22019", nama: "Basis Data", sks: 3 },
];

export default function Home() {
  const [diambil, setDiambil] = useState<Matkul[]>([]);
  const [pesanApi, setPesanApi] = useState<string>("Memuat dari API FastAPI...");
  const [galat, setGalat] = useState<string | null>(null);

  const totalSks = diambil.reduce((a, m) => a + m.sks, 0);

  const ambilMatkul = (m: Matkul) => {
    if (!diambil.some((item) => item.kode === m.kode)) {
      setDiambil([...diambil, m]);
    }
  };

  useEffect(() => {
    fetch("http://127.0.0.1:8000/")
      .then((res) => res.json())
      .then((data) => setPesanApi(data.pesan))
      .catch((err) => {
        console.error("Gagal menghubungi API:", err);
        setGalat("Gagal menghubungi API (cek Console untuk detail CORS).");
      });
  }, []);

  return (
    <main style={{ padding: "24px", fontFamily: "sans-serif" }}>
      <h1>Halaman KRS — Pertemuan 7</h1>

      <div style={{ padding: "12px", background: "#f0f0f0", color: "#000", marginBottom: "20px" }}>
        <strong>Status Backend FastAPI:</strong>{" "}
        {galat ? <span style={{ color: "red" }}>{galat}</span> : pesanApi}
      </div>

      <h2>Daftar Mata Kuliah</h2>
      <div style={{ display: "flex", gap: "10px", marginBottom: "16px" }}>
        {daftarMatkul.map((m) => (
          <button
            key={m.kode}
            onClick={() => ambilMatkul(m)}
            style={{ padding: "10px 16px", cursor: "pointer" }}
          >
            {m.nama} ({m.sks} SKS)
          </button>
        ))}
      </div>

      <p>
        <strong>Total SKS Diambil: {totalSks} SKS</strong>
      </p>
    </main>
  );
}