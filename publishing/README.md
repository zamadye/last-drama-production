# Doc Set — Workflow Upload YouTube via Zernio (Versi Muse)

Disusun 2026-11-30 dari kode dan data yang benar-benar berjalan di mesin ini. Ini adalah satu-satunya jalur upload resmi Muse untuk channel **Last Drama**. Bukan jalur GitHub Actions (itu solusi agent lain — lihat `~/workspace/oddchapter/ZERNIO-SERVER-DOC.md` bagian "Yang BUKAN jalur ini").

## Isi doc set

| File | Isi |
|---|---|
| `01-SETUP.md` | Koneksi, kredensial, akun-akun yang terhubung, cara verifikasi & reconnect |
| `02-WORKFLOW-UPLOAD.md` | Format request, gerbang validasi, alur kirim langkah demi langkah, varian payload per platform |
| `03-OPERASI-TROUBLESHOOTING.md` | Verifikasi pasca-terbit, insiden yang pernah terjadi & pelajarannya, batas-batas, keamanan |

## Arsitektur dalam satu gambar

```
Master MP4 + thumbnail JPG (lokal, ~/workspace/oddchapter/...)
  → request JSON di ~/workspace/oddchapter/queue/<EPISODE>.json
  → upload_zernio_muse.py  (Python stdlib murni, TANPA GitHub Actions)
      1. GERBANG lokal: ukuran + SHA-256 + thumbnail ≤2MB + belum pernah terbit + provenance
      2. GET  /accounts            verifikasi akun tersambung
      3. POST /media/presign       → uploadUrl + publicUrl
      4. PUT  <uploadUrl>          file mentah via curl --http1.1, TANPA Authorization (presigned)
      5. HEAD <publicUrl>          verifikasi upload tidak gagal diam-diam
      6. POST /posts               Idempotency-Key = sha256(sha_master + "|" + judul)
  → Zernio meneruskan ke akun yang terhubung di dashboard Zernio
  → hasil dicatat di ~/workspace/oddchapter/published.json
```

## File-file kunci

| File | Fungsi |
|---|---|
| `~/workspace/oddchapter/tools/upload_zernio_muse.py` | Uploader utama (380 baris, stdlib saja) |
| `~/workspace/custom-connectors/custom.zernio/bin/zernio_api.py` | Helper READ-ONLY: `accounts`, `profiles`, `posts` |
| `~/workspace/custom-connectors/custom.zernio/CONNECTOR.md` | Dokumen konektor (sebagian catatan di dalamnya sudah basi — lihat 03) |
| `~/workspace/oddchapter/zernio-account.json` | ID akun non-rahasia — SUMBER KEBENARAN akun saat ini |
| `~/workspace/oddchapter/queue/` | Request JSON per episode + `example.request.json` |
| `~/workspace/oddchapter/published.json` | Buku besar lokal semua post yang pernah dikirim |
| `~/workspace/oddchapter/ZERNIO-403-DIAGNOSIS.md` | Diagnosis insiden key salah (2026-11-25) |

## Aturan emas

1. **Default = DRY-RUN.** Tidak ada satu byte pun terkirim tanpa flag `--send`.
2. **Video penuh hanya ke YouTube;** Facebook & TikTok hanya potongan pendek vertikal (keputusan user 2026-11-29).
3. **Tidak menerbitkan apa pun yang belum dilihat user.**
4. **Muse tidak pernah membayar Zernio** dan tidak pernah memegang/mencetak API key.
5. Sebelum `--send`, SHA-256 di request HARUS cocok dengan master final (pelajaran insiden EP02 — lihat 03).
