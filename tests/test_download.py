"""Downloads: saved files are reused, and an unfinished file never passes for a finished one."""

from pathlib import Path

import pytest
import requests

from hcap import ingest


class FakeReply:
    """Stands in for a `requests` reply: sends `chunks`, then raises `error` if one is given."""

    def __init__(self, chunks: list[bytes], status: int = 200, error: Exception | None = None) -> None:
        self.chunks, self.status, self.error = chunks, status, error

    def __enter__(self) -> "FakeReply":
        return self

    def __exit__(self, *_: object) -> None:
        return None

    def raise_for_status(self) -> None:
        if self.status >= 400:
            raise requests.HTTPError(f"{self.status} error")

    def iter_content(self, chunk_size: int):
        yield from self.chunks
        if self.error:
            raise self.error


def reply_with(monkeypatch: pytest.MonkeyPatch, reply: FakeReply) -> None:
    """Make every web request return `reply`."""
    monkeypatch.setattr(ingest.requests, "get", lambda *args, **kwargs: reply)


def test_a_saved_file_is_not_downloaded_again(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    saved = tmp_path / "file.csv"
    saved.write_bytes(b"saved")
    reply_with(monkeypatch, FakeReply([b"new"]))
    assert ingest.download("https://example.com/file.csv", saved).read_bytes() == b"saved"
    assert ingest.download("https://example.com/file.csv", saved, force=True).read_bytes() == b"new"


def test_a_finished_download_has_only_its_real_name(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    reply_with(monkeypatch, FakeReply([b"one,", b"two"]))
    dest = ingest.download("https://example.com/file.csv", tmp_path / "new folder" / "file.csv")
    assert dest.read_bytes() == b"one,two"
    assert [p.name for p in dest.parent.iterdir()] == ["file.csv"]


def test_an_interrupted_download_is_tried_again(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    dest = tmp_path / "file.csv"
    reply_with(monkeypatch, FakeReply([b"half"], error=requests.ConnectionError("dropped")))
    with pytest.raises(requests.ConnectionError):
        ingest.download("https://example.com/file.csv", dest)
    assert not dest.exists()
    reply_with(monkeypatch, FakeReply([b"whole"]))
    assert ingest.download("https://example.com/file.csv", dest).read_bytes() == b"whole"


def test_a_dead_link_raises_and_saves_nothing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    reply_with(monkeypatch, FakeReply([b"<html>not found</html>"], status=404))
    with pytest.raises(requests.HTTPError):
        ingest.download("https://example.com/gone.csv", tmp_path / "gone.csv")
    assert list(tmp_path.iterdir()) == []
