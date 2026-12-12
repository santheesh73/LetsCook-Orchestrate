"""Build vision digests for every file in dataset/media (cached by SHA-256). Usage: python3 -I code/tools/build_digests.py [--limit N]
Images: one call each. Videos: one contact sheet per video (frames at segment boundaries and midpoints, timestamps burned in)."""
from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from PIL import Image, ImageDraw  # noqa: E402

from letscook import llm  # noqa: E402

DS, OUT = ROOT / "dataset", ROOT / "code" / "letscook" / "digests.json"
MODEL = os.environ.get("OPENAI_MODEL_VISION_JUDGE", "gpt-6.2-sol")
IMG_SCHEMA = {"type": "object", "additionalProperties": False,
              "required": ["objects", "background", "visible_text", "text_language", "cta", "notable"],
              "properties": {"objects": {"type": "array", "items": {"type": "string"}}, "background": {"type": "string"},
                             "visible_text": {"type": "array", "items": {"type": "string"}}, "text_language": {"type": "string"},
                             "cta": {"type": "string"}, "notable": {"type": "array", "items": {"type": "string"}}}}
VID_SCHEMA = {"type": "object", "additionalProperties": False, "required": ["frames"], "properties": {"frames": {
    "type": "array", "items": {"type": "object", "additionalProperties": False,
                               "required": ["timestamp_ms", "description", "visible_text"],
                               "properties": {"timestamp_ms": {"type": "integer"}, "description": {"type": "string"},
                                              "visible_text": {"type": "array", "items": {"type": "string"}}}}}}}
SYS = ("You describe ad creative for an audit. State only what is visibly present. Quote visible text exactly. "
       "Use empty strings or empty lists when nothing is visible. Never guess brands or intent.")


def b64(img: Image.Image, side: int) -> str:
    img = img.convert("RGB")
    img.thumbnail((side, side))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def boundaries() -> dict[str, list[int]]:
    a, v, d = (sqlite3.connect(DS / f"{n}.sqlite") for n in ("ads", "video_segment_metrics", "delivery_report"))
    out: dict[str, set[int]] = {}
    for did, s, e in v.execute("SELECT delivery_id, segment_start_ms, segment_end_ms FROM video_segment_metrics ORDER BY segment_report_id"):
        row = d.execute("SELECT ad_id FROM delivery_report WHERE delivery_id=?", (did,)).fetchone()
        mp = a.execute("SELECT media_path FROM ads WHERE ad_id=?", (row[0],)).fetchone() if row else None
        if mp:
            out.setdefault(mp[0], set()).update((s, e, (s + e) // 2))
    return {k: sorted(x) for k, x in out.items()}


def frames(path: Path, stamps: list[int]) -> list[tuple[int, Image.Image]]:
    res = []
    with tempfile.TemporaryDirectory() as td:
        for t in stamps:
            f = Path(td) / f"{t}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t / 1000:.3f}", "-i", str(path), "-frames:v", "1", str(f)],
                           check=False)
            if f.exists():
                res.append((t, Image.open(f).convert("RGB")))
    return res


def sheet(fr: list[tuple[int, Image.Image]]) -> Image.Image:
    w = 320
    cells = []
    for t, im in fr:
        im = im.copy()
        im.thumbnail((w, w))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 90, 14), fill="black")
        d.text((2, 1), f"t={t}ms", fill="white")
        cells.append(im)
    cols = min(4, len(cells))
    rows = (len(cells) + cols - 1) // cols
    h = max(c.height for c in cells)
    out = Image.new("RGB", (cols * w, rows * h), "white")
    for i, c in enumerate(cells):
        out.paste(c, ((i % cols) * w, (i // cols) * h))
    return out


def main() -> int:
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    digests = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    bnd = boundaries()
    files = sorted(p for p in (DS / "media").rglob("*") if p.suffix.lower() in (".jpg", ".mp4"))
    n = 0
    for p in files:
        rel = p.relative_to(DS).as_posix()
        sha = hashlib.sha256(p.read_bytes()).hexdigest()
        if rel in digests and digests[rel]["sha256"] == sha:
            continue
        if limit is not None and n >= limit:
            break
        n += 1
        if p.suffix.lower() == ".jpg":
            user = [{"type": "text", "text": "Describe this ad image."},
                    {"type": "image_url", "image_url": {"url": b64(Image.open(p), 768)}}]
            d = llm.call_json(SYS, user, IMG_SCHEMA, MODEL, cache_extra=sha, max_out=700)
            digests[rel] = {"sha256": sha, "kind": "image", **d}
        else:
            stamps = bnd.get(rel) or [0]
            fr = frames(p, stamps)
            if not fr:
                digests[rel] = {"sha256": sha, "kind": "video", "frames": []}
                continue
            user = [{"type": "text", "text": "This contact sheet shows video frames labelled t=<ms>. Describe each labelled frame."},
                    {"type": "image_url", "image_url": {"url": b64(sheet(fr), 1400)}}]
            d = llm.call_json(SYS, user, VID_SCHEMA, MODEL, cache_extra=sha, max_out=1800)
            digests[rel] = {"sha256": sha, "kind": "video", "frames": d["frames"]}
        OUT.write_text(json.dumps(digests, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
        print(rel, f"spent=${llm.spent_usd():.4f}")
    print(len(digests), "digests; spent $%.4f (pessimistic prices)" % llm.spent_usd())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
