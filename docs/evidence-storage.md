# Consolidated benchmark evidence

Each benchmark run stores its complete window diagnostics in one `window-evidence.json`, rather than hundreds of method/query files. The saved synthetic run contains 504 records (six methods × 84 queries); notebook04 contains 12 (six methods × two queries). All windows, selected windows, scores, quality values, flags, nulls and other original fields remain intact. This is a lossless storage change, not a new benchmark execution or a summary that discards details.

Start with [benchmark results](benchmark-results.md) or the run's `report.md` for the measured results. Open [synthetic diagnostics](../evidence/synthetic/window-evidence.json) or [notebook04 diagnostics](../evidence/notebook04/window-evidence.json) when you need the underlying windows.

| Bundle field | Meaning |
|---|---|
| `schema_version` | Bundle format version, `1.0.0` |
| `dataset_id` | Matches the saved report |
| `record_count` | Total method/query records |
| `index` | Method names and sorted query IDs for navigation |
| `methods[method][query_id]` | Complete original diagnostic object, with every field and value |
| `original_files` | Original relative filename, byte count and SHA-256 for each diagnostic object |

For example, `methods.vxn_default.synthetic-branch_a-00` holds the former `window-evidence/vxn_default/synthetic-branch_a-00.json`. Methods without window diagnostics remain represented in `report.json` and `decisions.csv`. No classifier or decision policy changed.

`original_files` permits exact recovery of each original JSON file: serialize the diagnostic object with `record_bytes()` in `vxn_ramnet.evaluation.evidence`. The byte count and SHA-256 must match its original entry. Object/array order and numeric precision are preserved. The bundle itself is bound by the run's `checksums.json`.

## Verification and reproduction

The retained reports keep their original source identities, timestamps, environments, measurements and outcomes. Their source hashes differ from the current package because its evidence writer changed. Verify them explicitly as historical runs:

```bash
python scripts/verify_evidence.py evidence/synthetic --allow-historical-source
python scripts/verify_evidence.py evidence/notebook04 --allow-historical-source
```

This checks the recorded source identity for internal consistency, every declared artifact checksum, the bundle's method/query coverage, and every original record's byte count/hash. It does not claim that historical measurements were executed with the new source. CI uses this mode for retained runs and strict source checking for its freshly executed fixture run.

Fresh evaluations automatically produce one bundle and no `window-evidence/` directory. Strict verification remains the default:

```bash
python scripts/verify_evidence.py evidence/reproduced-synthetic
```

For a separate legacy run, first retain a backup, then run:

```bash
python scripts/consolidate_window_evidence.py path/to/legacy-run
```

The migration refuses unexpected files, links, missing records, invalid hashes or non-reconstructible JSON. It checks the written bundle against every original record before replacing the checksum entries and removing the old directory. Other run artifacts remain unchanged. An existing bundle is never overwritten.

Historical audit inventories, verification logs and existing `dist/` archives describe the original release and remain historical records. Build fresh distribution archives from the updated source before releasing a new package.
