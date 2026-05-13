"""Generate a dry-run list of rocksalt HEO candidate compositions.

This script intentionally avoids structure relaxation. It prepares a small,
auditable candidate manifest for the 100-structure benchmark.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import random
from pathlib import Path


DEFAULT_ELEMENTS = ["Mg", "Co", "Ni", "Cu", "Zn", "Mn", "Fe"]


def normalized_equal_fractions(elements: list[str]) -> dict[str, float]:
    value = round(1.0 / len(elements), 6)
    fractions = {element: value for element in elements}
    # Keep exact sum close to 1 by adjusting the last value.
    last = elements[-1]
    fractions[last] = round(1.0 - sum(fractions[e] for e in elements[:-1]), 6)
    return fractions


def composition_string(fractions: dict[str, float]) -> str:
    return "".join(f"{element}{fraction:g}" for element, fraction in fractions.items()) + "O"


def generate_candidates(
    *,
    elements: list[str],
    target_structures: int,
    configurations_per_composition: int,
    seed: int,
) -> list[dict[str, object]]:
    rng = random.Random(seed)
    element_sets = list(itertools.combinations(elements, 5))
    rng.shuffle(element_sets)

    rows: list[dict[str, object]] = []
    composition_index = 0
    for element_set in itertools.cycle(element_sets):
        composition_index += 1
        fractions = normalized_equal_fractions(list(element_set))
        formula = composition_string(fractions)
        for config_index in range(1, configurations_per_composition + 1):
            if len(rows) >= target_structures:
                return rows
            rows.append(
                {
                    "candidate_id": f"RS-DRY-{len(rows) + 1:04d}",
                    "composition_id": f"COMP-{composition_index:04d}",
                    "prototype": "rocksalt",
                    "anion": "O",
                    "cation_elements": list(element_set),
                    "mole_fractions": fractions,
                    "reported_formula": formula,
                    "configuration_index": config_index,
                    "configuration_method": "random_cation_sublattice_placeholder",
                    "random_seed": rng.randint(1, 2_147_483_647),
                    "charge_neutrality_status": "not_evaluated",
                    "oxygen_vacancy_flag": False,
                    "mixed_valence_flag": False,
                    "structure_path": None,
                    "notes": "Manifest only; actual structure generation requires pymatgen/ASE in M5 runner.",
                }
            )
    return rows


def write_jsonl(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "candidate_id",
        "composition_id",
        "prototype",
        "anion",
        "cation_elements",
        "mole_fractions",
        "reported_formula",
        "configuration_index",
        "configuration_method",
        "random_seed",
        "charge_neutrality_status",
        "oxygen_vacancy_flag",
        "mixed_valence_flag",
        "structure_path",
        "notes",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            flattened = dict(row)
            flattened["cation_elements"] = ";".join(row["cation_elements"])  # type: ignore[index]
            flattened["mole_fractions"] = json.dumps(row["mole_fractions"], sort_keys=True)  # type: ignore[arg-type]
            writer.writerow(flattened)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target-structures", type=int, default=100)
    parser.add_argument("--configurations-per-composition", type=int, default=5)
    parser.add_argument("--seed", type=int, default=20260512)
    parser.add_argument("--jsonl-out", type=Path, default=Path("data/candidates/rocksalt_100_manifest.jsonl"))
    parser.add_argument("--csv-out", type=Path, default=Path("data/candidates/rocksalt_100_manifest.csv"))
    args = parser.parse_args()

    rows = generate_candidates(
        elements=DEFAULT_ELEMENTS,
        target_structures=args.target_structures,
        configurations_per_composition=args.configurations_per_composition,
        seed=args.seed,
    )
    write_jsonl(args.jsonl_out, rows)
    write_csv(args.csv_out, rows)
    print(f"generated_candidates={len(rows)}")
    print(f"jsonl={args.jsonl_out}")
    print(f"csv={args.csv_out}")


if __name__ == "__main__":
    main()
