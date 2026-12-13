"""Pattern-based redaction for transcript files (no personal value is ever typed into this tool).

  python3 tools/redact.py IN [IN ...] --out OUTDIR      # writes redacted copies, originals untouched
  python3 tools/redact.py --scan PATH [PATH ...]        # prints hits of the verification pattern, exit 1 if any

Replaces any email-shaped string with [redacted-email] (also the regex-escaped spelling that appears inside JSON-encoded
shell commands, e.g. name@host\\\\.com) and any key-shaped string with [redacted-key]: `sk-` + 16 or more key characters,
plus common token prefixes (ghp_, github_pat_, AKIA, AIza, xox*-)."""
from __future__ import annotations

import argparse
import os
import re
import sys
import zipfile
from pathlib import Path

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\\*\.[A-Za-z0-9-]+)*\\*\.[A-Za-z]{2,}")
KEY = re.compile(r"(?<![A-Za-z0-9])(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
                 r"AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}|xox[abprs]-[A-Za-z0-9-]{10,})")
# the verification scan: any email-shaped string, or a key-shaped token starting at a word boundary
CUT_KEY = re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]*\[redacted-key\][A-Za-z0-9_-]*")
SCAN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}|(?<![A-Za-z0-9])sk-[A-Za-z0-9]")


_ROLE_LOCALS = {"noreply", "no-reply", "support", "info", "admin", "root", "git", "user"}


def learn_local_parts(texts) -> set[str]:
    """Local parts of the email-shaped strings found in the texts (never typed by hand): the bare handle must go too."""
    found = set()
    for t in texts:
        for m in EMAIL.findall(t):
            lp = m.split("@")[0]
            if len(lp) >= 6 and lp.lower() not in _ROLE_LOCALS and not m.lower().endswith(("anthropic.com", "example.com")):
                found.add(lp)
    return found


def redact_text(text: str, handles: set[str] | frozenset[str] = frozenset()) -> str:
    out = EMAIL.sub("[redacted-email]", text)
    for h in sorted(handles, key=len, reverse=True):
        out = re.sub(rf"(?<![A-Za-z0-9]){re.escape(h)}(?![A-Za-z0-9])", "[redacted-email]", out)
    out = CUT_KEY.sub("[redacted-key]", out)  # a key an older pass already cut: prefix + label + the tail that was left behind
    out = KEY.sub("[redacted-key]", out)  # whole key shapes first: replacing a fragment first would break the shape and leave the tail
    for lit in filter(None, os.environ.get("REDACT_LITERALS", "").split(",")):  # fragments of revoked keys seen in earlier commands
        out = out.replace(lit, "[redacted-key]")
    return out


def scan_text(text: str) -> list[str]:
    return [m.group(0)[:3] + "..." if "@" not in m.group(0) else "<email-shaped>" for m in SCAN.finditer(text)]


def _scan_zip(z: zipfile.ZipFile) -> int:
    hits = 0
    for n in z.namelist():
        data = z.read(n)
        if n.endswith(".zip"):
            import io
            hits += _scan_zip(zipfile.ZipFile(io.BytesIO(data)))
        else:
            hits += len(scan_text(data.decode("utf-8", errors="ignore")))
    return hits


def scan_path(path: Path) -> int:
    hits = 0
    for p in ([path] if path.is_file() else sorted(path.rglob("*"))):
        if not p.is_file():
            continue
        if p.suffix == ".zip":
            with zipfile.ZipFile(p) as z:
                hits += _scan_zip(z)
            continue
        hits += len(scan_text(p.read_text(encoding="utf-8", errors="ignore")))
    return hits


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("inputs", nargs="*", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--scan", nargs="+", type=Path)
    a = ap.parse_args()
    if a.scan:
        total = sum(scan_path(p) for p in a.scan)
        print(f"scan hits: {total}")
        return 1 if total else 0
    if not a.out:
        ap.error("--out is required when redacting")
    a.out.mkdir(parents=True, exist_ok=True)
    texts = {src: src.read_text(encoding="utf-8") for src in a.inputs}
    handles = learn_local_parts(texts.values())
    for src in a.inputs:
        text = texts[src]
        red = redact_text(text, handles)
        (a.out / src.name).write_text(red, encoding="utf-8", newline="")
        print(f"{src.name}: {len(text)} -> {len(red)} chars, "
              f"{len(EMAIL.findall(text))} emails and {len(KEY.findall(text))} keys redacted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
