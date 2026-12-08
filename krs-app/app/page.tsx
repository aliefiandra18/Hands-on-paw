"use client";

import { useEffect, useState } from "react";

interface Matkul {
  kode: string;
  nama: string;
  sks: number;
}

interface FieldErrors {
  kode?: string;
  nama?: string;
  sks?: string;
}

const API_URL = "http://127.0.0.1:8000";

export default function HalamanKRS() {
  const [daftarMatkul, setDaftarMatkul] = useState<Matkul[]>([]);
  const [kode, setKode] = useState("");
  const [nama, setNama] = useState("");
  const [sks, setSks] = useState("3");
  const [fieldErrors, setFieldErrors] = useState<FieldErrors>({});
  const [pesanUmum, setPesanUmum] = useState("");

  const muatMatkul = async () => {
    try {
      const res = await fetch(`${API_URL}/matkul?batas=50`);
      if (res.ok) {
        const data = await res.json();
        setDaftarMatkul(data);
      }
    } catch {
      setPesanUmum("Gagal terhubung ke backend FastAPI.");
    }
  };

  useEffect(() => {
    muatMatkul();
  }, []);

  const handleTambah = async (e: React.FormEvent) => {
    e.preventDefault();
    setFieldErrors({});
    setPesanUmum("");

    const res = await fetch(`${API_URL}/matkul`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        kode,
        nama,
        sks: sks === "" ? "" : Number.isNaN(Number(sks)) ? sks : Number(sks),
      }),
    });

    if (res.status === 201) {
      setKode("");
      setNama("");
      setSks("3");
      setPesanUmum("Mata kuliah berhasil ditambahkan!");
      muatMatkul();
      return;
    }

    const errData = await res.json();

    // Menangkap error validasi 422 dan menampilkannya di dekat masing-masing kolom
    if (res.status === 422 && Array.isArray(errData.detail)) {
      const errorsBaru: FieldErrors = {};
      for (const item of errData.detail) {
        const namaKolom = item.loc?.[item.loc.length - 1] as keyof FieldErrors;
        if (namaKolom) {
          errorsBaru[namaKolom] = item.msg;
        }
      }
      setFieldErrors(errorsBaru);
      return;
    }

    setPesanUmum(errData.detail || "Terjadi kesalahan saat menyimpan data.");
  };

  const handleHapus = async (kodeMatkul: string) => {
    const res = await fetch(`${API_URL}/matkul/${kodeMatkul}`, {
      method: "DELETE",
    });
    if (res.status === 204) {
      muatMatkul();
    }
  };

  return (
    <main className="max-w-3xl mx-auto p-6 space-y-6">
      <h1 className="text-2xl font-bold">Sistem KRS — Integrasi FastAPI & Next.js</h1>

      {/* Formulir Tambah Mata Kuliah */}
      <form onSubmit={handleTambah} className="p-4 border rounded-lg space-y-4 bg-white text-black">
        <h2 className="font-semibold text-lg">Tambah Mata Kuliah</h2>

        <div>
          <label className="block text-sm font-medium">Kode Mata Kuliah</label>
          <input
            type="text"
            value={kode}
            onChange={(e) => setKode(e.target.value)}
            placeholder="Contoh: IF25-22041"
            className="w-full border p-2 rounded mt-1"
          />
          {fieldErrors.kode && (
            <p className="text-red-600 text-sm mt-1">{fieldErrors.kode}</p>
          )}
        </div>

        <div>
          <label className="block text-sm font-medium">Nama Mata Kuliah</label>
          <input
            type="text"
            value={nama}
            onChange={(e) => setNama(e.target.value)}
            placeholder="Contoh: Pemrograman Web Lanjut"
            className="w-full border p-2 rounded mt-1"
          />
          {fieldErrors.nama && (
            <p className="text-red-600 text-sm mt-1">{fieldErrors.nama}</p>
          )}
        </div>

        <div>
          <label className="block text-sm font-medium">Jumlah SKS</label>
          <input
            type="text"
            value={sks}
            onChange={(e) => setSks(e.target.value)}
            placeholder="1 - 6"
            className="w-full border p-2 rounded mt-1"
          />
          {fieldErrors.sks && (
            <p className="text-red-600 text-sm mt-1">{fieldErrors.sks}</p>
          )}
        </div>

        <button
          type="submit"
          className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
        >
          Simpan Mata Kuliah
        </button>

        {pesanUmum && <p className="text-sm font-medium text-blue-700">{pesanUmum}</p>}
      </form>

      {/* Tabel Daftar Mata Kuliah */}
      <div className="border rounded-lg overflow-hidden bg-white text-black">
        <table className="w-full text-left border-collapse">
          <thead className="bg-gray-100 border-b">
            <tr>
              <th className="p-3">Kode</th>
              <th className="p-3">Nama Mata Kuliah</th>
              <th className="p-3">SKS</th>
              <th className="p-3">Aksi</th>
            </tr>
          </thead>
          <tbody>
            {daftarMatkul.map((m) => (
              <tr key={m.kode} className="border-b">
                <td className="p-3 font-mono">{m.kode}</td>
                <td className="p-3">{m.nama}</td>
                <td className="p-3">{m.sks}</td>
                <td className="p-3">
                  <button
                    onClick={() => handleHapus(m.kode)}
                    className="text-red-600 hover:underline text-sm"
                  >
                    Hapus
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </main>
  );
}