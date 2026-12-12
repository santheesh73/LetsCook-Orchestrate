"""Build vision digests for every file in dataset/media (cached by SHA-256 and prompt version, see letscook/media.py).
Usage: python3 -I code/tools/build_digests.py [--limit N]. Images: one call each. Videos: one contact sheet per video
(frames at segment boundaries and midpoints, timestamps burned in). Unreadable files are listed in evaluation/unread.csv."""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from letscook import llm, media  # noqa: E402

DS = ROOT / "dataset"


def boundaries() -> dict[str, list[int]]:
    a, v, d = (sqlite3.connect(DS / f"{n}.sqlite") for n in ("ads", "video_segment_metrics", "delivery_report"))
    out: dict[str, set[int]] = {}
    for did, s, e in v.execute("SELECT delivery_id, segment_start_ms, segment_end_ms FROM video_segment_metrics ORDER BY segment_report_id"):
        row = d.execute("SELECT ad_id FROM delivery_report WHERE delivery_id=?", (did,)).fetchone()
        mp = a.execute("SELECT media_path FROM ads WHERE ad_id=?", (row[0],)).fetchone() if row else None
        if mp:
            out.setdefault(mp[0], set()).update((s, e, (s + e) // 2))
    return {k: sorted(x) for k, x in out.items()}


def main() -> int:
    limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
    bnd, n = boundaries(), 0
    for p in sorted(p for p in (DS / "media").rglob("*") if p.suffix.lower() in (".jpg", ".mp4")):
        rel = p.relative_to(DS).as_posix()
        if limit is not None and n >= limit:
            break
        before = media.load().get(rel)
        d = media.ensure(rel, p, bnd.get(rel) or [0])
        n += d is not None and d is not before
        print(rel, "ok" if d else "unread", f"spent=${llm.spent_usd():.4f}")
    media.write_unread(ROOT / "code" / "evaluation" / "unread.csv")
    print(len(media.load()), "digests; unread", len(media.unread_rows()), "; spent $%.4f" % llm.spent_usd())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
