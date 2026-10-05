"""Lossless, indexed storage of complete per-query window diagnostics."""

from __future__ import annotations

import hashlib
import json


def record_bytes(evidence: dict) -> bytes:
    """Reconstruct the original atomic_write_json serialization exactly."""
    return (json.dumps(evidence, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")


def build_window_evidence(dataset_id: str, methods: dict[str, dict[str, dict]]) -> dict:
    originals = {}
    for method, queries in methods.items():
        for query_id, evidence in queries.items():
            data = record_bytes(evidence)
            originals[f"window-evidence/{method}/{query_id}.json"] = {
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }
    return {
        "schema_version": "1.0.0",
        "dataset_id": dataset_id,
        "description": "Complete window diagnostics grouped by method and query; no scores or windows omitted.",
        "record_count": len(originals),
        "index": {method: sorted(queries) for method, queries in methods.items()},
        "methods": methods,
        "original_files": originals,
    }


def validate_window_evidence(bundle: dict, report: dict) -> None:
    """Check identities, coverage, and exact reconstruction of every record."""
    if bundle.get("schema_version") != "1.0.0" or bundle.get("dataset_id") != report["dataset_id"]:
        raise ValueError("Window evidence schema or dataset identity mismatch")
    expected = build_window_evidence(bundle["dataset_id"], bundle["methods"])
    for field in ("record_count", "index", "original_files"):
        if bundle.get(field) != expected[field]:
            raise ValueError(f"Window evidence {field} mismatch")
    query_ids = {query["id"] for query in report["dataset"]["queries"]}
    expected_methods = {method for method in report["methods"] if method.startswith("vxn_")}
    if set(bundle["methods"]) != expected_methods:
        raise ValueError("Window evidence method coverage mismatch")
    for method, queries in bundle["methods"].items():
        if method not in report["methods"] or set(queries) != query_ids:
            raise ValueError("Window evidence method or query coverage mismatch")
    if not bundle["methods"]:
        raise ValueError("Window evidence contains no methods")
