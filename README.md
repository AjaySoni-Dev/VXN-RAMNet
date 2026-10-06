<h1 align="center">VXN-RAMNet</h1>

<p align="center">
  <strong>VisionX Routine Adaptive Memory Network</strong><br>
  An offline camera-based visual route-memory research core for a constrained backtracking and branch-recognition experiment.
</p>

<p align="center">
  <img alt="Status" src="https://img.shields.io/badge/status-research%20prototype-blue">
  <img alt="Version" src="https://img.shields.io/badge/version-0.4.0-purple">
  <img alt="Python" src="https://img.shields.io/badge/python-3.11%20%7C%203.12-green">
  <img alt="Vision" src="https://img.shields.io/badge/vision-OpenCV%20%2B%20EfficientNet-orange">
  <img alt="Coverage" src="https://img.shields.io/badge/coverage%20gate-80%25-success">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-lightgrey">
</p>

<p align="center">
  <a href="#overview">Overview</a> ·
  <a href="#what-this-repo-contains">Contents</a> ·
  <a href="#features">Features</a> ·
  <a href="#architecture">Architecture</a> ·
  <a href="#evaluation">Evaluation</a> ·
  <a href="#reproduction">Reproduction</a>
</p>

---

## Overview

**VXN-RAMNet** is the implemented offline research core behind the VisionX route-memory concept.

A structured teaching journey is converted into a compact visual memory containing the common path, junction, first branch, turnaround/backtrack region, and second branch. A completed query video is then compared against that memory and can produce:

- a known branch result;
- an uncertainty/abstention result; or
- an unknown-route result.

The key boundary is important:

> VXN-RAMNet is a constrained visual route-memory experiment, not an arbitrary route planner and not a certified mobility aid.

It uses no GPS input or installed route markers, but prior route enrollment is required.

---

## What This Repo Contains

| Area | What is included |
|---|---|
| Core package | Installable Python package under `src/vxn_ramnet`. |
| Video processing | Input validation, frame sampling, descriptor generation, and artifact handling. |
| Visual encoder path | Optional TensorFlow/EfficientNet route plus cached/vector evaluation paths. |
| Route-memory model | Structured components for common path, junction, branches, turnaround, and backtracking experiment logic. |
| Recognition | Multi-window comparison, original/flipped evidence, branch scoring, uncertainty, and unknown-route handling. |
| CLI | `vxn-ramnet` command-line entrypoint. |
| Streamlit UI | Optional local user interface for research/demo workflows. |
| Schemas/config | Pydantic/JSON-schema-backed contracts and configuration validation. |
| Artifacts | Checksums, manifests, resumable outputs, reports, and evidence records. |
| Evaluation | Multiple baseline/comparison methods, explicit denominators, error/coverage metrics, timing, and stress cases. |
| Tests/CI | Unit, integration, regression, typing, linting, package build, and coverage gate configuration. |
| Documentation | Current architecture, target VisionX boundaries, reproduction, benchmark methodology, evidence-storage, and claim traceability. |

---

## Features

| Area | Current Implementation |
|---|---|
| Offline route memory | Build and query a learned visual route representation from completed videos. |
| Deterministic sampling | Frame selection preserves source indices and nominal timing information. |
| Descriptor pipeline | Visual descriptors can be generated with the optional frozen EfficientNet path or loaded from validated artifacts. |
| Structured memory | The route is represented as constrained components rather than one undifferentiated embedding pool. |
| Multi-window recognition | Query evidence is compared across windows/components instead of relying only on a global centroid. |
| Flip-aware evidence | Original and horizontally flipped query descriptors are supported in the recognition path. |
| Abstention | The system can return uncertain/unknown rather than forcing a branch label. |
| Artifact validation | Configs, descriptors, dimensions, labels, JSON/NPZ pairing, and checksums are validated. |
| Resume integrity | Cache reuse is bound to source/input/model/dependency/config identity so stale or corrupt evidence cannot silently authorize reuse. |
| Encoder provenance | Loaded encoder weights can be hashed and parity checked. |
| Evaluation baselines | Reference recomputation, disjoint windows, legacy variants, centroid, nearest-neighbor, DTW-style comparisons, and fixed-label baselines are included. |
| Reproducible evidence | Reports include denominators, coverage, accepted-error metrics, known-class macro F1, unknown rejection metrics where defined, event error, and repeated timings. |

---

## User / Research Flow

### Enrollment

```text
Completed teaching video
  ↓
Validate input
  ↓
Sample frames deterministically
  ↓
Generate / load visual descriptors
  ↓
Infer constrained revisit / turnaround structure
  ↓
Build versioned route memory
```

### Recognition

```text
Completed query video
  ↓
Validate + sample
  ↓
Generate original / flipped descriptors
  ↓
Compute window-to-component evidence
  ↓
Aggregate branch evidence
  ↓
Known / uncertain / unknown
  ↓
Write versioned report + diagnostics
```

---

## Architecture

```mermaid
flowchart LR
  V["Completed learning video"] --> F["Validate + sample"]
  F --> E["Frozen EfficientNetB0 descriptors"]
  E --> L["Constrained revisit / turnaround inference"]
  L --> M["Five-component route memory"]

  Q["Completed query video"] --> QE["Original + flipped descriptors"]
  QE --> R["Window-to-component evidence"]
  M --> R

  R --> D["Known / Uncertain / Unknown"]
  D --> A["Versioned reports + evidence"]
```

The package deliberately separates:

- **software correctness** of the pipeline and artifact contracts;
- **experimental route heuristics**;
- **scientific validity** of the route-recognition method;
- **future VisionX wearable integration**.

---

## Current Scope

| Layer | Status | Boundary |
|---|---|---|
| Offline Python video pipeline | Implemented | Works on completed video / descriptor inputs. |
| Constrained route-memory model | Implemented research logic | Fixed experiment structure; not arbitrary graph navigation. |
| Uncertainty/abstention | Implemented experimental logic | Thresholds are not calibrated safety probabilities. |
| CLI / optional Streamlit | Implemented | Local research/demo interfaces. |
| Cached/vector evaluation | Implemented | Diagnostic/reproducibility evidence. |
| Real encoder path | Optional implementation | Requires compatible TensorFlow environment. |
| Live mobile route guidance | Not established | Outside current validated core. |
| IMU / ultrasonic sensor fusion | Proposed target | Not part of the implemented baseline. |
| Certified assistive navigation | Not claimed | Requires extensive safety/field validation. |

---

## Evaluation

The evaluator compares multiple methods rather than reporting one isolated score.

Representative method families include:

- VXN default;
- reference window recomputation;
- disjoint best-window;
- legacy overlap/best;
- original-only;
- no temporal prior;
- fixed-label baselines;
- global centroid;
- last-frame nearest neighbor;
- mean nearest neighbor;
- DTW-style suffix comparison.

Reports are designed to include:

- explicit denominators;
- accepted error conditioned on coverage;
- known-class macro F1 with abstentions accounted for;
- unknown ranking / false acceptance where defined;
- event-location errors;
- repeated timing measurements;
- `null` when a metric is undefined or unsupported.

### Scientific Boundary

These results are **diagnostic research evidence**, not proof of representative held-out navigation accuracy.

A stronger scientific validation would require:

- independent routes/sessions;
- leakage-controlled train/validation/test separation;
- independent event/junction annotations;
- calibration/abstention analysis;
- false-guidance analysis;
- device-level latency;
- environmental diversity;
- field trials.

---

## Structure

```text
VXN-RAMNet/
├── src/
│   └── vxn_ramnet/
│       ├── schemas/
│       └── ...
├── tests/
├── benchmarks/
│   └── manifests/
├── evidence/
├── docs/
│   ├── architecture/
│   ├── reproduction.md
│   ├── benchmark-results.md
│   ├── evaluation-plan.md
│   └── evidence-storage.md
├── requirements/
├── pyproject.toml
├── README.md
└── LICENSE
```

---

## Reproduction

Python 3.11 or 3.12:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements/core-dev.lock
python -m pip install --no-deps -e .
```

Run the cached core test/evaluation path:

```bash
python -m pytest -m "not vision" --cov=vxn_ramnet

vxn-ramnet evaluate \
  --manifest benchmarks/manifests/notebook04.json \
  --output evidence/reproduced-notebook04 \
  --repeats 5 \
  --warmups 1
```

This cached path does not require TensorFlow, raw videos, model downloads, a phone, or wearable hardware.

---

## Development Quality Gates

The package configuration defines:

- Python 3.11/3.12 support;
- `pytest`;
- branch coverage;
- **80% coverage gate**;
- `ruff`;
- `mypy`;
- package build metadata;
- optional `vision`, `ui`, `research`, and `dev` dependency groups.

A configured test/CI suite demonstrates software-engineering discipline. It does not automatically prove the research method is scientifically valid.

---

## VisionX Relationship

VXN-RAMNet is one component in the broader VisionX concept.

The current research core does **not** itself implement:

- full wearable sensor fusion;
- complete Android/mobile inference parity;
- physical turn-by-turn guidance;
- TTS/bone-conduction control policy;
- validated IMU/ToF fusion;
- arbitrary indoor/outdoor graph navigation;
- safety-certified assistive behavior.

Those belong to the target VisionX system and should remain explicitly separated from this repository’s implemented evidence.

---

## Important Notes

- Branch A/B identify experimental branch order; they do not inherently mean “left” or “right.”
- Enrollment is required before recognition.
- “No GPS input” does not mean “no prior route knowledge.”
- Desktop/cache timings do not transfer directly to mobile/wearable latency.
- Synthetic/vector stress cases test mechanism behavior, not camera-route generalization.
- Strong code quality is not the same as strong model validity.

---

## License

Released under the **MIT License**. See `LICENSE` for details.
