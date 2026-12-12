"""Read-only access to the dataset SQLite files (copied into one in-memory DB with indexes)."""
from __future__ import annotations

import os
import sqlite3
from pathlib import Path

_CODE = Path(__file__).resolve().parents[1]
_ROOT = next((b for b in (Path(os.environ["DATASET_ROOT"]) if os.environ.get("DATASET_ROOT") else _CODE.parent,
                          _CODE.parent, _CODE, Path.cwd()) if (b / "dataset" / "marketing_requests.csv").exists()), _CODE.parent)
DATASET = _ROOT / "dataset"
FILES = ["ab_tests", "ad_limits", "ads", "case_scopes", "delivery_report", "outcome_reports",
         "secondary_reports", "video_segment_metrics"]
INDEXES = [
    "CREATE INDEX i_scope_case ON case_scopes(case_id)",
    "CREATE INDEX i_del_scope ON delivery_report(scope_id)",
    "CREATE INDEX i_out_del ON outcome_reports(delivery_id)",
    "CREATE INDEX i_sec_del ON secondary_reports(delivery_id)",
    "CREATE INDEX i_lim_scope ON ad_limits(scope_id, ad_id)",
]


class DB:
    def __init__(self, dataset: Path = DATASET):
        self.con = sqlite3.connect(":memory:")
        self.con.row_factory = sqlite3.Row
        for name in FILES:
            src = sqlite3.connect(f"file:{dataset / (name + '.sqlite')}?mode=ro", uri=True)
            for (sql,) in src.execute("SELECT sql FROM sqlite_master WHERE type='table'"):
                self.con.execute(sql)
            table = name
            cols = [r[1] for r in src.execute(f"PRAGMA table_info({table})")]
            rows = src.execute(f"SELECT {','.join(cols)} FROM {table}").fetchall()
            # canonical insertion order: output never depends on the physical row order of the source files
            rows.sort(key=lambda r: tuple((v is None, "" if v is None else v) for v in r))
            self.con.executemany(
                f"INSERT INTO {table} VALUES ({','.join('?' * len(cols))})", rows)
            src.close()
        for ix in INDEXES:
            self.con.execute(ix)

    def q(self, sql: str, *args) -> list[dict]:
        return [dict(r) for r in self.con.execute(sql, args)]
