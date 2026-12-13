"""LOAD stage: the only door to the dataset. Every read goes through a named tool that
(1) applies the case cutoff inside the loader, (2) keeps dataset record ids, and (3) appends to the opened-records ledger.
Authority tiers and supersession stay in evidence.py; this module only returns what the cutoff allows."""
from __future__ import annotations

import contextlib
import contextvars
import re
from typing import Any

from .db import DATASET, DB

_OPENED_BY: contextvars.ContextVar[str] = contextvars.ContextVar("lc_opened_by", default="code")


@contextlib.contextmanager
def opened_by(who: str):
    """Mark tool calls made inside the block as opened by the model (default: code)."""
    tok = _OPENED_BY.set(who)
    try:
        yield
    finally:
        _OPENED_BY.reset(tok)


_BRIEFS: dict[str, dict] = {}


def _field(text: str, label: str) -> str:
    m = re.search(r"\*\*" + label + r"\*\*\s*([^\n]+)", text)
    return m.group(1).strip() if m else ""


def _money(text: str) -> float | None:
    m = re.search(r"USD\s*([\d,]+(?:\.\d+)?)", text)
    return float(m.group(1).replace(",", "")) if m else None


def _briefs() -> dict[str, dict]:
    if not _BRIEFS:
        for f in sorted((DATASET / "campaign_briefs").glob("*.md")):
            t = f.read_text(encoding="utf-8")
            cid = re.search(r"`(campaign_\d+)`", t)
            if cid:
                _BRIEFS[cid.group(1)] = {"campaign_id": cid.group(1), "title": t.splitlines()[0].lstrip("# ").strip(),
                                         "primary_metric": _field(t, "Primary metric"), "qualifying_outcome": _field(t, "Qualifying outcome"),
                                         "total_budget_usd": _money(_field(t, "Total budget")),
                                         "testing_allowance_usd": _money(_field(t, "Testing allowance")),
                                         "decision_deadline": _field(t, "Decision deadline")}
    return _BRIEFS


class Tools:
    def __init__(self, db: DB):
        self._db = db
        self.ledger: list[dict] = []
        self.case_id: str | None = None
        self.cutoff: str | None = None

    # ---- case binding -------------------------------------------------------------------------
    def begin(self, case: dict, reset: bool = True) -> None:
        if reset or self.case_id != case["case_id"]:
            self.ledger = []
        self.case_id, self.cutoff = case["case_id"], case["as_of"]

    def ensure(self, case: dict) -> None:
        if self.case_id != case["case_id"] or self.cutoff != case["as_of"]:
            self.begin(case)

    def cut(self, as_of: str | None = None) -> str | None:
        """The effective cutoff: nothing dated after the bound case's as_of is ever returned."""
        return min(as_of, self.cutoff) if as_of and self.cutoff else (as_of or self.cutoff)

    def _q(self, sql: str, *args) -> list[dict]:
        return self._db.q(sql, *args)

    def _log(self, tool: str, args: dict, rows: list[dict], key: str | tuple[str, ...]) -> None:
        keys = (key,) if isinstance(key, str) else key
        ids = sorted({str(r[k]) for r in rows for k in keys if r.get(k) is not None})
        self.ledger.append({"case_id": self.case_id, "tool": tool, "args": args, "record_ids": ids, "opened_by": _OPENED_BY.get()})

    def opened_ids(self) -> set[str]:
        return {i for e in self.ledger for i in e["record_ids"]}

    # ---- undated catalog and scope tools ------------------------------------------------------
    def scopes(self, case_id: str) -> list[dict]:
        rows = self._q("SELECT * FROM case_scopes WHERE case_id=? ORDER BY scope_id", case_id)
        self._log("scopes", {"case_id": case_id}, rows, "scope_id")
        return rows

    def ad(self, ad_id: str | None) -> dict | None:
        rows = self._q("SELECT * FROM ads WHERE ad_id=?", ad_id) if ad_id else []
        self._log("ad", {"ad_id": ad_id}, rows, "ad_id")
        return rows[0] if rows else None

    def brief(self, campaign_id: str) -> dict | None:
        """The client's campaign brief (dataset/campaign_briefs): budget, testing allowance, deadline, metric. Undated, like the catalog."""
        b = _briefs().get(campaign_id)
        self._log("brief", {"campaign_id": campaign_id}, [{"id": f"brief_{campaign_id}"}] if b else [], "id")
        return dict(b) if b else None

    def brands(self) -> list[str]:
        rows = self._q("SELECT DISTINCT brand FROM ads ORDER BY brand")
        self._log("brands", {}, [], "brand")
        return [r["brand"] for r in rows if r["brand"]]

    def peer_brands(self) -> list[str]:
        rows = self._q("SELECT DISTINCT brand FROM ads WHERE ad_source='peer' ORDER BY brand")
        self._log("peer_brands", {}, [], "brand")
        return [r["brand"] for r in rows]

    def peer_ads(self, delivery_id: str | None = None, brand: str | None = None) -> list[dict]:
        if delivery_id:
            rows = self._q("SELECT a.* FROM ads a JOIN delivery_report d ON d.ad_id=a.ad_id WHERE a.ad_source='peer' "
                           "AND d.delivery_id=? ORDER BY a.ad_id", delivery_id)
        else:
            rows = self._q("SELECT * FROM ads WHERE ad_source='peer' AND brand=? ORDER BY ad_id LIMIT 1", brand)
        self._log("peer_ads", {"delivery_id": delivery_id, "brand": brand}, rows, "ad_id")
        return rows

    def peer_delivery(self, ad_id: str, delivery_id: str | None = None) -> dict | None:
        """A peer's delivery with its scope descriptors. The date is returned only as a visibility marker
        (after_cutoff); no performance or report data is exposed."""
        rows = self._q("SELECT d.delivery_id, d.delivery_date, s.* FROM delivery_report d JOIN case_scopes s ON s.scope_id=d.scope_id "
                       "WHERE d.ad_id=? " + ("AND d.delivery_id=? " if delivery_id else "") + "ORDER BY d.delivery_date, d.delivery_id LIMIT 1",
                       *([ad_id, delivery_id] if delivery_id else [ad_id]))
        for r in rows:
            r["after_cutoff"] = bool(self.cutoff and r["delivery_date"] > self.cutoff)
        self._log("peer_delivery", {"ad_id": ad_id, "delivery_id": delivery_id}, rows, ("delivery_id", "scope_id"))
        return rows[0] if rows else None

    # ---- dated tools (cutoff applied here) ----------------------------------------------------
    def deliveries(self, scope_id: str, campaign_id: str, as_of: str) -> list[dict]:
        rows = self._q("SELECT d.* FROM delivery_report d JOIN ads a ON a.ad_id=d.ad_id "
                       "WHERE d.scope_id=? AND d.delivery_date<=? AND a.campaign_id=? AND a.ad_source='campaign' "
                       "ORDER BY d.ad_id, d.delivery_id", scope_id, self.cut(as_of), campaign_id)
        self._log("deliveries", {"scope_id": scope_id, "campaign_id": campaign_id}, rows, "delivery_id")
        return rows

    def delivery(self, delivery_id: str) -> dict | None:
        rows = self._q("SELECT * FROM delivery_report WHERE delivery_id=? AND delivery_date<=? ORDER BY delivery_id",
                       delivery_id, self.cut())
        self._log("delivery", {"delivery_id": delivery_id}, rows, "delivery_id")
        return rows[0] if rows else None

    def delivery_language(self, delivery_id: str) -> dict | None:
        rows = self._q("SELECT d.delivery_id, d.ad_id, s.language FROM delivery_report d JOIN case_scopes s ON s.scope_id=d.scope_id "
                       "WHERE d.delivery_id=? AND d.delivery_date<=?", delivery_id, self.cut())
        self._log("delivery_language", {"delivery_id": delivery_id}, rows, "delivery_id")
        return rows[0] if rows else None

    def outcome_reports(self, delivery_id: str, event: str, as_of: str) -> list[dict]:
        rows = self._q("SELECT * FROM outcome_reports WHERE delivery_id=? AND event=? AND stage='outcome' "
                       "AND reported_on<=? ORDER BY reported_on, report_id", delivery_id, event, self.cut(as_of))
        self._log("outcome_reports", {"delivery_id": delivery_id, "event": event}, rows, "report_id")
        return rows

    def goal_reported(self, delivery_id: str, event: str) -> bool:
        rows = self._q("SELECT report_id FROM outcome_reports WHERE delivery_id=? AND event=? AND reported_on<=? LIMIT 1",
                       delivery_id, event, self.cut())
        self._log("goal_reported", {"delivery_id": delivery_id, "event": event}, rows, "report_id")
        return bool(rows)

    def secondary_reports(self, delivery_id: str, metric: str, as_of: str) -> list[dict]:
        rows = self._q("SELECT * FROM secondary_reports WHERE delivery_id=? AND metric=? AND reported_on<=? "
                       "ORDER BY reported_on, report_id", delivery_id, metric, self.cut(as_of))
        self._log("secondary_reports", {"delivery_id": delivery_id, "metric": metric}, rows, "report_id")
        return rows

    def ad_limits(self, scope_id: str, ad_id: str, as_of: str) -> list[dict]:
        """Limits in force by the cutoff. A limit not yet in force is returned as an id-only marker (no terms)."""
        cut = self.cut(as_of)
        out = []
        for r in self._q("SELECT * FROM ad_limits WHERE scope_id=? AND ad_id=? ORDER BY reported_on, effective_on, limit_id", scope_id, ad_id):
            out.append({"limit_id": r["limit_id"], "not_yet_in_force": True} if r["effective_on"] > cut or r["reported_on"] > cut else r)
        self._log("ad_limits", {"scope_id": scope_id, "ad_id": ad_id}, out, "limit_id")
        return out

    def ab_tests(self, case_id: str, as_of: str) -> list[dict]:
        rows = self._q("SELECT a.* FROM ab_tests a JOIN delivery_report d ON d.delivery_id=a.delivery_id "
                       "JOIN case_scopes s ON s.scope_id=d.scope_id WHERE s.case_id=? AND a.reported_on<=? "
                       "ORDER BY a.comparison_id, a.arm_id", case_id, self.cut(as_of))
        self._log("ab_tests", {"case_id": case_id}, rows, ("comparison_id", "delivery_id"))
        return rows

    def delivery_window(self, delivery_id: str, as_of: str) -> tuple[int, int] | None:
        """Playback window (min start, max end ms) the delivery's video segments cover by the cutoff; None for no segments."""
        rows = self._q("SELECT MIN(segment_start_ms) AS lo, MAX(segment_end_ms) AS hi FROM video_segment_metrics "
                       "WHERE delivery_id=? AND reported_on<=?", delivery_id, self.cut(as_of))
        self._log("delivery_window", {"delivery_id": delivery_id}, [], "delivery_id")
        r = rows[0] if rows else {}
        return (r["lo"], r["hi"]) if r.get("lo") is not None else None

    def video_segments(self, case_id: str, ad_id: str, as_of: str) -> list[dict]:
        rows = self._q("SELECT v.* FROM video_segment_metrics v JOIN delivery_report d ON d.delivery_id=v.delivery_id "
                       "JOIN case_scopes s ON s.scope_id=d.scope_id WHERE s.case_id=? AND d.ad_id=? AND v.reported_on<=? "
                       "ORDER BY v.delivery_id, v.segment_start_ms", case_id, ad_id, self.cut(as_of))
        self._log("video_segments", {"case_id": case_id, "ad_id": ad_id}, rows, "segment_report_id")
        return rows


def as_tools(x: Any) -> Tools:
    return x if isinstance(x, Tools) else Tools(x)
