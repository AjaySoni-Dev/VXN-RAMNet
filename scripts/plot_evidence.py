"""Optional static figures from executed reports, never from invented outcomes.

Install matplotlib (or the research extra), then run:
    python scripts/plot_evidence.py evidence/notebook04
"""

from __future__ import annotations

import argparse
import csv
import json
from importlib.metadata import version
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from vxn_ramnet.io.atomic import atomic_write_json
from vxn_ramnet.io.checksums import sha256_file
from vxn_ramnet.io.npz import load_npz


def plot(directory: Path) -> None:
    report = json.loads((directory / "report.json").read_text(encoding="utf-8"))
    output = directory / "figures"
    output.mkdir(exist_ok=True)
    names = list(report["methods"])
    medians = [report["methods"][name]["classification_timing"]["median_ms"] for name in names]
    fig, ax = plt.subplots(figsize=(9, 5.5), layout="constrained")
    ax.barh(names, medians, color="#205b91")
    ax.set_xscale("log")
    ax.set_xlabel("Cached classifier median milliseconds (log scale)")
    ax.set_title(f"{report['dataset_id']}: measured local runtime")
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.2)
    fig.text(
        0.5,
        -0.015,
        "Diagnostic data only. Excludes video/encoder/mobile/transport/speech. Repeats are not new journeys.",
        ha="center",
        fontsize=8,
    )
    fig.savefig(output / "classifier-runtime.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    with (directory / "threshold-sweep.csv").open(encoding="utf-8", newline="") as handle:
        rows = [r for r in csv.DictReader(handle) if r["method"] == "vxn_default" and r["selective_risk"]]
    fig, ax = plt.subplots(figsize=(7.5, 4.5), layout="constrained")
    ax.scatter([float(r["coverage"]) for r in rows], [float(r["selective_risk"]) for r in rows], color="#205b91", s=35)
    ax.set(
        xlabel="Coverage: accepted / declared journeys",
        ylabel="Selective risk: incorrect / accepted",
        xlim=(-0.02, 1.02),
        ylim=(-0.02, 1.02),
        title=f"{report['dataset_id']}: threshold diagnostics",
    )
    ax.grid(alpha=0.2)
    fig.text(
        0.5,
        -0.015,
        "Each point is a fixed score/gap threshold pair. No field confidence interval or calibration claim.",
        ha="center",
        fontsize=8,
    )
    fig.savefig(output / "coverage-risk.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    matrix = load_npz(directory / "memory/default/self-similarity.npz", {"self_similarity"})["self_similarity"]
    fig, ax = plt.subplots(figsize=(7, 5.5), layout="constrained")
    im = ax.imshow(matrix, origin="lower", cmap="viridis", vmin=-1, vmax=1, interpolation="nearest")
    ax.set(
        xlabel="Sampled enrollment index",
        ylabel="Sampled enrollment index",
        title=f"{report['dataset_id']}: enrollment similarity",
    )
    fig.colorbar(im, ax=ax, label="Flip-aware similarity, diagonal suppressed")
    fig.text(
        0.5,
        -0.015,
        "Visual/vector regression diagnostic. Indices are not physical time or independently annotated events.",
        ha="center",
        fontsize=8,
    )
    fig.savefig(output / "enrollment-similarity.png", dpi=160, bbox_inches="tight")
    plt.close(fig)
    atomic_write_json(
        output / "provenance.json",
        {
            "matplotlib": version("matplotlib"),
            "report_sha256": sha256_file(directory / "report.json"),
            "plot_script_sha256": sha256_file(Path(__file__)),
            "scope": report["purpose"],
        },
    )
    atomic_write_json(
        directory / "checksums.json",
        {
            p.relative_to(directory).as_posix(): sha256_file(p)
            for p in sorted(directory.rglob("*"))
            if p.is_file() and p != directory / "checksums.json"
        },
    )
    print(f"Generated three data-grounded figures for {report['dataset_id']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    plot(parser.parse_args().directory)
