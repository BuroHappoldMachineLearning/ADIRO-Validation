# pyright: strict
"""Regression checks for ZIP refresh and preservation of the last verified result."""

import hashlib
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile

import pytest

from verify import write_archive


def test_repeat_and_refresh(tmp_path: Path) -> None:
    folder = tmp_path / "results"
    archive = folder / "sparql-results.zip"
    checksum = folder / "SHA256SUMS"
    files = {"UC-03/results/B/empty.tsv": b"?x\n", "UC-01/results/A/q.tsv": b"?x\n1\n1\n"}
    write_archive(folder, files)
    original = archive.read_bytes()
    modified = archive.stat().st_mtime_ns
    write_archive(folder, dict(reversed(list(files.items()))))
    assert archive.read_bytes() == original
    assert archive.stat().st_mtime_ns == modified
    with ZipFile(archive) as z:
        assert z.namelist() == sorted(files)
        assert {name: z.read(name) for name in z.namelist()} == files

    updated = {"UC-01/results/A/q.tsv": b"?x\n2\n"}
    write_archive(folder, updated)
    assert archive.read_bytes() != original
    with ZipFile(archive) as z:
        assert z.namelist() == list(updated)
        assert z.read(z.namelist()[0]) == next(iter(updated.values()))
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    assert checksum.read_text(encoding="ascii") == f"{digest}  {archive.name}\n"


def test_other_compression_is_unchanged_but_damage_is_repaired(tmp_path: Path) -> None:
    folder = tmp_path / "results"
    archive = folder / "sparql-results.zip"
    checksum = folder / "SHA256SUMS"
    files = {"a.tsv": b"?x\n1\n", "b.tsv": b"?x\n"}
    write_archive(folder, files)
    original = archive.read_bytes()

    with ZipFile(archive, "w", ZIP_STORED) as z:
        for name, data in files.items():
            z.writestr(name, data)
    stored = archive.read_bytes()
    assert stored != original
    checksum.write_text(f"{hashlib.sha256(stored).hexdigest()}  {archive.name}\n", encoding="ascii")
    write_archive(folder, files)
    assert archive.read_bytes() == stored

    archive.write_bytes(b"damaged")
    checksum.write_text(f"{hashlib.sha256(b'damaged').hexdigest()}  {archive.name}\n", encoding="ascii")
    write_archive(folder, files)
    assert archive.read_bytes() == original


def test_failed_checksum_replacement_restores_archive(tmp_path: Path) -> None:
    folder = tmp_path / "results"
    folder.mkdir()
    archive = folder / "sparql-results.zip"
    archive.write_bytes(b"previous")
    (folder / "SHA256SUMS").mkdir()
    with pytest.raises(OSError):
        write_archive(folder, {"result.tsv": b"?x\n"})
    assert archive.read_bytes() == b"previous"
    assert sorted(p.name for p in folder.iterdir()) == ["SHA256SUMS", "sparql-results.zip"]


if __name__ == "__main__":
    pytest.main([__file__])
