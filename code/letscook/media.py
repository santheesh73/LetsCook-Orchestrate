"""LOAD stage, media: images go to a vision model with a strict schema, videos become ffmpeg frames at named timestamps
(one contact sheet per video). Digests are cached by file SHA-256 plus prompt version in letscook/digests.json.
A corrupt or missing file goes to the unread register (evaluation/unread.csv) and the run continues."""
from __future__ import annotations

import base64
import csv
import hashlib
import io
import json
import os
import subprocess
import tempfile
import threading
from pathlib import Path

from PIL import Image, ImageDraw

from . import flags, llm
from .db import DATASET

PROMPT_VERSION = "media-v1"  # chosen: bump to rebuild every digest after a prompt or schema change
DIGEST_PATH = Path(__file__).resolve().parent / "digests.json"
MODEL = os.environ.get("OPENAI_MODEL_VISION_JUDGE", "gpt-6.2-sol")
SHEET_CELL_PX, IMG_SIDE_PX, SHEET_SIDE_PX = 320, 768, 1400  # chosen: legible text in the contact sheet at modest token cost
_CACHE: dict | None = None
_UNREAD: list[dict] = []
_LOCK = threading.Lock()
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


# ---- unread register -------------------------------------------------------------------------
def reset_unread() -> None:
    with _LOCK:
        _UNREAD.clear()


def unread(rel: str, reason: str) -> None:
    with _LOCK:
        if not any(r["file"] == rel for r in _UNREAD):
            _UNREAD.append({"file": rel, "reason": reason[:160]})


def unread_rows() -> list[dict]:
    with _LOCK:
        return sorted(_UNREAD, key=lambda r: r["file"])


def write_unread(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["file", "reason"], lineterminator="\n")
        w.writeheader()
        w.writerows(unread_rows())


# ---- digest store (lookup never calls a model) -----------------------------------------------
def load() -> dict:
    global _CACHE
    if _CACHE is None:
        _CACHE = json.loads(DIGEST_PATH.read_text(encoding="utf-8")) if DIGEST_PATH.exists() else {}
    return _CACHE


def _save() -> None:
    tmp = DIGEST_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(load(), ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")
    tmp.replace(DIGEST_PATH)


def frame_detail(media_path: str, ms: int) -> str | None:
    """The digest sentence for the frame captured at ms (exact timestamp), or None."""
    for f in load().get(media_path or "", {}).get("frames", []):
        if f["timestamp_ms"] == ms and f["description"].strip():
            return f["description"].strip()
    return None


def image_detail(media_path: str) -> str | None:
    d = load().get(media_path or "")
    if not d or d.get("kind") != "image" or not d.get("objects"):
        return None
    txt = f' Visible text: {"; ".join(chr(8220) + t + chr(8221) for t in d["visible_text"])}.' if d["visible_text"] else ""
    return f'{", ".join(d["objects"][:4])} against {d["background"].strip().rstrip(".")}.{txt}'


# ---- building -------------------------------------------------------------------------------
def b64(img: Image.Image, side: int) -> str:
    img = img.convert("RGB")
    img.thumbnail((side, side))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def extract_frames(path: Path, stamps: list[int]) -> list[tuple[int, Image.Image]]:
    """ffmpeg one frame per timestamp; a timestamp the video cannot reach is skipped, not fatal."""
    res = []
    with tempfile.TemporaryDirectory() as td:
        for t in stamps:
            f = Path(td) / f"{t}.jpg"
            subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t / 1000:.3f}", "-i", str(path), "-frames:v", "1", str(f)],
                           check=False, capture_output=True)
            if f.exists():
                res.append((t, Image.open(f).convert("RGB")))
    return res


def sheet(fr: list[tuple[int, Image.Image]]) -> Image.Image:
    cells = []
    for t, im in fr:
        im = im.copy()
        im.thumbnail((SHEET_CELL_PX, SHEET_CELL_PX))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 90, 14), fill="black")
        d.text((2, 1), f"t={t}ms", fill="white")
        cells.append(im)
    cols = min(4, len(cells))
    rows = (len(cells) + cols - 1) // cols
    h = max(c.height for c in cells)
    out = Image.new("RGB", (cols * SHEET_CELL_PX, rows * h), "white")
    for i, c in enumerate(cells):
        out.paste(c, ((i % cols) * SHEET_CELL_PX, (i // cols) * h))
    return out


def _llm_version() -> str:
    return "v1" if PROMPT_VERSION == "media-v1" else PROMPT_VERSION  # media-v1 keeps the original response cache keys


def _fresh(entry: dict | None, sha: str) -> bool:
    return bool(entry) and entry.get("sha256") == sha and entry.get("prompt_version", "media-v1") == PROMPT_VERSION


def _build(rel: str, path: Path, sha: str, stamps: list[int]) -> dict | None:
    if path.suffix.lower() == ".jpg":
        try:
            im = Image.open(path)
            im.load()
        except Exception as exc:  # noqa: BLE001 - any decode failure means an unreadable asset
            unread(rel, f"image decode failed: {type(exc).__name__}")
            return None
        user = [{"type": "text", "text": "Describe this ad image."}, {"type": "image_url", "image_url": {"url": b64(im, IMG_SIDE_PX)}}]
        d = llm.call_json(SYS, user, IMG_SCHEMA, MODEL, version=_llm_version(), cache_extra=sha, max_out=700)
        return {"sha256": sha, "prompt_version": PROMPT_VERSION, "kind": "image", **d}
    fr = extract_frames(path, stamps or [0])
    if not fr:
        unread(rel, "video has no decodable frames")
        return None
    user = [{"type": "text", "text": "This contact sheet shows video frames labelled t=<ms>. Describe each labelled frame."},
            {"type": "image_url", "image_url": {"url": b64(sheet(fr), SHEET_SIDE_PX)}}]
    d = llm.call_json(SYS, user, VID_SCHEMA, MODEL, version=_llm_version(), cache_extra=sha, max_out=1800)
    return {"sha256": sha, "prompt_version": PROMPT_VERSION, "kind": "video", "frames": d["frames"]}


def ensure(rel: str, path: Path | None = None, stamps: list[int] | None = None) -> dict | None:
    """Return the digest for an asset, building it (one vision call) when the file hash or prompt version changed.
    None means the asset could not be read; the run continues."""
    p = path or DATASET / rel
    if not p.exists():
        unread(rel, "file not found")
        return None
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    cur = load().get(rel)
    if _fresh(cur, sha):
        return cur
    try:
        d = _build(rel, p, sha, stamps or [])
    except Exception as exc:  # noqa: BLE001 - a failed model call must not stop the run; the row is flagged
        flags.add(llm.current()[1], "media", f"{type(exc).__name__}: {exc}")
        return None
    if d is None:
        return None
    with _LOCK:
        load()[rel] = d
        _save()
    return d
