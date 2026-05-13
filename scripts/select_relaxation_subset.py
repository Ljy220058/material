"""Select a bounded short-relaxation subset from CHGNet screening results.

Default policy: select the best single-point configuration within each
composition family. This keeps the subset balanced and avoids cross-composition
absolute-energy ranking.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any


def load_csv(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({field: row.get(field) for field in fieldnames})


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def select_best_within_each_composition(rows: list[dict[str, Any]], max_structures: int) -> list[dict[str, Any]]:
    eligible = [
        row for row in rows
        if row.get("status") == "ok" and str(row.get("within_composition_energy_rank")) == "1"
    ]
    eligible.sort(key=lambda row: str(row["composition_id"]))
    selected = eligible[:max_structures]
    for index, row in enumerate(selected, start=1):
        row["relaxation_subset_rank"] = index
        row["relaxation_selection_policy"] = "best_single_point_within_each_composition"
        row["selection_boundary"] = "balanced_by_composition; no_cross_composition_energy_ranking"
    return selected


def build_summary(selected: list[dict[str, Any]], total_ranked_rows: int, max_structures: int) -> dict[str, Any]:
    return {
        "selection_policy": "best_single_point_within_each_composition",
        "selection_boundary": "balanced_by_composition; no_cross_composition_energy_ranking",
        "ranked_input_rows": total_ranked_rows,
        "max_structures": max_structures,
        "selected_count": len(selected),
        "composition_count": len({row["composition_id"] for row in selected}),
        "notes": "Prepared for short CHGNet relaxation only. Selection does not imply experimental synthesizability.",
        "candidate_ids": [row["candidate_id"] for row in selected],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ranked", type=Path, default=Path("runs/benchmark_100/single_point_100_ranked_within_composition.csv"))
    parser.add_argument("--max-structures", type=int, default=20)
    parser.add_argument("--csv-out", type=Path, default=Path("runs/benchmark_100/relaxation_subset_20.csv"))
    parser.add_argument("--jsonl-out", type=Path, default=Path("runs/benchmark_100/relaxation_subset_20.jsonl"))
    parser.add_argument("--summary-out", type=Path, default=Path("runs/benchmark_100/relaxation_subset_20_summary.json"))
    args = parser.parse_args()

    rows = load_csv(args.ranked)
    selected = select_best_within_each_composition(rows, args.max_structures)
    fieldnames = [
        "relaxation_subset_rank",
        "candidate_id",
        "composition_id",
        "reported_formula",
        "initial_energy_per_atom",
        "within_composition_energy_rank",
        "max_force",
        "mean_force",
        "structure_path",
        "relaxation_selection_policy",
        "selection_boundary",
    ]
    write_csv(args.csv_out, selected, fieldnames)
    write_jsonl(args.jsonl_out, selected)
    summary = build_summary(selected, total_ranked_rows=len(rows), max_structures=args.max_structures)
    args.summary_out.parent.mkdir(parents=True, exist_ok=True)
    args.summary_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
