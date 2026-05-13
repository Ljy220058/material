"""Build rocksalt HEO structure files from a candidate manifest.

The script keeps the benchmark small and auditable: it starts from the dry-run
manifest, expands a rocksalt conventional cell to a supercell, randomly assigns
cation sites according to the requested mole fractions, and writes validation
records beside the generated CIF/JSON files.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
from pathlib import Path
from typing import Any

from pymatgen.core import Lattice, Structure


BASE_CATION_COORDS = [
    [0.0, 0.0, 0.0],
    [0.0, 0.5, 0.5],
    [0.5, 0.0, 0.5],
    [0.5, 0.5, 0.0],
]
BASE_OXYGEN_COORDS = [
    [0.5, 0.5, 0.5],
    [0.5, 0.0, 0.0],
    [0.0, 0.5, 0.0],
    [0.0, 0.0, 0.5],
]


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


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def flatten_for_csv(value: Any) -> Any:
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return value


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = sorted({key for row in rows for key in row})
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: flatten_for_csv(row.get(key)) for key in fieldnames})


def cation_counts_from_fractions(
    fractions: dict[str, float],
    total_sites: int,
    rng: random.Random,
) -> dict[str, int]:
    raw = {element: float(fraction) * total_sites for element, fraction in fractions.items()}
    counts = {element: math.floor(value) for element, value in raw.items()}
    remaining = total_sites - sum(counts.values())
    tie_breakers = {element: rng.random() for element in fractions}
    ranked = sorted(
        fractions,
        key=lambda element: (-(raw[element] - counts[element]), tie_breakers[element]),
    )
    for element in ranked[:remaining]:
        counts[element] += 1
    return counts


def build_rocksalt_structure(
    *,
    mole_fractions: dict[str, float],
    random_seed: int,
    supercell: tuple[int, int, int],
    lattice_a: float,
) -> tuple[Structure, dict[str, int], dict[str, float], list[dict[str, Any]]]:
    species = ["Mg"] * len(BASE_CATION_COORDS) + ["O"] * len(BASE_OXYGEN_COORDS)
    coords = BASE_CATION_COORDS + BASE_OXYGEN_COORDS
    structure = Structure(Lattice.cubic(lattice_a), species, coords)
    structure.make_supercell(supercell)

    cation_indices = [
        index for index, site in enumerate(structure) if site.specie.symbol != "O"
    ]
    rng = random.Random(random_seed)
    counts = cation_counts_from_fractions(mole_fractions, len(cation_indices), rng)
    assignments = [
        element for element, count in counts.items() for _ in range(count)
    ]
    rng.shuffle(assignments)
    site_assignments: list[dict[str, Any]] = []
    for index, element in zip(cation_indices, assignments):
        structure.replace(index, element)
        site_assignments.append(
            {
                "site_index": index,
                "species": element,
                "frac_coords": [round(float(value), 8) for value in structure[index].frac_coords],
            }
        )

    actual_fractions = {
        element: round(count / len(cation_indices), 6)
        for element, count in sorted(counts.items())
    }
    return structure, counts, actual_fractions, site_assignments


def validate_structure(
    *,
    structure: Structure,
    target_fractions: dict[str, float],
    actual_fractions: dict[str, float],
    min_distance_threshold: float,
) -> dict[str, Any]:
    atom_count = len(structure)
    oxygen_count = sum(1 for site in structure if site.specie.symbol == "O")
    cation_count = atom_count - oxygen_count
    distances = structure.distance_matrix
    min_distance = min(
        distances[i][j]
        for i in range(atom_count)
        for j in range(i + 1, atom_count)
    )
    max_fraction_abs_error = max(
        abs(actual_fractions[element] - float(target_fractions[element]))
        for element in target_fractions
    )
    status = "ok"
    failure_type = None
    if cation_count != oxygen_count:
        status = "failed"
        failure_type = "cation_oxygen_count_mismatch"
    elif min_distance < min_distance_threshold:
        status = "failed"
        failure_type = "atom_too_close"
    return {
        "atom_count": atom_count,
        "cation_site_count": cation_count,
        "oxygen_site_count": oxygen_count,
        "min_interatomic_distance_a": round(float(min_distance), 6),
        "max_fraction_abs_error": round(float(max_fraction_abs_error), 6),
        "validation_status": status,
        "failure_type": failure_type,
    }


def process_candidates(
    *,
    rows: list[dict[str, Any]],
    structure_dir: Path,
    supercell: tuple[int, int, int],
    lattice_a: float,
    min_distance_threshold: float,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    structure_dir.mkdir(parents=True, exist_ok=True)
    updated_rows: list[dict[str, Any]] = []
    validation_rows: list[dict[str, Any]] = []

    for row in rows:
        candidate_id = str(row["candidate_id"])
        structure, counts, actual_fractions, site_assignments = build_rocksalt_structure(
            mole_fractions=row["mole_fractions"],
            random_seed=int(row["random_seed"]),
            supercell=supercell,
            lattice_a=lattice_a,
        )
        validation = validate_structure(
            structure=structure,
            target_fractions=row["mole_fractions"],
            actual_fractions=actual_fractions,
            min_distance_threshold=min_distance_threshold,
        )

        cif_path = structure_dir / f"{candidate_id}.cif"
        json_path = structure_dir / f"{candidate_id}.json"
        assignment_path = structure_dir / f"{candidate_id}.assignment.json"
        structure.to(filename=str(cif_path))
        json_path.write_text(
            json.dumps(structure.as_dict(), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        assignment_path.write_text(
            json.dumps(
                {
                    "candidate_id": candidate_id,
                    "random_seed": int(row["random_seed"]),
                    "supercell_matrix": list(supercell),
                    "cation_counts": counts,
                    "site_species_assignment": site_assignments,
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )

        updated = dict(row)
        updated.update(
            {
                "configuration_method": "random_cation_sublattice_supercell",
                "structure_path": str(cif_path),
                "structure_format": "cif",
                "structure_json_path": str(json_path),
                "site_assignment_path": str(assignment_path),
                "supercell_matrix": list(supercell),
                "supercell_atoms": len(structure),
                "lattice_parameter_a": lattice_a,
                "cation_counts": counts,
                "actual_mole_fractions": actual_fractions,
                "notes": "Generated rocksalt supercell for CHGNet single-point screening; not experimentally validated.",
                **validation,
                "structure_validation_status": validation["validation_status"],
            }
        )
        validation_row = {
            "candidate_id": candidate_id,
            "structure_path": str(cif_path),
            "structure_json_path": str(json_path),
            "site_assignment_path": str(assignment_path),
            "target_mole_fractions": row["mole_fractions"],
            "actual_mole_fractions": actual_fractions,
            "cation_counts": counts,
            "supercell_matrix": list(supercell),
            "supercell_atoms": len(structure),
            "lattice_parameter_a": lattice_a,
            **validation,
        }
        updated_rows.append(updated)
        validation_rows.append(validation_row)

    return updated_rows, validation_rows


def parse_supercell(value: str) -> tuple[int, int, int]:
    parts = [int(part.strip()) for part in value.split(",")]
    if len(parts) != 3 or any(part <= 0 for part in parts):
        raise argparse.ArgumentTypeError("--supercell must look like 2,2,2")
    return (parts[0], parts[1], parts[2])


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/candidates/rocksalt_100_manifest.jsonl"))
    parser.add_argument("--structure-dir", type=Path, default=Path("data/structures/rocksalt_100"))
    parser.add_argument("--jsonl-out", type=Path, default=Path("data/candidates/rocksalt_100_structures_manifest.jsonl"))
    parser.add_argument("--csv-out", type=Path, default=Path("data/candidates/rocksalt_100_structures_manifest.csv"))
    parser.add_argument("--validation-jsonl-out", type=Path, default=Path("data/structures/rocksalt_100/validation.jsonl"))
    parser.add_argument("--validation-csv-out", type=Path, default=Path("data/structures/rocksalt_100/validation.csv"))
    parser.add_argument("--supercell", type=parse_supercell, default=(2, 2, 5))
    parser.add_argument("--lattice-a", type=float, default=4.25)
    parser.add_argument("--min-distance-threshold", type=float, default=1.6)
    args = parser.parse_args()

    rows = load_jsonl(args.candidates)
    updated_rows, validation_rows = process_candidates(
        rows=rows,
        structure_dir=args.structure_dir,
        supercell=args.supercell,
        lattice_a=args.lattice_a,
        min_distance_threshold=args.min_distance_threshold,
    )
    write_jsonl(args.jsonl_out, updated_rows)
    write_csv(args.csv_out, updated_rows)
    write_jsonl(args.validation_jsonl_out, validation_rows)
    write_csv(args.validation_csv_out, validation_rows)

    failures = [row for row in validation_rows if row["validation_status"] != "ok"]
    print(f"generated_structures={len(updated_rows)}")
    print(f"validation_failures={len(failures)}")
    print(f"jsonl={args.jsonl_out}")
    print(f"validation={args.validation_jsonl_out}")


if __name__ == "__main__":
    main()
