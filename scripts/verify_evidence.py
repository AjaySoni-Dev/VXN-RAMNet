"""Verify retained source/data/output identities without executing inference."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from vxn_ramnet.evaluation.evidence import validate_window_evidence
from vxn_ramnet.io.checksums import sha256_file
from vxn_ramnet.io.json import read_json
from vxn_ramnet.observability.provenance import source_identity


def verify(directory: Path, *, require_current_source: bool = True) -> None:
    report = read_json(directory / "report.json")
    source = report["environment"]["source"]
    if hashlib.sha256(json.dumps(source["files"], sort_keys=True).encode()).hexdigest() != source["sha256"]:
        raise ValueError("Recorded source identity is inconsistent")
    source_matches = source["sha256"] == source_identity()["sha256"]
    if require_current_source and not source_matches:
        raise ValueError("Evidence does not match the current runtime source")
    if any(method["metrics"]["error_count"] for method in report["methods"].values()):
        raise ValueError("Evidence contains classifier errors")
    for relative, digest in read_json(directory / "checksums.json").items():
        path = (directory / relative).resolve()
        if not path.is_relative_to(directory.resolve()) or not path.is_file() or sha256_file(path) != digest:
            raise ValueError(f"Artifact checksum mismatch: {relative}")
    bundle_path = directory / "window-evidence.json"
    if bundle_path.exists():
        if "window-evidence.json" not in read_json(directory / "checksums.json"):
            raise ValueError("Consolidated window evidence is missing its artifact checksum")
        validate_window_evidence(read_json(bundle_path, maximum_bytes=64_000_000), report)
    elif not (directory / "window-evidence").is_dir():
        raise ValueError("Window evidence is missing")
    source_status = "current source matches" if source_matches else "historical source retained; current source differs"
    print(f"Verified {report['dataset_id']}: artifact identities match; {source_status}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument(
        "--allow-historical-source",
        action="store_true",
        help="Verify saved artifacts without claiming a current-source run",
    )
    args = parser.parse_args()
    verify(args.directory, require_current_source=not args.allow_historical_source)
