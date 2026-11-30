#!/usr/bin/env python3
"""
Uploader Zernio -> YouTube, versi Muse (TANPA GitHub Actions).

Berjalan langsung dari mesin Muse memakai Python stdlib saja (tanpa pip install).
Alur (sesuai docs.zernio.com/guides/media-uploads + doc server ODDCHAPTER):
  1. Validasi lokal (gate): file ada, ukuran + SHA-256 cocok metadata,
     thumbnail ada & <= 2 MB (aturan repo ODDCHAPTER; Zernio sendiri <= 10 MB),
     belum pernah terbit (published.json), provenance Remotion untuk master baru.
  2. GET  /accounts                -- verifikasi akun YouTube tersambung
  3. POST /media/presign           -- {filename, contentType, size} -> {uploadUrl, publicUrl}
  4. PUT  <uploadUrl>              -- file mentah, Content-Type sama, TANPA Authorization
  5. HEAD <publicUrl>              -- verifikasi upload tidak gagal diam-diam
  6. POST /posts                   -- Idempotency-Key = sha256(master_sha + "|" + title)
                                      mediaItems=[{url: publicUrl, type: video, thumbnail: thumbPublicUrl}]
                                      platforms=[{platform: youtube, accountId,
                                                  platformSpecificData:{title, visibility, categoryId,
                                                                        playlistId, madeForKids,
                                                                        containsSyntheticMedia, firstComment}}]
                                      tags di top-level, publishNow / scheduledFor

Mode Drive langsung (khas Muse, bukan GitHub Actions):
  Jika request hanya punya drive_file_id / drive_url tanpa file lokal, file TIDAK diunduh.
  Link share Drive diteruskan langsung sebagai mediaItems[].url -- Zernio menyalinnya
  ke storage-nya sendiri saat post dibuat. Validasi SHA/ukuran dilewati dengan peringatan.

Keamanan:
  - Default = DRY-RUN. Tidak ada satu byte pun dikirim tanpa --send.
  - Kredensial HANYA dari environment: ZERNIO_API_KEY (fallback ZERNIO_KEY),
    ZERNIO_YOUTUBE_ACCOUNT_ID, opsional ZERNIO_PLAYLIST_ID, ZERNIO_API_BASE.
  - Nilai kredensial tidak pernah dicetak.

Contoh:
  python3 upload_zernio_muse.py --request queue/EP01.json                 # dry-run
  python3 upload_zernio_muse.py --request queue/EP01.json --send          # kirim beneran
  python3 upload_zernio_muse.py --check-accounts                          # cek akun saja
  python3 upload_zernio_muse.py --request queue/EP01.json --send --force  # abaikan cek duplikat
"""
import argparse, hashlib, json, mimetypes, os, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API_DEFAULT = "https://zernio.com/api/v1"
THUMB_MAX_REPO = 2 * 1024 * 1024  # aturan repo ODDCHAPTER

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def api_key() -> str:
    return os.environ.get("ZERNIO_API_KEY") or os.environ.get("ZERNIO_KEY") or ""

def api_base() -> str:
    return (os.environ.get("ZERNIO_API_BASE") or API_DEFAULT).rstrip("/")

def has_credential() -> bool:
    """True bila env key ada ATAU koneksi custom.zernio terdaftar (surrogate)."""
    if api_key(): return True
    try:
        sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
        import dynamic_credentials  # noqa
        return True
    except Exception:
        return False

def http_json(method, url, payload=None, extra_headers=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    if api_key():
        req.add_header("Authorization", f"Bearer {api_key()}")
    else:
        # Jalur koneksi real Muse: kredensial terdaftar custom.zernio via surrogate.
        sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
        from dynamic_credentials import add_surrogate_to_request
        add_surrogate_to_request(req, "custom.zernio", allowed_hosts=["zernio.com", "media.zernio.com"])
    if data: req.add_header("Content-Type", "application/json")
    for k, v in (extra_headers or {}).items(): req.add_header(k, v)
    try:
        with urllib.request.urlopen(req) as r:
            body = r.read().decode("utf-8", "replace")
            return r.status, json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        raise SystemExit(f"[gagal] {method} {url} -> HTTP {e.code}: {body[:800]}")

def put_file(upload_url: str, path: Path, content_type: str):
    """PUT streaming via curl --http1.1 (diperbaiki 2026-11-24 malam).
    PUT satu-kali-tulis urllib sebelumnya gagal di storage presigned R2 dengan
    ssl.SSLEOFError setelah ~10 menit. curl --data-binary @file melakukan streaming
    dari disk (tidak memuat file ke RAM) dan --retry menangani putus sesaat.
    URL presigned TIDAK dicetak (mengandung signature).
    Perbaikan 2026-11-25 (setelah PUT master BEKAL-01 ditolak 403 saat key masih
    menunjuk akun RameFrame): (1) header 'Expect:' dimatikan -- curl mengirim
    'Expect: 100-continue' untuk body besar dan itu header yang tidak ikut
    ditandatangani di presigned URL; (2) body respons disimpan, bukan dibuang ke
    /dev/null -- isi XML error (mis. SignatureDoesNotMatch vs AccessDenied) adalah
    satu-satunya cara membedakan penyebab 403, jadi kegagalan berikutnya harus
    mencetaknya."""
    import subprocess, shutil, tempfile
    if shutil.which("curl"):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as tf:
            body_file = tf.name
        cmd = ["curl", "-sS", "--http1.1", "-X", "PUT", "--data-binary", f"@{path}",
               "-H", f"Content-Type: {content_type}",
               "-H", "Expect:",
               "--retry", "3", "--retry-all-errors", "--retry-delay", "5",
               "--connect-timeout", "30", "--max-time", "1800",
               "-o", body_file, "-w", "%{http_code}", upload_url]
        r = subprocess.run(cmd, capture_output=True, text=True)
        code = (r.stdout or "").strip()
        try:
            body = Path(body_file).read_text(errors="replace")[:600]
        except Exception:
            body = ""
        if r.returncode != 0 or code not in ("200", "201", "204"):
            raise SystemExit(f"[gagal] PUT {path.name} via curl -> rc={r.returncode} http={code or '?'}: {(r.stderr or '')[:200]} body={body!r}")
        return
    # Fallback bila curl tidak ada: urllib streaming per chunk
    req = urllib.request.Request(upload_url, method="PUT")
    req.add_header("Content-Type", content_type)
    req.add_header("Content-Length", str(path.stat().st_size))
    with path.open("rb") as f:
        req.data = f.read()
    try:
        with urllib.request.urlopen(req, timeout=1800) as r:
            if r.status not in (200, 201, 204):
                raise SystemExit(f"[gagal] PUT {path.name} -> HTTP {r.status}")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"[gagal] PUT {path.name} -> HTTP {e.code}: {e.read()[:400]!r}")

def head_ok(url: str) -> bool:
    req = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(req) as r: return r.status == 200
    except Exception: return False

def upload_media(path: Path) -> str:
    """presign -> PUT -> HEAD verify. Mengembalikan publicUrl."""
    ctype = mimetypes.guess_type(path.name)[0]
    if not ctype: raise SystemExit(f"[gagal] contentType tidak dikenal untuk {path.name} (jangan pakai application/octet-stream)")
    _, resp = http_json("POST", f"{api_base()}/media/presign",
                        {"filename": path.name, "contentType": ctype, "size": path.stat().st_size})
    if not resp.get("uploadUrl") or not resp.get("publicUrl"):
        raise SystemExit(f"[gagal] respons presign tidak lengkap: {json.dumps(resp)[:400]}")
    put_file(resp["uploadUrl"], path, ctype)
    if not head_ok(resp["publicUrl"]):
        raise SystemExit(f"[gagal] verifikasi HEAD gagal untuk {resp['publicUrl']} -- upload dianggap gagal, ulangi presign")
    return resp["publicUrl"]

# ---------- Gate / validasi ----------
def validate(req: dict, media_dir: Path, force: bool, allow_legacy: bool):
    errors, warnings = [], []
    yt = req.get("youtube") or req
    title = yt.get("title") or req.get("title")
    if not title: errors.append("judul (title) kosong")
    if title and len(title) > 100: errors.append(f"judul {len(title)} char > batas YouTube 100")
    desc = yt.get("description") or req.get("description") or ""
    if len(desc) > 5000: errors.append(f"deskripsi {len(desc)} char > batas YouTube 5000")
    vis = (yt.get("visibility") or "public").lower()
    if vis not in ("public", "private", "unlisted"): errors.append(f"visibility tidak valid: {vis}")

    master = None
    if req.get("master_file"):
        master = (media_dir / req["master_file"]) if not Path(req["master_file"]).is_absolute() else Path(req["master_file"])
        if not master.exists(): errors.append(f"master tidak ditemukan: {master}")
    elif req.get("drive_file_id") or req.get("drive_url"):
        warnings.append("mode Drive-link: SHA-256/ukuran TIDAK diverifikasi (Zernio menyalin dari Drive)")
    else:
        errors.append("request harus punya master_file ATAU drive_file_id/drive_url")

    if master and master.exists():
        if req.get("expected_size") and master.stat().st_size != int(req["expected_size"]):
            errors.append(f"ukuran master {master.stat().st_size} != metadata {req['expected_size']}")
        digest = sha256_file(master)
        if req.get("sha256") and digest.lower() != str(req["sha256"]).lower():
            errors.append("SHA-256 master tidak cocok dengan metadata")
        req["_master_sha"] = digest
        # Gate provenance Remotion untuk master BARU (bukan legacy)
        prov = req.get("remotion_provenance") or req.get("provenance")
        is_legacy = bool(req.get("legacy"))
        if not prov and not is_legacy and not allow_legacy:
            errors.append("master baru tanpa remotion_provenance (@remotion/renderer) -- "
                          "isi field remotion_provenance, tandai legacy:true untuk master lama, "
                          "atau jalankan dengan --allow-legacy secara sadar")
    thumb = None
    tname = req.get("thumbnail_file") or (yt.get("thumbnail") if isinstance(yt.get("thumbnail"), str) else None)
    if tname:
        thumb = (media_dir / tname) if not Path(tname).is_absolute() else Path(tname)
        if not thumb.exists(): errors.append(f"thumbnail tidak ditemukan: {thumb}")
        elif thumb.stat().st_size > THUMB_MAX_REPO: errors.append(f"thumbnail {thumb.stat().st_size} B > batas repo 2 MB")
        elif thumb.suffix.lower() not in (".jpg", ".jpeg"): warnings.append("thumbnail bukan JPEG -- pengalaman repo: PNG rawan error di Zernio, konversi ke JPG")
    else:
        warnings.append("tanpa thumbnail kustom")

    pub_file = ROOT / "published.json"
    if pub_file.exists() and not force:
        try: published = json.loads(pub_file.read_text())
        except Exception: published = []
        key_sha = req.get("_master_sha") or req.get("sha256")
        for item in published:
            if item.get("episode") and item.get("episode") == req.get("episode"):
                errors.append(f"episode {req['episode']} sudah ada di published.json (pakai --force bila memang disengaja)")
            if key_sha and item.get("sha256") == key_sha:
                errors.append("SHA-256 master ini sudah pernah terbit (pakai --force bila memang disengaja)")
    return errors, warnings, master, thumb

def build_payload(req: dict, video_url: str, thumb_url: str | None, account_id: str):
    # Facebook-only: aktif bila request memuat facebook_account_id TANPA blok
    # youtube. Mengikuti docs.zernio.com/platforms/facebook/posts: feed post
    # dengan 1 video; content = caption FB; pageId opsional (default Page).
    fb_id = req.get("facebook_account_id")
    if fb_id and not req.get("youtube"):
        fb = req.get("facebook") or {}
        psd = {}
        if fb.get("page_id"): psd["pageId"] = str(fb["page_id"])
        if fb.get("first_comment"): psd["firstComment"] = fb["first_comment"]
        entry = {"platform": "facebook", "accountId": fb_id}
        if psd: entry["platformSpecificData"] = psd
        payload = {"content": fb.get("caption") or req.get("title") or "",
                   "mediaItems": [{"url": video_url, "type": "video"}],
                   "platforms": [entry]}
        if req.get("scheduled_for"):
            payload["scheduledFor"] = req["scheduled_for"]
            if req.get("timezone"): payload["timezone"] = req["timezone"]
        else:
            payload["publishNow"] = True
        return payload
    # TikTok-only: aktif bila request memuat tiktok_account_id TANPA blok
    # youtube dan TANPA facebook_account_id. Payload satu platform tiktok
    # dengan tiktokSettings lengkap + customContent = caption.
    tt_only_id = req.get("tiktok_account_id")
    if tt_only_id and not req.get("youtube") and not fb_id:
        tt = req.get("tiktok") or {}
        tt_settings = {"privacy_level": tt.get("privacy_level", "PUBLIC_TO_EVERYONE"),
                       "allow_comment": bool(tt.get("allow_comment", True)),
                       "allow_duet": bool(tt.get("allow_duet", False)),
                       "allow_stitch": bool(tt.get("allow_stitch", False)),
                       "content_preview_confirmed": True,
                       "express_consent_given": True,
                       "video_made_with_ai": bool(tt.get("video_made_with_ai", True))}
        tt_entry = {"platform": "tiktok", "accountId": tt_only_id,
                    "platformSpecificData": {"tiktokSettings": tt_settings}}
        if tt.get("caption"): tt_entry["customContent"] = tt["caption"]
        payload = {"content": tt.get("caption") or req.get("title") or "",
                   "mediaItems": [{"url": video_url, "type": "video"}],
                   "platforms": [tt_entry]}
        if req.get("scheduled_for"):
            payload["scheduledFor"] = req["scheduled_for"]
            if req.get("timezone"): payload["timezone"] = req["timezone"]
        else:
            payload["publishNow"] = True
        return payload
    yt = req.get("youtube") or req
    title = yt.get("title") or req.get("title")
    desc = yt.get("description") or req.get("description") or title
    psd = {"title": title, "visibility": (yt.get("visibility") or "public").lower(),
           "categoryId": str(yt.get("category_id") or yt.get("categoryId") or "22"),
           "madeForKids": bool(yt.get("made_for_kids", False)),
           "containsSyntheticMedia": bool(yt.get("contains_synthetic_media", False))}
    playlist = yt.get("playlist_id") or os.environ.get("ZERNIO_PLAYLIST_ID")
    if playlist: psd["playlistId"] = playlist
    if yt.get("first_comment"): psd["firstComment"] = yt["first_comment"]
    media_item = {"url": video_url, "type": "video"}
    if thumb_url: media_item["thumbnail"] = thumb_url
    platforms = [{"platform": "youtube", "accountId": account_id, "platformSpecificData": psd}]
    # TikTok (opsional): aktif bila request memuat tiktok_account_id. Mengikuti
    # docs.zernio.com: tiktokSettings wajib privacy_level, allow_comment,
    # allow_duet, allow_stitch, content_preview_confirmed, express_consent_given.
    tt_id = req.get("tiktok_account_id")
    if tt_id:
        tt = req.get("tiktok") or {}
        tt_settings = {"privacy_level": tt.get("privacy_level", "PUBLIC_TO_EVERYONE"),
                       "allow_comment": bool(tt.get("allow_comment", True)),
                       "allow_duet": bool(tt.get("allow_duet", False)),
                       "allow_stitch": bool(tt.get("allow_stitch", False)),
                       "content_preview_confirmed": True,
                       "express_consent_given": True,
                       "video_made_with_ai": bool(tt.get("video_made_with_ai", True))}
        tt_entry = {"platform": "tiktok", "accountId": tt_id,
                    "platformSpecificData": {"tiktokSettings": tt_settings}}
        if tt.get("caption"): tt_entry["customContent"] = tt["caption"]
        platforms.append(tt_entry)
    payload = {"content": desc, "mediaItems": [media_item], "platforms": platforms}
    tags = yt.get("tags") or req.get("tags")
    if tags: payload["tags"] = tags
    if req.get("scheduled_for"):
        payload["scheduledFor"] = req["scheduled_for"]
        if req.get("timezone"): payload["timezone"] = req["timezone"]
    else:
        payload["publishNow"] = True
    return payload

def drive_link(req: dict) -> str:
    if req.get("drive_url"): return req["drive_url"]
    return f"https://drive.google.com/file/d/{req['drive_file_id']}/view"

def main():
    ap = argparse.ArgumentParser(description="Uploader Zernio versi Muse (tanpa GitHub Actions)")
    ap.add_argument("--request", help="file JSON request (lihat queue/example.request.json)")
    ap.add_argument("--media-dir", default=str(ROOT / "media"), help="folder master+thumbnail lokal")
    ap.add_argument("--send", action="store_true", help="KIRIM beneran. Tanpa flag ini = dry-run")
    ap.add_argument("--force", action="store_true", help="abaikan cek duplikat published.json")
    ap.add_argument("--allow-legacy", action="store_true", help="lewati gate provenance Remotion")
    ap.add_argument("--check-accounts", action="store_true", help="GET /accounts saja, lalu berhenti")
    args = ap.parse_args()

    if args.check_accounts:
        if not has_credential(): raise SystemExit("[gagal] tidak ada kredensial: env ZERNIO_API_KEY kosong dan koneksi custom.zernio tidak tersedia")
        status, resp = http_json("GET", f"{api_base()}/accounts")
        print(f"HTTP {status}\n{json.dumps(resp, indent=2, ensure_ascii=False)[:4000]}")
        return

    if not args.request: raise SystemExit("[gagal] --request wajib (atau pakai --check-accounts)")
    req_path = Path(args.request)
    if not req_path.is_absolute(): req_path = (ROOT / args.request) if (ROOT / args.request).exists() else req_path
    req = json.loads(req_path.read_text())
    media_dir = Path(args.media_dir)

    errors, warnings, master, thumb = validate(req, media_dir, args.force, args.allow_legacy)
    for w in warnings: print(f"[peringatan] {w}")
    if errors:
        for e in errors: print(f"[gagal] {e}")
        raise SystemExit(f"Validasi gagal: {len(errors)} error. Tidak ada yang dikirim.")

    yt = req.get("youtube") or req
    title = yt.get("title") or req.get("title")
    idem_source = req.get('_master_sha') or req.get('sha256') or (drive_link(req) if (req.get('drive_file_id') or req.get('drive_url')) else '')
    idem = hashlib.sha256(f"{idem_source}|{title}".encode()).hexdigest()
    _cfg = ROOT / "zernio-account.json"
    _cfg_id = None
    if _cfg.exists():
        try: _cfg_id = json.loads(_cfg.read_text()).get("youtube_account_id")
        except Exception: _cfg_id = None
    account_id = os.environ.get("ZERNIO_YOUTUBE_ACCOUNT_ID") or req.get("youtube_account_id") or _cfg_id or "<ZERNIO_YOUTUBE_ACCOUNT_ID>"

    if not args.send:
        preview_url = f"<publicUrl hasil presign {master.name}>" if master else drive_link(req)
        payload = build_payload(req, preview_url, "<publicUrl thumbnail>" if thumb else None, str(account_id))
        print("DRY-RUN -- validasi lolos, TIDAK ada yang dikirim ke Zernio.")
        print(f"Idempotency-Key: {idem}")
        print(json.dumps(payload, indent=2, ensure_ascii=False))
        return

    if not has_credential(): raise SystemExit("[gagal] tidak ada kredensial Zernio -- berhenti sebelum memanggil Zernio")
    if str(account_id).startswith("<"): raise SystemExit("[gagal] account ID YouTube belum diketahui -- jalankan --check-accounts dulu")

    print("[1/4] GET /accounts ...")
    http_json("GET", f"{api_base()}/accounts")
    if master:
        print(f"[2/4] presign + PUT master {master.name} ...")
        video_url = upload_media(master)
    else:
        print("[2/4] mode Drive-link -- master tidak diupload, link diteruskan ke Zernio")
        video_url = drive_link(req)
    thumb_url = None
    if thumb:
        print(f"[3/4] presign + PUT thumbnail {thumb.name} ...")
        thumb_url = upload_media(thumb)
    else:
        print("[3/4] tanpa thumbnail kustom")
    payload = build_payload(req, video_url, thumb_url, str(account_id))
    print("[4/4] POST /posts ...")
    status, resp = http_json("POST", f"{api_base()}/posts", payload, {"Idempotency-Key": idem})
    print(f"HTTP {status}\n{json.dumps(resp, indent=2, ensure_ascii=False)[:4000]}")

    post = resp.get("post") or resp
    entry = {"episode": req.get("episode"), "title": title, "sha256": req.get("_master_sha"),
             "zernio_post_id": post.get("_id") or post.get("id"), "status": post.get("status"),
             "platforms": post.get("platforms")}
    pub_file = ROOT / "published.json"
    published = json.loads(pub_file.read_text()) if pub_file.exists() else []
    published.append(entry)
    pub_file.write_text(json.dumps(published, indent=2, ensure_ascii=False))
    print(f"[selesai] dicatat ke {pub_file}")

if __name__ == "__main__":
    main()
