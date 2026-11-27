import json, re, base64
from pathlib import Path

ROOT = Path("curated")      # ubah jika nama folder Anda berbeda
OUT_MAX = 4_500_000         # batas ukuran per berkas bundel (byte)

data = json.loads((ROOT / "symbols.json").read_text(encoding="utf-8"))
items = data["symbols"] if isinstance(data, dict) and "symbols" in data else data

def find_file(name):
    for base in (ROOT, ROOT / "symbols", ROOT / "custom"):
        for cand in (base / name, base / Path(name).name):
            if cand.is_file():
                return cand
    return None

def clean_svg(text):
    text = re.sub(r"<\?xml[^>]*\?>", "", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"<script.*?</script>", "", text, flags=re.S | re.I)
    text = re.sub(r"\son\w+\s*=\s*(\"[^\"]*\"|'[^']*')", "", text, flags=re.I)
    return re.sub(r"\s+", " ", text).strip()

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
entries, missing = [], []

for it in items:
    e = dict(it)
    fn = it.get("filename")
    if fn:
        p = find_file(fn)
        if p is None:
            missing.append(fn)
            continue
        ext = p.suffix.lower()
        if ext == ".svg":
            e["svg"] = clean_svg(p.read_text(encoding="utf-8", errors="ignore"))
        elif ext in MIME:
            e["dataUri"] = f"data:{MIME[ext]};base64," + base64.b64encode(p.read_bytes()).decode()
    entries.append(e)  # entri tanpa gambar (placeholder) tetap disertakan

chunks, cur, size = [], [], 0
for e in entries:
    s = len(json.dumps(e, ensure_ascii=False).encode("utf-8"))
    if cur and size + s > OUT_MAX:
        chunks.append(cur)
        cur, size = [], 0
    cur.append(e)
    size += s
if cur:
    chunks.append(cur)

for i, c in enumerate(chunks, 1):
    name = "symbols-bundle.json" if len(chunks) == 1 else f"symbols-bundle-{i}.json"
    (ROOT / name).write_text(json.dumps({"version": 1, "symbols": c}, ensure_ascii=False), encoding="utf-8")
    print(name, "->", len(c), "simbol")

print("Total:", len(entries), "| berkas tidak ditemukan:", missing if missing else "tidak ada")