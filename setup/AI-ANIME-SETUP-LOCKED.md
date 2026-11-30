# SETUP TERKUNCI — Drama Anime AI-Video (Last Drama)

Dikunci oleh user 2026-11-25 10:48 setelah uji 60 detik "Bekal Jam Empat Pagi" dinilai "sangat bagus".
Berlaku untuk semua produksi drama anime berikutnya. Mengubah setup ini hanya atas keputusan user.
Bukti uji: ~/workspace/oddchapter/bekal60/BEKAL-60S-TEST.mp4 (60,04 dtk) + dokumen cerita ~/workspace/oddchapter/ANIME-60S-TEST-STORY.md.

## 1. Gaya visual (TERKUNCI)

- "Japanese anime style, vertical video" — gaya wibu sinematik seperti hasil uji: wajah & struktur hidup khas video AI (arah yang dipilih user 2026-11-24 malam, menggantikan mesin SVG/kode).
- Format: vertikal 720×1280 per klip, ±10 detik per klip.
- Visual dibuat dengan media.generate_video. BUKAN Remotion/SVG untuk adegan (Remotion hanya boleh untuk overlay/editing bila perlu).
- Teks penting (judul, caption, angka) TIDAK dihasilkan di dalam klip — ditambah saat editing (teks AI rawan salah eja/duplikasi).

## 2. Narator (TERKUNCI)

- Narator adalah suara bawaan klip video AI — diminta lewat frasa prompt yang PERSIS ini:
  "A calm deep Indonesian male narrator voice-over speaks in Indonesian, saying exactly: \"<kalimat>\""
- Satu tipe suara narator untuk seluruh seri: laki-laki, tenang, dalam. Tidak dicampur tipe narator lain.
- Adegan narasi selalu ditandai di prompt: "No character speaks on screen." sebelum kalimat narator.
- Kalimat narasi ditulis pendek per klip (maks ±28 kata per 10 detik) dan diverifikasi dengan transkrip whisper lokal setelah generate.

## 3. Musik (TERKUNCI)

- Frasa prompt PERSIS di setiap klip: "Soft emotional piano background music at low volume under the narration." / "...under the dialogue."
- Musik menyatu di dalam klip (bukan tempelan luar), selalu di bawah suara, mood piano lembut emosional untuk drama; untuk genre lain mood menyesuaikan tema TAPI pola "satu jenis musik latar konsisten + di bawah suara" tidak berubah tanpa keputusan user.

## 4. Dialog (TERKUNCI)

- Dialog diucapkan karakter di dalam klip, diminta dengan format:
  "<Nama> says ...: \"<kalimat>\"" dan penutur kedua "replies: \"<kalimat>\"".
- Bahasa Indonesia. Satu klip maksimal 2 penutur dan ±2 kalimat pendek.
- Verifikasi wajib: transkrip audio klip (faster-whisper small, venv ~/workspace/oddchapter/.venv-tts/) harus cocok dengan naskah sebelum rakit.

## 5. Konsistensi adegan (TERKUNCI — resep yang terbukti)

- Klip dibuat BERURUTAN dan dirangkai: klip berikutnya memakai resume_from_snapshot_id dari klip sebelumnya.
- Blok deskripsi tokoh diulang PERSIS di setiap prompt. Contoh terkunci untuk seri Bekal:
  - Raka: "Raka, a 16-year-old Indonesian boy with neat short black hair wearing a navy blue school uniform"
  - Ibu: "his mother, an Indonesian woman in her early 40s with her hair in a low bun, wearing a simple floral house dress, a gentle tired face"
- Tokoh baru: tulis blok deskripsinya sekali, kunci di dokumen cerita episode itu, ulangi persis di semua prompt episode tersebut.

## 6. Struktur cerita 60 detik (TERKUNCI)

- Beat sheet: hook 0–10 (narator, kalimat pembuka kuat), setup 10–20 (dialog), eskalasi 20–30, turn/reframe 30–40, payoff 40–50 (dialog emosional), button 50–60 (narator, kalimat pelajaran).
- Total naskah ±150 kata. Struktur utama: Reversal (satu informasi membalik makna) + penutup Loop (adegan terakhir mencerminkan adegan pertama).
- Tepat 6 klip per cerita 60 detik — hemat kuota, tanpa generate ulang kecuali klip rusak/terverifikasi gagal.
- Setiap cerita memuat psikologi emosional + pelajaran hidup yang jelas di kalimat penutup narator.

## 7. Perakitan & QA (TERKUNCI)

- Rakit: ffmpeg concat (semua klip 10,0 dtk → total 60 dtk), caption Bahasa Indonesia dibakar dari file ASS (teks = kalimat naskah persis), kartu judul di 0,3–2,8 dtk.
- QA sebelum kirim ke user: (1) transkrip semua klip cocok naskah, (2) frame tiap adegan diperiksa (konsistensi wajah/pakaian/latar, tidak ada teks rusak yang mengganggu), (3) durasi master terverifikasi ffprobe.
- Master diberi nama jelas per cerita, disimpan di folder cerita masing-masing di ~/workspace/oddchapter/.
- Publikasi: labeli konten AI (visual + suara sintetis) dan containsSyntheticMedia=true saat upload; tidak ada publikasi tanpa kata user.

## Yang TIDAK berlaku lagi untuk drama anime

- Set VO luar (preset TTS "Majestic Throne" di HOROR-VOICE-PRESET.md) DIBATALKAN untuk drama anime per keputusan user 2026-11-25 — preset itu hanya tersimpan sebagai arsip untuk seri horor Cerita Tengah Malam bila seri itu dilanjutkan.
- Mesin SVG/Remotion Anime Drama V3 tidak lagi menjadi jalur visual drama (status proyeknya menunggu keputusan user terpisah).
