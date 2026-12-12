"""Vision digests (built once by tools/build_digests.py, cached by SHA-256). Visual claims quote these, never free text."""
from __future__ import annotations

import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent / "digests.json"
_CACHE: dict | None = None


def load() -> dict:
    global _CACHE
    if _CACHE is None:
        _CACHE = json.loads(_PATH.read_text(encoding="utf-8")) if _PATH.exists() else {}
    return _CACHE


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
