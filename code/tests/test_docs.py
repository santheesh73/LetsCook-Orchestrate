"""Doc citations (file.py:N) must point at a real, non-blank line of a real file, so a refactor that moves code is noticed."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
DOCS = ["DESIGN.md", "docs/INTERVIEW_PREP.md", "docs/STATUS.md"]


def _find(name: str) -> Path | None:
    return next((p for d in ("code/letscook", "code/evaluation", "code") if (p := ROOT / d / name).exists()), None)


def test_doc_line_citations_point_at_real_code_lines():
    if not all((ROOT / d).exists() for d in DOCS):
        pytest.skip("repository layout absent (running from the unzipped code.zip)")
    bad, seen = [], 0
    for doc in DOCS:
        for n, line in enumerate((ROOT / doc).read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r"([a-z_]+\.py):(\d+)(?:-(\d+))?", line):
                seen += 1
                path = _find(m.group(1))
                src = path.read_text(encoding="utf-8").splitlines() if path else []
                lo, hi = int(m.group(2)), int(m.group(3) or m.group(2))
                if not path or hi > len(src) or not src[lo - 1].strip() or not src[hi - 1].strip():
                    bad.append(f"{doc}:{n} {m.group(0)}")
    assert seen > 20 and not bad, bad
