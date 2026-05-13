"""Short CHGNet relaxation runner for the rocksalt HEO benchmark.

The default limit is intentionally small. Run the 20-structure subset only
with an explicit ``--limit 20`` after the smoke run is stable.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import time
from pathlib import Path
from typing import Any


REQUIRED_SUBSET_FIELDS = {
    "candidate_id",
    "composition_id",
    "reported_formula",
    "structure_path",
}


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            line = line.strip()
            if not line:
                continue
            row = json.loads(line)
            missing = REQUIRED_SUBSET_FIELDS.difference(row)
            if missing:
                raise ValueError(f"{path}:{line_number} missing fields: {sorted(missing)}")
            rows.append(row)
    return rows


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


def scalar_or_none(value: Any) -> float | None:
    if value in (None, ""):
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


def utc_now() -> str:
    return dt.datetime.now(dt.UTC).isoformat()


def classify_exception(exc: Exception) -> str:
    message = str(exc).lower()
    if isinstance(exc, FileNotFoundError):
        return "structure_missing"
    if "parse" in message or "cif" in message:
        return "structure_parse_error"
    if "out of memory" in message or "cuda" in message and "memory" in message:
        return "gpu_oom"
    if "write" in message or "permission" in message:
        return "io_error"
    return "relaxation_error"


def classify_relaxed_structure(
    *,
    initial_atom_count: int,
    final_atom_count: int,
    volume_change_ratio: float | None,
    final_max_force: float | None,
    fmax: float,
) -> tuple[str, str | None, bool]:
    if final_atom_count != initial_atom_count:
        return "failed", "atom_count_changed", False
    if volume_change_ratio is not None and volume_change_ratio <= -0.5:
        return "failed", "structure_collapsed", False
    if volume_change_ratio is not None and abs(volume_change_ratio) > 0.3:
        return "failed", "volume_outlier", False
    converged = bool(final_max_force is not None and final_max_force <= fmax)
    if not converged:
        return "failed", "relax_not_converged", False
    return "ok", None, True


def build_base_result(row: dict[str, Any], versions: dict[str, Any], args: argparse.Namespace) -> dict[str, Any]:
    return {
        "candidate_id": row.get("candidate_id"),
        "composition_id": row.get("composition_id"),
        "reported_formula": row.get("reported_formula"),
        "structure_path": row.get("structure_path"),
        "relaxation_subset_rank": scalar_or_none(row.get("relaxation_subset_rank")),
        "within_composition_energy_rank": scalar_or_none(row.get("within_composition_energy_rank")),
        "selection_boundary": row.get("selection_boundary"),
        "initial_energy_per_atom": scalar_or_none(row.get("initial_energy_per_atom")),
        "initial_max_force": scalar_or_none(row.get("max_force")),
        "initial_mean_force": scalar_or_none(row.get("mean_force")),
        "max_steps": args.max_steps,
        "fmax": args.fmax,
        "relax_cell": args.relax_cell,
        "optimizer_name": args.optimizer,
        "started_at_utc": utc_now(),
        "notes": "Short CHGNet relaxation sanity check only; no cross-composition absolute-energy ranking.",
        **versions,
    }


def run_relaxations(rows: list[dict[str, Any]], args: argparse.Namespace) -> list[dict[str, Any]]:
    from chgnet.model.dynamics import StructOptimizer
    from pymatgen.core import Structure
    from pymatgen.io.cif import CifWriter

    selected = rows[: min(args.limit, len(rows))]
    versions = package_versions()
    optimizer = StructOptimizer(optimizer_class=args.optimizer, use_device=args.device)
    results: list[dict[str, Any]] = []

    args.relaxed_structure_dir.mkdir(parents=True, exist_ok=True)

    for row in selected:
        started = time.perf_counter()
        result = build_base_result(row, versions, args)
        try:
            structure_path = Path(str(row.get("structure_path", "")))
            if not structure_path.exists():
                raise FileNotFoundError(f"missing structure_path: {structure_path}")
            try:
                initial_structure = Structure.from_file(str(structure_path))
            except Exception as exc:  # noqa: BLE001
                raise ValueError(f"structure_parse_error: {exc}") from exc

            relaxed = optimizer.relax(
                initial_structure,
                fmax=args.fmax,
                steps=args.max_steps,
                relax_cell=args.relax_cell,
                verbose=args.verbose,
            )
            final_structure = relaxed["final_structure"]
            trajectory = relaxed.get("trajectory")

            energies = list(getattr(trajectory, "energies", []) or [])
            forces = list(getattr(trajectory, "forces", []) or [])
            n_steps = len(trajectory) if trajectory is not None else len(energies)
            initial_atom_count = len(initial_structure)
            final_atom_count = len(final_structure)
            initial_volume = float(initial_structure.volume)
            final_volume = float(final_structure.volume)
            volume_change_ratio = (
                (final_volume - initial_volume) / initial_volume if initial_volume else None
            )
            traj_initial_max_force, traj_initial_mean_force = force_stats(forces[0] if forces else None)
            final_max_force, final_mean_force = force_stats(forces[-1] if forces else None)

            initial_total_energy = scalar_or_none(energies[0] if energies else None)
            relaxed_total_energy = scalar_or_none(energies[-1] if energies else None)
            relaxed_energy_per_atom = (
                relaxed_total_energy / final_atom_count
                if relaxed_total_energy is not None and final_atom_count
                else None
            )
            initial_energy_per_atom_from_traj = (
                initial_total_energy / initial_atom_count
                if initial_total_energy is not None and initial_atom_count
                else None
            )
            energy_delta_per_atom = (
                relaxed_energy_per_atom - initial_energy_per_atom_from_traj
                if relaxed_energy_per_atom is not None and initial_energy_per_atom_from_traj is not None
                else None
            )

            status, failure_type, converged = classify_relaxed_structure(
                initial_atom_count=initial_atom_count,
                final_atom_count=final_atom_count,
                volume_change_ratio=volume_change_ratio,
                final_max_force=final_max_force,
                fmax=args.fmax,
            )
            relaxed_structure_path = args.relaxed_structure_dir / f"{row['candidate_id']}_relaxed.cif"
            CifWriter(final_structure).write_file(str(relaxed_structure_path))

            result.update(
                {
                    "status": status,
                    "failure_type": failure_type,
                    "failure_message": None if status == "ok" else failure_type,
                    "initial_atom_count": initial_atom_count,
                    "final_atom_count": final_atom_count,
                    "initial_volume": initial_volume,
                    "final_volume": final_volume,
                    "volume_change_ratio": volume_change_ratio,
                    "initial_energy_per_atom_from_traj": initial_energy_per_atom_from_traj,
                    "relaxed_energy_per_atom": relaxed_energy_per_atom,
                    "energy_delta_per_atom": energy_delta_per_atom,
                    "energy_drop_per_atom": -energy_delta_per_atom if energy_delta_per_atom is not None else None,
                    "trajectory_initial_max_force": traj_initial_max_force,
                    "trajectory_initial_mean_force": traj_initial_mean_force,
                    "final_max_force": final_max_force,
                    "final_mean_force": final_mean_force,
                    "n_steps": n_steps,
                    "converged": converged,
                    "relaxed_structure_path": str(relaxed_structure_path),
                }
            )
        except Exception as exc:  # noqa: BLE001 - each failed structure needs a typed record.
            failure_type = classify_exception(exc)
            result.update(
                {
                    "status": "failed",
                    "failure_type": failure_type,
                    "failure_message": str(exc),
                    "initial_atom_count": None,
                    "final_atom_count": None,
                    "initial_volume": None,
                    "final_volume": None,
                    "volume_change_ratio": None,
                    "initial_energy_per_atom_from_traj": None,
                    "relaxed_energy_per_atom": None,
                    "energy_delta_per_atom": None,
                    "energy_drop_per_atom": None,
                    "trajectory_initial_max_force": None,
                    "trajectory_initial_mean_force": None,
                    "final_max_force": None,
                    "final_mean_force": None,
                    "n_steps": None,
                    "converged": False,
                    "relaxed_structure_path": None,
                }
            )
        finally:
            result["finished_at_utc"] = utc_now()
            result["wall_time_s"] = round(time.perf_counter() - started, 6)
        results.append(result)

    return results


def build_summary(results: list[dict[str, Any]], rows: list[dict[str, Any]], args: argparse.Namespace) -> dict[str, Any]:
    successes = [row for row in results if row.get("status") == "ok"]
    failures = [row for row in results if row.get("status") != "ok"]
    wall_times = [float(row["wall_time_s"]) for row in results if row.get("wall_time_s") is not None]
    summary: dict[str, Any] = {
        "generated_at_utc": utc_now(),
        "mode": "short_relaxation_subset",
        "subset_input": str(args.subset),
        "subset_count": len(rows),
        "limit": args.limit,
        "attempted": len(results),
        "success_count": len(successes),
        "failure_count": len(failures),
        "success_rate": round(len(successes) / len(results), 6) if results else None,
        "skipped_due_to_limit": max(len(rows) - len(results), 0),
        "failure_types": sorted({row["failure_type"] for row in failures if row.get("failure_type")}),
        "wall_time_total_s": round(sum(wall_times), 6),
        "wall_time_mean_s": round(sum(wall_times) / len(wall_times), 6) if wall_times else None,
        "fmax": args.fmax,
        "max_steps": args.max_steps,
        "relax_cell": args.relax_cell,
        "optimizer_name": args.optimizer,
        "selection_boundary": "balanced_by_composition; no_cross_composition_energy_ranking",
        "notes": "Short relaxation sanity check only. Do not claim experimental discovery or cross-composition stability.",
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subset", type=Path, default=Path("runs/benchmark_100/relaxation_subset_20.jsonl"))
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--max-steps", type=int, default=50)
    parser.add_argument("--fmax", type=float, default=0.1)
    parser.add_argument("--relax-cell", action="store_true")
    parser.add_argument("--optimizer", default="FIRE")
    parser.add_argument("--device", default=None)
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--results-out", type=Path, default=Path("runs/benchmark_100/relaxation_results.jsonl"))
    parser.add_argument("--results-csv-out", type=Path, default=Path("runs/benchmark_100/relaxation_results.csv"))
    parser.add_argument("--summary-out", type=Path, default=Path("runs/benchmark_100/relaxation_summary.json"))
    parser.add_argument(
        "--relaxed-structure-dir",
        type=Path,
        default=Path("runs/benchmark_100/relaxed_structures"),
    )
    args = parser.parse_args()

    if args.limit <= 0:
        raise ValueError("--limit must be positive")
    if args.max_steps <= 0:
        raise ValueError("--max-steps must be positive")
    if args.fmax <= 0:
        raise ValueError("--fmax must be positive")

    rows = load_jsonl(args.subset)
    results = run_relaxations(rows, args)
    write_jsonl(args.results_out, results)
    write_csv(args.results_csv_out, results)
    summary = build_summary(results, rows, args)
    args.summary_out.parent.mkdir(parents=True, exist_ok=True)
    args.summary_out.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"relaxation_attempted={len(results)}")
    print(f"relaxation_failures={summary['failure_count']}")
    print(f"results={args.results_out}")
    print(f"summary={args.summary_out}")


if __name__ == "__main__":
    main()
