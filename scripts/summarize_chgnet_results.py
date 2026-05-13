"""Summarize CHGNet single-point results without cross-composition ranking."""

from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from typing import Any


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


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def successful_energy(row: dict[str, Any]) -> float | None:
    if row.get("status") != "ok" or row.get("initial_energy_per_atom") is None:
        return None
    return float(row["initial_energy_per_atom"])


def build_ranked_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[str(row.get("composition_id", "unknown"))].append(row)

    ranked: list[dict[str, Any]] = []
    for composition_id, group in sorted(grouped.items()):
        sortable = [
            row for row in group
            if successful_energy(row) is not None
        ]
        sortable.sort(key=lambda row: float(row["initial_energy_per_atom"]))
        rank_by_id = {
            row["candidate_id"]: rank
            for rank, row in enumerate(sortable, start=1)
        }
        for row in sorted(group, key=lambda item: str(item["candidate_id"])):
            energy = successful_energy(row)
            ranked.append(
                {
                    "candidate_id": row["candidate_id"],
                    "composition_id": composition_id,
                    "reported_formula": row.get("reported_formula"),
                    "status": row.get("status"),
                    "failure_type": row.get("failure_type"),
                    "initial_energy_per_atom": energy,
                    "within_composition_energy_rank": rank_by_id.get(row["candidate_id"]),
                    "max_force": row.get("max_force"),
                    "mean_force": row.get("mean_force"),
                    "wall_time_s": row.get("wall_time_s"),
                    "structure_path": row.get("structure_path"),
                    "ranking_scope": "within_composition_only",
                }
            )
    return ranked


def build_composition_summary(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        grouped[str(row.get("composition_id", "unknown"))].append(row)

    summaries: list[dict[str, Any]] = []
    for composition_id, group in sorted(grouped.items()):
        successes = [row for row in group if successful_energy(row) is not None]
        energies = [float(row["initial_energy_per_atom"]) for row in successes]
        max_forces = [
            float(row["max_force"]) for row in successes
            if row.get("max_force") is not None
        ]
        summaries.append(
            {
                "composition_id": composition_id,
                "reported_formula": group[0].get("reported_formula"),
                "candidate_count": len(group),
                "success_count": len(successes),
                "failure_count": len(group) - len(successes),
                "energy_per_atom_min": min(energies) if energies else None,
                "energy_per_atom_max": max(energies) if energies else None,
                "energy_per_atom_spread": (max(energies) - min(energies)) if energies else None,
                "max_force_max": max(max_forces) if max_forces else None,
                "ranking_scope": "within_composition_only",
            }
        )
    return summaries


def write_markdown_report(
    *,
    path: Path,
    ranked_rows: list[dict[str, Any]],
    summary_rows: list[dict[str, Any]],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    best_rows = [
        row for row in ranked_rows
        if row["within_composition_energy_rank"] == 1
    ]
    lines = [
        "# CHGNet Single-Point 100 Structures Summary",
        "",
        "This report ranks configurations only within the same composition. It must not be used as a cross-composition stability ranking.",
        "",
        f"- compositions: {len(summary_rows)}",
        f"- candidates: {len(ranked_rows)}",
        f"- successful candidates: {sum(1 for row in ranked_rows if row['status'] == 'ok')}",
        f"- failed candidates: {sum(1 for row in ranked_rows if row['status'] != 'ok')}",
        "",
        "## Best Configuration Per Composition",
        "",
        "| composition_id | candidate_id | formula | energy_per_atom | max_force |",
        "|---|---|---|---:|---:|",
    ]
    for row in best_rows:
        lines.append(
            "| {composition_id} | {candidate_id} | {reported_formula} | {initial_energy_per_atom} | {max_force} |".format(
                **row
            )
        )
    lines.extend(
        [
            "",
            "## Boundary",
            "",
            "- CHGNet single-point energy is used here as a screening signal.",
            "- Do not describe these rows as experimentally validated or synthesis-confirmed.",
            "- Do not compare absolute energies across different compositions without an explicitly validated protocol.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, default=Path("runs/benchmark_100/single_point_100_results.jsonl"))
    parser.add_argument("--ranked-out", type=Path, default=Path("runs/benchmark_100/single_point_100_ranked_within_composition.csv"))
    parser.add_argument("--composition-summary-out", type=Path, default=Path("runs/benchmark_100/single_point_100_composition_summary.csv"))
    parser.add_argument("--report-out", type=Path, default=Path("runs/benchmark_100/single_point_100_summary.md"))
    args = parser.parse_args()

    rows = load_jsonl(args.results)
    ranked_rows = build_ranked_rows(rows)
    summary_rows = build_composition_summary(rows)
    write_csv(
        args.ranked_out,
        ranked_rows,
        [
            "candidate_id",
            "composition_id",
            "reported_formula",
            "status",
            "failure_type",
            "initial_energy_per_atom",
            "within_composition_energy_rank",
            "max_force",
            "mean_force",
            "wall_time_s",
            "structure_path",
            "ranking_scope",
        ],
    )
    write_csv(
        args.composition_summary_out,
        summary_rows,
        [
            "composition_id",
            "reported_formula",
            "candidate_count",
            "success_count",
            "failure_count",
            "energy_per_atom_min",
            "energy_per_atom_max",
            "energy_per_atom_spread",
            "max_force_max",
            "ranking_scope",
        ],
    )
    write_markdown_report(path=args.report_out, ranked_rows=ranked_rows, summary_rows=summary_rows)
    print(f"ranked_rows={len(ranked_rows)}")
    print(f"composition_rows={len(summary_rows)}")
    print(f"ranked={args.ranked_out}")
    print(f"summary={args.composition_summary_out}")
    print(f"report={args.report_out}")


if __name__ == "__main__":
    main()
