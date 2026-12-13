"""Writes failures.md: every worked-plan column miss tagged with its first failing stage and one cause class, with the differing values
quoted from both rows, sorted by count. Reads output files only; imports nothing from letscook/.
Usage: python3 -I code/evaluation/failures.py"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sample_accuracy as sa  # noqa: E402

ROOT = sa.ROOT
CLASS = {  # column -> (first failing stage, cause class from the R4 list)
    "worked-plan citation also cited by us (recall)": ("write", "citation"),
    "creative element (exact label)": ("write", "other: element label vocabulary"),
    "creative reference (exact)": ("investigate", "media: different copy line or timestamp cited"),
    "creative count": ("investigate", "other: creative entry added or omitted"),
    "one varied element": ("decide", "pooling or isolation: varied-element wording"),
    "creative ad_variant_id": ("investigate", "other: creative entry about a different ad"),
}


def quote(col: str, cid: str, g: dict, o: dict) -> str:
    if col.startswith("worked-plan citation"):
        gi = {r["source_id"] for r in json.loads(g[cid]["evidence_refs_json"])}
        oi = {r["source_id"] for r in json.loads(o[cid]["evidence_refs_json"])}
        return "missing " + ", ".join(sorted(gi - oi)[:5])
    if col.startswith("creative"):
        ge = [c.get("element") for c in json.loads(g[cid]["creative_recommendations_json"])]
        oe = [c.get("element") for c in json.loads(o[cid]["creative_recommendations_json"])]
        return f"theirs {ge} vs ours {oe}"[:160]
    return "see row"


def main() -> int:
    g, o = sa.rows(ROOT / "dataset" / "sample_output.csv"), sa.rows(ROOT / "output_sample.csv")
    _, per_case = sa.part1(g, o)
    rows = collections.defaultdict(list)
    for cid, res in per_case.items():
        for col, (a, b) in res.items():
            if a < b:
                stage, cause = CLASS.get(col, ("unclassified", "other"))
                rows[(stage, cause)].append((cid, col, f"{a}/{b}", quote(col, cid, g, o)))
    out = ["# Failures on the 37 worked plans (R4)", "",
           "Classes are hypotheses until a fix moves the column. Sorted by count; first failing stage named per row.", ""]
    for (stage, cause), items in sorted(rows.items(), key=lambda kv: -len(kv[1])):
        out += [f"## {cause} ({len(items)} misses; first failing stage: {stage})", "", "| case | column | ours | quoted difference |", "|---|---|---|---|"]
        out += [f"| {c} | {col} | {n} | {re.sub(r'[|]', '/', q)} |" for c, col, n, q in items] + [""]
    (Path(__file__).parent / "failures.md").write_text("\n".join(out), encoding="utf-8")
    print({f"{s}/{c}": len(v) for (s, c), v in rows.items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
