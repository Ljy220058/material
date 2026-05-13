"""CHGNet benchmark runner for the rocksalt HEO dry run.

By default this script only validates inputs and writes an execution plan.
Use ``--run-single-point --limit 5`` for the first local smoke run before any
larger benchmark.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import time
from pathlib import Path
from typing import Any


REQUIRED_CANDIDATE_FIELDS = {
    "candidate_id",
    "composition_id",
    "prototype",
    "reported_formula",
    "configuration_index",
    "random_seed",
}


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            missing = REQUIRED_CANDIDATE_FIELDS.difference(row)
            if missing:
                raise ValueError(f"{path}:{line_number} missing fields: {sorted(missing)}")
            rows.append(row)
    return rows


def build_plan(rows: list[dict[str, Any]], relaxation_subset_max: int) -> dict[str, Any]:
    single_point = [row["candidate_id"] for row in rows]
    relaxation = single_point[: min(relaxation_subset_max, len(single_point))]
    structure_ready_count = sum(1 for row in rows if row.get("structure_path"))
    return {
        "stage": "dry_run_plan",
        "single_point_count": len(single_point),
        "structure_ready_count": structure_ready_count,
        "relaxation_subset_count": len(relaxation),
        "single_point_candidate_ids": single_point,
        "relaxation_candidate_ids": relaxation,
        "failure_types": [
            "atom_too_close",
            "volume_outlier",
            "relax_not_converged",
            "structure_collapsed",
            "coordination_changed",
            "io_error",
            "gpu_oom",
            "unknown_error",
        ],
        "notes": "Plan only unless --run-single-point is set. Do not use CHGNet absolute energy for cross-composition ranking.",
    }


def package_versions() -> dict[str, Any]:
    import ase
    import chgnet
    import pymatgen
    import torch

    cuda_available = torch.cuda.is_available()
    return {
        "torch_version": getattr(torch, "__version__", "unknown"),
        "cuda_available": cuda_available,
        "cuda_version": getattr(torch.version, "cuda", None),
        "gpu_name": torch.cuda.get_device_name(0) if cuda_available else "cpu",
        "chgnet_version": getattr(chgnet, "__version__", "unknown"),
        "pymatgen_version": getattr(pymatgen, "__version__", "unknown"),
        "ase_version": getattr(ase, "__version__", "unknown"),
    }


def scalar_or_none(value: Any) -> float | None:
    if value is None:
        return None
    try:
        import numpy as np

        return float(np.asarray(value).reshape(-1)[0])
    except Exception:
        return None


def force_stats(value: Any) -> tuple[float | None, float | None]:
    if value is None:
        return None, None
    import numpy as np

    array = np.asarray(value, dtype=float)
    if array.size == 0:
        return None, None
    norms = np.linalg.norm(array.reshape((-1, 3)), axis=1)
    return float(norms.max()), float(norms.mean())


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = sorted({key for row in rows for key in row})
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def build_single_point_summary(
    *,
    results: list[dict[str, Any]],
    candidate_count: int,
    limit: int,
) -> dict[str, Any]:
    successes = [row for row in results if row["status"] == "ok"]
    failures = [row for row in results if row["status"] != "ok"]
    energies = [
        float(row["initial_energy_per_atom"])
        for row in successes
        if row.get("initial_energy_per_atom") is not None
    ]
    wall_times = [float(row["wall_time_s"]) for row in results]
    mode = "full_single_point" if results and len(results) >= candidate_count else "tiny_single_point"
    summary: dict[str, Any] = {
        "generated_at_utc": dt.datetime.now(dt.UTC).isoformat(),
        "mode": mode,
        "candidate_count": candidate_count,
        "limit": limit,
        "attempted": len(results),
        "success_count": len(successes),
        "failure_count": len(failures),
        "success_rate": round(len(successes) / len(results), 6) if results else None,
        "skipped_due_to_limit": max(candidate_count - len(results), 0),
        "failure_types": sorted({row["failure_type"] for row in failures if row.get("failure_type")}),
        "wall_time_total_s": round(sum(wall_times), 6),
        "wall_time_mean_s": round(sum(wall_times) / len(wall_times), 6) if wall_times else None,
        "energy_per_atom_min": min(energies) if energies else None,
        "energy_per_atom_max": max(energies) if energies else None,
        "notes": "CHGNet single-point screening run only; do not claim experimental discovery or cross-composition stability.",
    }
    if results:
        for key in [
            "torch_version",
            "cuda_available",
            "cuda_version",
            "gpu_name",
            "chgnet_version",
            "pymatgen_version",
            "ase_version",
        ]:
            summary[key] = results[0].get(key)
    return summary


def run_single_points(rows: list[dict[str, Any]], limit: int) -> list[dict[str, Any]]:
    from chgnet.model.model import CHGNet
    from pymatgen.core import Structure

    selected = rows[: min(limit, len(rows))]
    versions = package_versions()
    model = CHGNet.load()
    results: list[dict[str, Any]] = []

    for row in selected:
        started = time.perf_counter()
        result = {
            "candidate_id": row["candidate_id"],
            "composition_id": row.get("composition_id"),
            "reported_formula": row.get("reported_formula"),
            "structure_path": row.get("structure_path"),
            **versions,
        }
        try:
            if not row.get("structure_path"):
                raise FileNotFoundError("missing structure_path")
            try:
                structure = Structure.from_file(str(row["structure_path"]))
            except Exception as exc:  # noqa: BLE001
                raise ValueError(f"structure_parse_error: {exc}") from exc
            try:
                prediction = model.predict_structure(structure)
            except Exception as exc:  # noqa: BLE001
                raise RuntimeError(f"prediction_error: {exc}") from exc
            max_force, mean_force = force_stats(prediction.get("f"))
            result.update(
                {
                    "status": "ok",
                    "failure_type": None,
                    "failure_message": None,
                    "atom_count": len(structure),
                    "initial_energy_per_atom": scalar_or_none(prediction.get("e")),
                    "max_force": max_force,
                    "mean_force": mean_force,
                }
            )
        except Exception as exc:  # noqa: BLE001 - each failed structure needs a typed record.
            message = str(exc)
            if isinstance(exc, FileNotFoundError):
                failure_type = "structure_missing"
            elif message.startswith("structure_parse_error"):
                failure_type = "structure_parse_error"
            elif message.startswith("prediction_error"):
                failure_type = "prediction_error"
            else:
                failure_type = "single_point_error"
            result.update(
                {
                    "status": "failed",
                    "failure_type": failure_type,
                    "failure_message": message,
                    "atom_count": None,
                    "initial_energy_per_atom": None,
                    "max_force": None,
                    "mean_force": None,
                }
            )
        finally:
            result["wall_time_s"] = round(time.perf_counter() - started, 6)
        results.append(result)

    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, default=Path("data/candidates/rocksalt_100_manifest.jsonl"))
    parser.add_argument("--relaxation-subset-max", type=int, default=20)
    parser.add_argument("--plan-out", type=Path, default=Path("runs/benchmark_100/plan.json"))
    parser.add_argument("--run-single-point", action="store_true")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--results-out", type=Path, default=Path("runs/benchmark_100/single_point_results.jsonl"))
    parser.add_argument("--results-csv-out", type=Path, default=Path("runs/benchmark_100/single_point_results.csv"))
    parser.add_argument("--summary-out", type=Path, default=Path("runs/benchmark_100/single_point_summary.json"))
    args = parser.parse_args()

    rows = load_jsonl(args.candidates)
    plan = build_plan(rows, args.relaxation_subset_max)
    args.plan_out.parent.mkdir(parents=True, exist_ok=True)
    args.plan_out.write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"validated_candidates={len(rows)}")
    print(f"plan={args.plan_out}")
    if args.run_single_point:
        if args.limit <= 0:
            raise ValueError("--limit must be positive when --run-single-point is set")
        results = run_single_points(rows, args.limit)
        write_jsonl(args.results_out, results)
        write_csv(args.results_csv_out, results)
        summary = build_single_point_summary(results=results, candidate_count=len(rows), limit=args.limit)
        args.summary_out.parent.mkdir(parents=True, exist_ok=True)
        args.summary_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        failures = [row for row in results if row["status"] != "ok"]
        print(f"single_point_attempted={len(results)}")
        print(f"single_point_failures={len(failures)}")
        print(f"results={args.results_out}")
        print(f"summary={args.summary_out}")


if __name__ == "__main__":
    main()
