"use client";
import {useState} from "react";
export default function Jurnal(){
 const [judul,J]=useState("Lari Pagi"),[hasil,H]=useState(null),[aktif,A]=useState(null),[pesan,P]=useState(""),[pilih,K]=useState("");
 async function cari(){
  const c=new AbortController(); A(c); P(""); H(null); K("");
  const api="http://localhost:8000";
  try{
   const mode=await (await fetch(api+"/mode",{signal:c.signal})).json();
   const r=await fetch(api+"/kategori",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({judul}),signal:c.signal});
   if(!r.ok){P("Saran gagal. Periksa judul atau layanan AI.");return}
   const h=await r.json(); H({...h,...mode});if(h.keyakinan>=.7)K(h.kategori);
  }catch(e){P(c.signal.aborted?"Permintaan dibatalkan.":"Tidak bisa menghubungi server. Pastikan FastAPI menyala.")}
  finally{A(null)}
 }
 return <main><a href="/ringkas">Ringkas pengumuman</a><h1>Jurnal Latihan Olahraga</h1>
 <label>Nama latihan <input disabled={!!aktif} maxLength={120} value={judul} onChange={e=>{J(e.target.value);H(null);K("");P("")}}/></label>
 <p><button disabled={!!aktif||judul.trim().length<2} onClick={cari}>Sarankan kategori</button> {aktif&&<button onClick={()=>aktif.abort()}>Batal</button>}</p>
 <p role="status">{aktif?"Mencari kategori…":pesan}</p>
 {hasil&&<section><strong>Saran AI {hasil.tiruan&&"· simulasi"}</strong><p>Perkiraan keyakinan {Math.round(hasil.keyakinan*100)}%</p>{hasil.keyakinan<.7?"Kategori belum pasti. Pilih secara manual.":"Silakan koreksi jika perlu."}</section>}
 <p><label>Kategori latihan <select disabled={!!aktif} value={pilih} onChange={e=>K(e.target.value)}><option value="">Pilih kategori</option>{["Kardio","Kekuatan","Kelenturan","Permainan"].map(k=><option key={k}>{k}</option>)}</select></label></p></main>
}
