import copy
import hashlib

import pytest
from scripts.consolidate_window_evidence import consolidate
from scripts.verify_evidence import verify

from vxn_ramnet.evaluation.evidence import build_window_evidence, record_bytes, validate_window_evidence
from vxn_ramnet.io.atomic import atomic_write_json
from vxn_ramnet.io.checksums import sha256_file


def legacy_run(directory):
    directory.mkdir()
    evidence = {
        "selected_windows": [{"start": 2, "end": 8, "quality": 0.123456789012345}],
        "all_windows": [{"branch_a_score": 0.987654321098765, "extra": None}],
        "graph_degraded": False,
    }
    report = {
        "dataset_id": "example",
        "dataset": {"queries": [{"id": "query-1"}]},
        "methods": {"vxn_default": {"metrics": {"error_count": 0}}},
        "environment": {"source": {"files": {}, "sha256": hashlib.sha256(b"{}").hexdigest()}},
    }
    atomic_write_json(directory / "report.json", report)
    path = directory / "window-evidence/vxn_default/query-1.json"
    atomic_write_json(path, evidence)
    atomic_write_json(
        directory / "checksums.json",
        {p.relative_to(directory).as_posix(): sha256_file(p) for p in directory.rglob("*.json")},
    )
    return report, evidence, path.read_bytes()


def test_consolidation_reconstructs_original_bytes_and_preserves_report(tmp_path):
    directory = tmp_path / "run"
    report, evidence, original = legacy_run(directory)
    report_bytes = (directory / "report.json").read_bytes()
    bundle = consolidate(directory)
    assert bundle["methods"]["vxn_default"]["query-1"] == evidence
    assert record_bytes(bundle["methods"]["vxn_default"]["query-1"]) == original
    assert (directory / "report.json").read_bytes() == report_bytes
    assert not (directory / "window-evidence").exists()
    validate_window_evidence(bundle, report)
    verify(directory, require_current_source=False)
    with pytest.raises(ValueError, match="current runtime source"):
        verify(directory)
    with pytest.raises(FileExistsError):
        consolidate(directory)


def test_consolidation_refuses_corruption_before_removing_originals(tmp_path):
    directory = tmp_path / "run"
    legacy_run(directory)
    path = directory / "window-evidence/vxn_default/query-1.json"
    path.write_text("{}")
    with pytest.raises(ValueError, match="checksum"):
        consolidate(directory)
    assert path.exists()
    assert not (directory / "window-evidence.json").exists()


def test_bundle_detects_changed_values_and_missing_method():
    report = {"dataset_id": "example", "dataset": {"queries": [{"id": "query"}]}, "methods": {"vxn_default": {}}}
    bundle = build_window_evidence("example", {"vxn_default": {"query": {"score": 0.25}}})
    changed = copy.deepcopy(bundle)
    changed["methods"]["vxn_default"]["query"]["score"] = 0.5
    with pytest.raises(ValueError, match="original_files"):
        validate_window_evidence(changed, report)
    with pytest.raises(ValueError, match="method coverage"):
        validate_window_evidence(build_window_evidence("example", {}), report)
    changed = copy.deepcopy(bundle)
    changed["methods"]["vxn_default"]["other"] = changed["methods"]["vxn_default"].pop("query")
    changed = build_window_evidence("example", changed["methods"])
    with pytest.raises(ValueError, match="query coverage"):
        validate_window_evidence(changed, report)
