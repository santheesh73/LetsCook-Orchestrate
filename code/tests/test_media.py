"""S3 (REQ-A8): media reads: strict vision schema, ffmpeg frames at timestamps, digests cached by file hash + prompt version,
corrupt files go to the unread register and the run continues."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from letscook import llm, media  # noqa: E402


@pytest.fixture()
def store(tmp_path, monkeypatch):
    monkeypatch.setattr(media, "DIGEST_PATH", tmp_path / "digests.json")
    monkeypatch.setattr(media, "_CACHE", None)
    media.reset_unread()
    calls: list[dict] = []

    def fake(system, user, schema, model, **kw):
        calls.append({"schema": schema, "cache_extra": kw.get("cache_extra"), "n_parts": len(user)})
        if "frames" in schema["properties"]:
            return {"frames": [{"timestamp_ms": 0, "description": "a test pattern", "visible_text": []},
                               {"timestamp_ms": 500, "description": "a moving test pattern", "visible_text": []}]}
        return {"objects": ["red square"], "background": "plain", "visible_text": ["SALE"], "text_language": "en",
                "cta": "", "notable": []}

    monkeypatch.setattr(llm, "call_json", fake)
    return tmp_path, calls


def _jpg(p: Path, color: str = "red") -> Path:
    Image.new("RGB", (64, 48), color).save(p)
    return p


def _mp4(p: Path) -> Path:
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc=duration=2:size=64x64:rate=5", "-pix_fmt", "yuv420p", str(p)], check=True)
    return p


def test_image_digest_cached_by_hash_and_version(store, monkeypatch):
    tmp, calls = store
    img = _jpg(tmp / "a.jpg")
    d = media.ensure("media/a.jpg", img)
    assert d["kind"] == "image" and d["objects"] == ["red square"] and d["prompt_version"] == media.PROMPT_VERSION
    assert d["sha256"] and len(calls) == 1
    media.ensure("media/a.jpg", img)                       # same bytes, same version: no new call
    assert len(calls) == 1
    _jpg(img, "blue")                                      # changed bytes: new hash, new call
    media.ensure("media/a.jpg", img)
    assert len(calls) == 2
    monkeypatch.setattr(media, "PROMPT_VERSION", "media-v2")  # new prompt version: rebuild
    media.ensure("media/a.jpg", img)
    assert len(calls) == 3
    assert json.loads(media.DIGEST_PATH.read_text())["media/a.jpg"]["prompt_version"] == "media-v2"


def test_video_frames_at_timestamps_become_one_contact_sheet(store):
    tmp, calls = store
    mp4 = _mp4(tmp / "v.mp4")
    frames = media.extract_frames(mp4, [0, 500, 1000, 9_999_000])  # the last stamp is past the end: skipped, not fatal
    assert [t for t, _ in frames] == [0, 500, 1000]
    d = media.ensure("media/v.mp4", mp4, [0, 500, 1000])
    assert d["kind"] == "video" and [f["timestamp_ms"] for f in d["frames"]] == [0, 500]
    assert len(calls) == 1 and "frames" in calls[0]["schema"]["properties"]   # one call per video, strict schema
    assert media.frame_detail("media/v.mp4", 500) == "a moving test pattern"


def test_corrupt_files_go_to_unread_and_run_continues(store, tmp_path):
    tmp, calls = store
    bad_img = tmp / "bad.jpg"
    bad_img.write_bytes(b"this is not a jpeg")
    bad_vid = tmp / "bad.mp4"
    bad_vid.write_bytes(b"garbage garbage garbage")
    good = _jpg(tmp / "good.jpg")
    assert media.ensure("media/bad.jpg", bad_img) is None
    assert media.ensure("media/bad.mp4", bad_vid, [0, 500]) is None
    assert media.ensure("media/good.jpg", good) is not None   # the run continues after a corrupt file
    assert [r["file"] for r in media.unread_rows()] == ["media/bad.jpg", "media/bad.mp4"]
    assert len(calls) == 1                                     # no model call was spent on the corrupt files
    out = tmp / "unread.csv"
    media.write_unread(out)
    assert out.read_text().splitlines()[0] == "file,reason"


def test_missing_file_is_unread_not_a_crash(store):
    tmp, _ = store
    assert media.ensure("media/nope.jpg", tmp / "nope.jpg") is None
    assert media.unread_rows()[0]["reason"].startswith("file not found")


def test_lookup_is_unchanged_for_existing_digests():
    media._CACHE = None
    d = media.load()
    assert len(d) == 88
    vid = next(k for k, v in d.items() if v["kind"] == "video")
    f = d[vid]["frames"][0]
    assert media.frame_detail(vid, f["timestamp_ms"]) == f["description"].strip()
    assert media.frame_detail(vid, 123456789) is None
