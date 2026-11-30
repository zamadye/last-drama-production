# Last Drama — Production System

Sistem produksi lengkap channel YouTube **Last Drama** (drama AI-video: serial anime "Ibu Pembantu" + eksperimen live-action realistis "Api & Es"), disusun agar bisa dijalankan **multi-agen**: setiap agen mengambil pekerjaan dari log produksi dan titik resume yang tersimpan di repo ini.

**Agen yang mengambil alih: baca [`AGENTS.md`](AGENTS.md) dulu.** Di sana ada urutan baca wajib, standar rantai klip (jangkar frame-awal + gerbang angle/set terukur piksel, agar potongan frame masuk/keluar mulus tanpa terlihat terpotong), protokol QC, ritme batch, dan batas keras.

## Isi repo

| Folder | Isi |
|---|---|
| `skills/` | Semua skill produksi: screenwriting (`sw-*`), `cinematic-director`, `cinematic-shot-direction` (angle & desain shot), `last-drama-director-post` (editing, musik, mixing), format `ai_anime_drama_*`, riset & pengelolaan YouTube (`yt-*`, TubeLab) |
| `pipeline/` | `PIPELINE.md` (standar produksi terkunci) + `CAPTION-THUMBNAIL.md` (gerbang kemasan: judul ≤60 karakter, thumbnail ≤3 kata, lint wajib) |
| `setup/` | Setup niche terkunci channel |
| `productions/api-es/` | Eksperimen live-action realistis "Api & Es": naskah V2, kunci master & desain shot Segmen 1–2, log produksi Segmen 1, kandidat kemasan ter-lint |
| `productions/ibu-pembantu/` | Naskah EP1–EP4 + naskah cadangan Panti (basis EP5), log produksi & desain EP5, paket rilis EP4 |
| `publishing/` | Uploader Zernio (`upload_zernio_muse.py`) + set dokumen setup/workflow/troubleshooting + template request |

## Status produksi saat repo dibuat (2026-11-30)

- **Ibu Pembantu EP1–EP4**: selesai & terbit di YouTube. EP5 berhenti di 24/72 klip (Segmen 1–4 selesai), DITUNDA user untuk memantau pertumbuhan channel; titik resume persis ada di log Segmen 5.
- **Api & Es** (short realistis 72 klip, uji audiens): naskah V2 disetujui formatnya, desain Segmen 1–2 siap, produksi Segmen 1 menunggu jendela kuota generator (log: `productions/api-es/PRODUKSI-SEG1.md`).

File state yang sengaja TIDAK disimpan di repo: kredensial & ID akun Zernio, ledger terbit, file media (klip/master video), dan venv peralatan lokal.
