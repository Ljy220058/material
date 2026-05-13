"""Plot diagnostics for CHGNet single-point benchmark results.

The figures focus on screening behavior and runtime characteristics. They do
not rank compositions across different chemical systems.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            if "candidate_id" not in row:
                raise ValueError(f"{path}:{line_number} missing candidate_id")
            rows.append(row)
    return rows


def load_csv(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def float_or_none(value: Any) -> float | None:
    if value in (None, "", "null"):
        return None
    return float(value)


def setup_figure(title: str, xlabel: str, ylabel: str):
    fig, ax = plt.subplots(figsize=(10, 6), dpi=160)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(alpha=0.25)
    return fig, ax


def save_histogram(values: list[float], *, title: str, xlabel: str, path: Path, bins: int = 20) -> None:
    fig, ax = setup_figure(title, xlabel, "Count")
    ax.hist(values, bins=bins, color="#4472c4", edgecolor="white", linewidth=0.5)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def save_scatter(x: list[float], y: list[float], *, title: str, xlabel: str, ylabel: str, path: Path) -> None:
    fig, ax = setup_figure(title, xlabel, ylabel)
    ax.scatter(x, y, s=18, alpha=0.7, color="#c44e52")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def save_bar(labels: list[str], values: list[float], *, title: str, xlabel: str, ylabel: str, path: Path) -> None:
    fig, ax = setup_figure(title, xlabel, ylabel)
    positions = list(range(len(labels)))
    ax.bar(positions, values, color="#70ad47")
    ax.set_xticks(positions)
    ax.set_xticklabels(labels, rotation=90, fontsize=7)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def build_report(
    *,
    results: list[dict[str, Any]],
    composition_rows: list[dict[str, Any]],
    output_dir: Path,
) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    successes = [row for row in results if row.get("status") == "ok"]
    energies = [float(row["initial_energy_per_atom"]) for row in successes if row.get("initial_energy_per_atom") is not None]
    max_forces = [float(row["max_force"]) for row in successes if row.get("max_force") is not None]
    mean_forces = [float(row["mean_force"]) for row in successes if row.get("mean_force") is not None]
    wall_times = [float(row["wall_time_s"]) for row in results if row.get("wall_time_s") is not None]

    save_histogram(energies, title="CHGNet Single-Point Energy Distribution", xlabel="Energy per atom", path=output_dir / "energy_hist.png")
    save_histogram(max_forces, title="CHGNet Max-Force Distribution", xlabel="Max force", path=output_dir / "max_force_hist.png")
    save_histogram(mean_forces, title="CHGNet Mean-Force Distribution", xlabel="Mean force", path=output_dir / "mean_force_hist.png")
    save_histogram(wall_times, title="CHGNet Wall-Time Distribution", xlabel="Wall time (s)", path=output_dir / "wall_time_hist.png")
    if energies and max_forces:
        save_scatter(energies, max_forces, title="Energy vs Max Force", xlabel="Energy per atom", ylabel="Max force", path=output_dir / "energy_vs_max_force.png")

    spread_rows = sorted(
        composition_rows,
        key=lambda row: float(row["energy_per_atom_spread"]) if row.get("energy_per_atom_spread") not in (None, "") else 0.0,
        reverse=True,
    )
    spread_labels = [str(row["composition_id"]) for row in spread_rows]
    spread_values = [float_or_none(row["energy_per_atom_spread"]) or 0.0 for row in spread_rows]
    save_bar(
        spread_labels,
        spread_values,
        title="Within-Composition Energy Spread",
        xlabel="Composition ID",
        ylabel="Energy spread",
        path=output_dir / "composition_energy_spread.png",
    )

    report = {
        "candidate_count": len(results),
        "success_count": len(successes),
        "failure_count": len(results) - len(successes),
        "energy_min": min(energies) if energies else None,
        "energy_max": max(energies) if energies else None,
        "max_force_max": max(max_forces) if max_forces else None,
        "mean_force_max": max(mean_forces) if mean_forces else None,
        "wall_time_total_s": round(sum(wall_times), 6) if wall_times else None,
        "composition_count": len(composition_rows),
        "notes": "Diagnostic plots only. Ranking is restricted to the same composition family.",
        "figures": [
            "energy_hist.png",
            "max_force_hist.png",
            "mean_force_hist.png",
            "wall_time_hist.png",
            "energy_vs_max_force.png",
            "composition_energy_spread.png",
        ],
    }
    (output_dir / "diagnostics_report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, default=Path("runs/benchmark_100/single_point_100_results.jsonl"))
    parser.add_argument("--composition-summary", type=Path, default=Path("runs/benchmark_100/single_point_100_composition_summary.csv"))
    parser.add_argument("--output-dir", type=Path, default=Path("runs/benchmark_100/diagnostics"))
    args = parser.parse_args()

    results = load_jsonl(args.results)
    composition_rows = load_csv(args.composition_summary)
    report = build_report(results=results, composition_rows=composition_rows, output_dir=args.output_dir)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
