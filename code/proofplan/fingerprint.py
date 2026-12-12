"""Run fingerprint = sha256(dataset files + proofplan/*.py + config + versions)."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent if (CODE.parent / "dataset").exists() else CODE
VERSION_KEYS = ("PROMPT_VERSION", "SCHEMA_VERSION", "TEMPLATE_VERSION", "OPENAI_MODEL_TEXT",
                "OPENAI_MODEL_VISION_JUDGE")


def _files() -> list[Path]:
    ds = sorted(p for p in (ROOT / "dataset").rglob("*") if p.is_file())
    code = sorted((CODE / "proofplan").glob("*.py"))
    extra = sorted((CODE / "proofplan").glob("**/*.json"))
    return ds + code + extra


def run_fingerprint() -> str:
    h = hashlib.sha256()
    for p in _files():
        h.update(p.name.encode())
        h.update(hashlib.sha256(p.read_bytes()).digest())
    for k in VERSION_KEYS:
        h.update(f"{k}={os.environ.get(k, '')}".encode())
    return h.hexdigest()
