# VXN-RAMNet 0.4.0

**VisionX Routine Adaptive Memory Network** is an implemented offline visual route-memory research core. One structured teaching journey becomes a memory of common path, junction, Branch A, backtrack and Branch B. Completed query videos receive a known branch, uncertainty or unknown-route result.

**For SIH judges:** [presentation claim register](docs/claim-evidence-matrix.md) → [shared implementation](src/vxn_ramnet/recognition.py) → [tests](tests/) → [executed numeric evidence](evidence/README.md) → [reproduction guide](docs/reproduction.md).

## Current scope

| Layer | What exists | Evidence boundary |
|---|---|---|
| VXN-RAMNet in this repository | Local Python video pipeline, frozen EfficientNetB0 adapter, constrained component memory, multi-window branch evidence, CLI, local Streamlit UI, validated artifacts and executable evaluation | Implemented and software-tested; experimental route heuristics and uncalibrated thresholds |
| Current VisionX hardware/app test | The supplied presentation reports Pi Zero 2 W + camera + VL53L0X → Pi hotspot → Java/XML Android → YOLOv8s → TTS/headphones, tested by the team for up to approximately one hour | Team-reported current object-detection test; Pi/app source, device/session and resource logs were not supplied here |
| VisionX route integration | VXN on Android is in progress according to the presentation | Causal live route inference, physical turn timing, validated mobile parity, IMU fusion and full route/proximity/fault policy remain unvalidated |

Branch A/B identify exploration order. They do not establish physical left/right or route guidance. The core uses no GPS input or installed route markers, but prior enrollment is required. It is a fixed one-junction/two-branch experiment, not an arbitrary graph planner or a certified mobility aid.

## Reproduce the cached core first

Use Python 3.11 or 3.12, from this repository root:

```bash
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements/core-dev.lock
python -m pip install --no-deps -e .
python -m pytest -m "not vision" --cov=vxn_ramnet
vxn-ramnet evaluate --manifest benchmarks/manifests/notebook04.json --output evidence/reproduced-notebook04 --repeats 5 --warmups 1
```

This needs no TensorFlow, raw videos, model download, phone or wearable. Use a fresh output directory. The complete commands for vector stress cases, optional real encoder/UI and your own completed videos are in [reproduction.md](docs/reproduction.md).

## Executed evidence and its limits

- [Historical cached fixture](evidence/notebook04/report.md): 270 enrollment descriptors, two 120-descriptor queries, 1,280 dimensions. Expected event indices 60 / 134 / 193 and historical branch labels come from the supplied regression file. Original video/session/weight provenance and independent annotations are incomplete.
- [Generated vector stress cases](evidence/synthetic/report.md): 84 simulated queries covering known, unknown and ambiguous vectors, 64 dimensions. These test mechanisms rather than physical camera-route generalization.
- [Verification record](evidence/verification/checks.json): actual test, coverage, lint, format, typing, dependency and package-build results. No CI-hosted success is claimed merely because a workflow is configured.

The evaluator runs eleven methods: VXN default, reference window recomputation, disjoint best-window, legacy overlap/best, original-only, no temporal prior, fixed-A, global centroid, last-frame nearest neighbor, mean nearest neighbor and DTW suffix. Reports include explicit denominators, accepted errors with coverage, known macro F1 counting abstentions, unknown ranking/false acceptance where defined, event errors and raw repeated timings. Null denotes undefined or unavailable evidence.

These results are diagnostics, not a representative held-out accuracy study or proof of superiority. Capture, decoding, EfficientNet inference, Android, Wi-Fi and speech are excluded from cached-classifier timings. The measured host is recorded; desktop/emulated x64 timings do not transfer to mobile. See [results](docs/benchmark-results.md) and [evaluation methodology](docs/evaluation-plan.md).

## Architecture

```mermaid
flowchart LR
  V[Completed learning video] --> F[Validate and sample]
  F --> E[Frozen EfficientNetB0 descriptors]
  E --> L[Constrained revisit and turnaround inference]
  L --> M[Five-component route memory]
  Q[Completed query video] --> QE[Original and flipped descriptors]
  QE --> R[Window-to-component evidence]
  M --> R
  R --> D[Known / Uncertain / Unknown]
  D --> A[Versioned reports and evidence]
```

[Current core architecture](docs/architecture/current-camera-baseline.md) explains the actual equations and modules. [VisionX system boundaries](docs/architecture/target-visionx-system.md) and the [supplied architecture SVG](assets/presentation/VisionX_02_System_Architecture.svg) distinguish the team-reported detection path from offline route research and future integration.

## Engineering changes

- Shared pure learning/recognition API is used by both pipeline and evaluator.
- Benchmark window diagnostics use one lossless, indexed JSON file per run instead of hundreds of query files; see [evidence storage and verification](docs/evidence-storage.md).
- Configurations, descriptors, JSON/NPZ, memory dimensions/labels and paired checksums are validated; bad data fails explicitly.
- Resume binds source, input/model/dependency identity and meaningful configuration. Changed or corrupt evidence cannot silently authorize cache reuse; recomputation invalidates downstream stages.
- Sampling retains source indices and nominal times, uses a strict saved-frame ratio, and validates inputs/model before managed replacement.
- Actual loaded encoder weights are hashed. Keras ImageNet/local-weight preprocessing parity is protected by a real inference test.
- Core dependencies and optional vision/UI dependencies have separate exact locks. CI enforces coverage, lint, formatting, typing, evaluation integrity and package builds.

The local UI is isolated research software, not an authenticated hosted service. The website is a separate static Vercel package; this Python package does not run on Vercel.

## Scientific and operational limitations

Temporal priors and fixed query windows assume a constrained journey. Flipping can lose directional evidence. Full self-similarity remains quadratic. BACKTRACK is stored but excluded from query scoring. A low-quality inferred graph withholds acceptance, but that engineering guard is not calibrated safety confidence.

No representative physical route dataset, calibrated probability, causal decision-delay result, mobile route runtime, general graph navigation, live left/right instruction, collision avoidance, user trial, validated price or environmental benefit is supplied. No source code or performance from external research is silently attributed to VisionX.

Historical notebooks preserve experimental evolution and have no saved outputs. Notebook 2 re-tests newly inserted frames and demonstrates memorization mechanics, not independent generalization. The original research/images/PPT remain labeled source material; current status and execution evidence take precedence.

## Project identity and license

VisionX · Team Synexis CU-UP · SIH26215 · Team ID 190125, as supplied in the presentation. Release prepared on 1 October 2026 (IST), using the supplied 30 September presentation account. MIT software license retained. Cite the exact release/source SHA and dataset/configuration through [CITATION.cff](CITATION.cff). The [upstream repository](https://github.com/AjaySoniDev/VXN-RAMNet) is not automatically changed by this ZIP delivery.
