"""Migrate a legacy evaluation's diagnostics without rerunning or altering measurements."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from vxn_ramnet.evaluation.evidence import build_window_evidence, record_bytes, validate_window_evidence
from vxn_ramnet.io.atomic import atomic_write_json
from vxn_ramnet.io.checksums import sha256_file
from vxn_ramnet.io.json import read_json


def consolidate(directory: Path) -> dict:
    directory = directory.resolve()
    legacy = directory / "window-evidence"
    target = directory / "window-evidence.json"
    if target.exists():
        raise FileExistsError("Consolidated evidence already exists; no files changed")
    if not legacy.is_dir() or legacy.is_symlink() or legacy.resolve().parent != directory:
        raise ValueError("Expected a contained, ordinary window-evidence directory")
    report = read_json(directory / "report.json")
    checksums = read_json(directory / "checksums.json")
    methods: dict[str, dict[str, dict]] = {}
    originals = {}
    for path in sorted(legacy.rglob("*")):
        if path.is_symlink():
            raise ValueError("Refusing to migrate linked paths")
        if path.is_dir():
            continue
        relative = path.relative_to(directory).as_posix()
        parts = path.relative_to(legacy).parts
        if len(parts) != 2 or path.suffix != ".json" or not path.resolve().is_relative_to(legacy):
            raise ValueError(f"Unexpected legacy evidence file: {relative}")
        if checksums.get(relative) != sha256_file(path):
            raise ValueError(f"Legacy checksum mismatch: {relative}")
        data = read_json(path)
        if record_bytes(data) != path.read_bytes():
            raise ValueError(f"Cannot reconstruct original serialization exactly: {relative}")
        methods.setdefault(parts[0], {})[path.stem] = data
        originals[relative] = checksums[relative]
    declared = {path for path in checksums if path.startswith("window-evidence/")}
    if set(originals) != declared:
        raise ValueError("Legacy checksum manifest and files differ")
    bundle = build_window_evidence(report["dataset_id"], methods)
    validate_window_evidence(bundle, report)
    atomic_write_json(target, bundle)
    restored = read_json(target, maximum_bytes=64_000_000)
    validate_window_evidence(restored, report)
    if restored != bundle:
        raise ValueError("Consolidated evidence round-trip failed; originals retained")
    # Both representations are checked before the checksum manifest or originals change.
    for relative, digest in originals.items():
        if sha256_file(directory / relative) != digest:
            raise ValueError("Legacy evidence changed during migration; originals retained")
    updated = {path: digest for path, digest in checksums.items() if path not in originals}
    updated["window-evidence.json"] = sha256_file(target)
    atomic_write_json(directory / "checksums.json", updated)
    shutil.rmtree(legacy)
    print(f"Consolidated {bundle['record_count']} records into {target}")
    return bundle


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    consolidate(parser.parse_args().directory)
