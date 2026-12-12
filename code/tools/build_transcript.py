"""Build chat_transcript.zip = log.txt + agent-trace.zip (Claude Code JSONL), redacted by pattern.

  python3 code/tools/build_transcript.py [--projects-dir ~/.claude/projects/<repo>] [--repo-root .]

Staging happens in a temp dir; originals (log.txt, the live session JSONL) are never modified."""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from redact import learn_local_parts, redact_text, scan_path  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[2])
    ap.add_argument("--projects-dir", type=Path, default=None)
    a = ap.parse_args()
    root = a.repo_root
    proj = a.projects_dir or Path.home() / ".claude" / "projects" / ("-" + str(root.resolve()).strip("/").replace("/", "-"))
    sessions = sorted(proj.glob("*.jsonl"))
    if not sessions:
        print(f"no Claude Code session files in {proj}", file=sys.stderr)
        return 1
    texts = {s: s.read_text(encoding="utf-8") for s in sessions}
    log_text = (root / "log.txt").read_text(encoding="utf-8")
    handles = learn_local_parts([*texts.values(), log_text])
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        log = tmp / "log.txt"
        log.write_text(redact_text(log_text, handles), encoding="utf-8", newline="")
        with zipfile.ZipFile(tmp / "agent-trace.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for s in sessions:
                z.writestr(f"agent-trace/claude-code/{s.name}", redact_text(texts[s], handles))
        with zipfile.ZipFile(root / "agent-trace.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for s in sessions:
                z.writestr(f"agent-trace/claude-code/{s.name}", redact_text(texts[s], handles))
        with zipfile.ZipFile(root / "chat_transcript.zip", "w", zipfile.ZIP_DEFLATED) as z:
            z.write(log, "log.txt")
            z.write(tmp / "agent-trace.zip", "agent-trace.zip")
        hits = scan_path(root / "chat_transcript.zip")
    print(f"chat_transcript.zip built from {len(sessions)} session file(s); scan hits: {hits}")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
