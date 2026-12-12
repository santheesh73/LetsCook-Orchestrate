"""Build code.zip from code/ in a clean staging dir (no dataset, .env, venvs, pycache, nested zips).
Includes the replay cache (model responses only), scored traces and the evaluation reports. Usage: python3 code/tools/package.py"""
from __future__ import annotations

import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC, STAGE = ROOT / "code", ROOT / "submission-stage"
SKIP_DIR = {"__pycache__", ".pytest_cache", ".ruff_cache", ".venv", "venv", "node_modules"}
SKIP_FILE = re.compile(r"(^\.env$|\.zip$|\.pyc$)")
SECRET = re.compile(r"sk-[A-Za-z0-9_\-]{20,}")


def main() -> int:
    if STAGE.exists():
        shutil.rmtree(STAGE)
    n = 0
    for p in sorted(SRC.rglob("*")):
        rel = p.relative_to(SRC)
        if p.is_dir() or SKIP_DIR & set(rel.parts) or SKIP_FILE.search(p.name):
            continue
        if SECRET.search(p.read_text(encoding="utf-8", errors="ignore")):
            print("SECRET-LIKE STRING in", rel)
            return 1
        (STAGE / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, STAGE / rel)
        n += 1
    out = ROOT / "code.zip"
    out.unlink(missing_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(STAGE.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(STAGE).as_posix())
    print(f"code.zip: {n} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
