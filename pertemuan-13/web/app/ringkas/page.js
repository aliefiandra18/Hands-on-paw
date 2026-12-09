"use client";

import { useRef, useState } from "react";

const API_URL = "http://localhost:8000/ringkas";

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [hasil, setHasil] = useState(null);
  const [galat, setGalat] = useState("");
  const controllerRef = useRef(null);

  const teksCukup = teks.trim().length >= 50;

  async function kirim() {
    setGalat("");
    setHasil(null);
    setMemuat(true);

    const controller = new AbortController();
    controllerRef.current = controller;

    try {
      const res = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: controller.signal,
      });

      if (res.status === 502) {
        setGalat("Model AI gagal memberi ringkasan yang valid. Coba lagi.");
        return;
      }
      if (!res.ok) {
        setGalat("Teks ditolak server. Periksa panjang teks.");
        return;
      }

      setHasil(await res.json());
    } catch (e) {
      if (e.name === "AbortError") {
        setGalat("Permintaan dibatalkan.");
      } else {
        setGalat("Tidak bisa menghubungi server. Pastikan FastAPI menyala.");
      }
    } finally {
      setMemuat(false);
      controllerRef.current = null;
    }
  }

  function batalkan() {
    controllerRef.current?.abort();
  }

  function ubahPoin(indeks, nilaiBaru) {
    setHasil((h) => {
      const poin = [...h.poin];
      poin[indeks] = nilaiBaru;
      return { ...h, poin };
    });
  }

  return (
    <main style={{ maxWidth: 640, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>Ringkas pengumuman</h1>

      <a href="/">Jurnal latihan</a><p>50–4600 karakter</p><textarea disabled={memuat} maxLength={4600}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
        rows={8}
        style={{ width: "100%" }}
        placeholder="Tempel pengumuman di sini (minimal 50 karakter)"
      />

      <div style={{ marginTop: 8, display: "flex", gap: 8 }}>
        <button onClick={kirim} disabled={memuat || !teksCukup}>
          Ringkas
        </button>
        {memuat && <button onClick={batalkan}>Batal</button>}
      </div>

      {memuat && <p>Sedang meringkas…</p>}
      {galat && <p style={{ color: "crimson" }}>{galat}</p>}

      {hasil && (
        <section style={{ marginTop: 16 }}>
          <strong>Ringkasan AI · periksa sebelum digunakan (mode tiruan menghasilkan contoh)</strong>
          <ul>
            {hasil.poin.map((p, i) => (
              <li key={i}>
                <input
                  style={{ width: "100%" }}
                  value={p}
                  onChange={(e) => ubahPoin(i, e.target.value)}
                />
              </li>
            ))}
          </ul>
          <select value={hasil.kategori} onChange={e=>setHasil({...hasil,kategori:e.target.value})}>{["akademik","kemahasiswaan","fasilitas","lainnya"].map(k=><option key={k}>{k}</option>)}</select>
        </section>
      )}
    </main>
  );
}