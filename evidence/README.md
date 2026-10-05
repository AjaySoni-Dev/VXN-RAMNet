# Retained execution evidence

- `baseline/`: original 0.3.0 checks before changes. 23 tests passed; Ruff failed; mypy failed with the newly resolved NumPy environment. The original coverage run reached 83.22%, excluding CLI/encoder files; baseline CI did not enforce coverage.
- `verification/`: final local interpreter/check logs, JUnit, full package coverage, environment and package build. Read `checks.json` for exact counts/outcomes.
- `notebook04/`: actual cached fixture evaluation, inherited regression expectations and ten method diagnostics.
- `synthetic/`: actual generated-vector mechanism evaluation; no real camera/user data.

Final package coverage has no package-file omissions, so its percentage is not directly comparable with the narrower original coverage denominator. Workflow configuration is shipped, but no unexecuted hosted CI run is called successful.

Reports include hashes, raw decisions and repeated timings. Repeat counts are timing samples, not additional journeys. Null denotes unavailable/undefined metrics. Benchmark rows do not establish held-out accuracy, mobile speed, safety or user benefit.

Window diagnostics are now consolidated losslessly into [synthetic/window-evidence.json](synthetic/window-evidence.json) (504 records) and [notebook04/window-evidence.json](notebook04/window-evidence.json) (12 records). Each bundle includes a method/query index, every original diagnostic value, and the byte counts/hashes needed to reconstruct the former files exactly. See [storage and verification](../docs/evidence-storage.md). Historical reports retain their original source identities; verify them with `--allow-historical-source` after this source-format change.

[Consolidation verification](consolidation-verification.json) records the byte-for-byte preservation checks, current source identity and local validation results. Earlier verification directories retain the original release's check results.
