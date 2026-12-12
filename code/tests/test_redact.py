import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from redact import learn_local_parts, redact_text, scan_text  # noqa: E402

FAKE = "jane.doe42" + "@" + "example-mail" + ".org"  # synthetic address assembled in pieces


def test_email_and_escaped_email_and_bare_handle_are_redacted():
    text = f'contact {FAKE} or grep "jane\\.doe42@example-mail\\\\.org" and the handle jane.doe42 alone'
    handles = learn_local_parts([text])
    assert "jane.doe42" in handles
    out = redact_text(text, handles)
    assert "jane.doe42" not in out and "example-mail" not in out and out.count("[redacted-email]") >= 3


def test_keys_are_redacted_but_ordinary_words_are_not():
    key = "sk-" + "A1b2C3d4E5f6G7h8I9j0"
    out = redact_text(f"token {key} and ghp_{'a' * 24} but also ask-coverage and task-list and risk-free")
    assert key not in out and "ghp_" not in out and out.count("[redacted-key]") == 2
    assert "ask-coverage" in out and "task-list" in out and "risk-free" in out


def test_scan_flags_emails_and_boundary_keys_only():
    assert scan_text(f"x {FAKE}") and scan_text("key sk-abc123")
    assert scan_text("ask-coverage check task-1 risk-free") == []
