import argparse
import csv
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from datetime import datetime

JSON_RE = re.compile(r"\{.*\}", re.DOTALL)


def run_cmd(cmd: list[str]) -> tuple[int, str, str]:
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def extract_last_json(stdout: str) -> dict:
    """
    phase01_5_hole_punch.py prints a JSON block to stdout.
    We grab the last {...} block.
    """
    matches = JSON_RE.findall(stdout)
    if not matches:
        raise ValueError("No JSON object found in stdout.")
    return json.loads(matches[-1])


def load_json(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_mkdir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def score_candidate(delta_grid_ratio: float, delta_ink_density: float, delta_grid_density: float) -> float:
    """
    Heuristic score:
    - prefer grid_ratio decreases a lot (negative delta)
    - prefer ink_density increases (positive)
    - penalize grid_density increasing (positive)
    """
    return (-delta_grid_ratio) * 3.0 + (delta_ink_density) * 2.0 - (max(0.0, delta_grid_density)) * 1.0


def verdict(delta_grid_ratio: float, delta_ink_density: float) -> str:
    """
    Conservative: we only call PROMISING when grid_ratio drops enough AND ink doesn't drop.
    Tune thresholds later with real OCR outcome.
    """
    if delta_grid_ratio <= -0.15 and delta_ink_density >= -0.01:
        return "PROMISING"
    if delta_grid_ratio <= -0.08 and delta_ink_density >= 0.00:
        return "MAYBE"
    return "UNKNOWN"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--image", required=True, help="Path to input image")
    ap.add_argument("--out", required=True, help="Output folder (will contain json/csv)")
    ap.add_argument("--steps", default="5,7,9,11,13,15,17", help="Comma-separated odd steps")
    ap.add_argument("--holes", default="1,2,3", help="Comma-separated hole radii")
    ap.add_argument("--topk", type=int, default=10, help="Print top K candidates")
    args = ap.parse_args()

    img = Path(args.image)
    out_dir = Path(args.out)
    safe_mkdir(out_dir)

    # A) baseline metrics from Signal Gate
    signal_json = out_dir / "A_signal_metrics.json"
    code, so, se = run_cmd([
        sys.executable, "phase01_signal_gate.py",
        "--image", str(img),
        "--out_metrics", str(signal_json),
    ])
    if code != 0:
        raise RuntimeError(f"Signal gate failed.\nSTDOUT:\n{so}\nSTDERR:\n{se}")

    A = load_json(signal_json)
    A_metrics = A.get("metrics", {})

    steps = [int(x.strip()) for x in args.steps.split(",") if x.strip()]
    holes = [int(x.strip()) for x in args.holes.split(",") if x.strip()]

    results = []
    debug_root = out_dir / "_debug_hole_punch_grid"
    safe_mkdir(debug_root)

    for step in steps:
        for hole in holes:
            tag = f"step{step}_hole{hole}"
            hp_out = debug_root / tag
            safe_mkdir(hp_out)

            # B) run hole punch with params (requires phase01_5_hole_punch.py to support --step/--hole)
            cmd = [
                sys.executable, "phase01_5_hole_punch.py",
                "--image", str(img),
                "--out", str(hp_out),
                "--step", str(step),
                "--hole", str(hole),
            ]
            code, so, se = run_cmd(cmd)
            if code != 0:
                results.append({
                    "tag": tag,
                    "step": step,
                    "hole": hole,
                    "error": True,
                    "stderr": se.strip()[:500],
                })
                continue

            try:
                B_metrics = extract_last_json(so)
            except Exception as e:
                results.append({
                    "tag": tag,
                    "step": step,
                    "hole": hole,
                    "error": True,
                    "stderr": f"Could not parse JSON from stdout: {e}",
                })
                continue

            # Compute deltas vs A (baseline)
            A_ink = float(A_metrics.get("ink_density", 0.0))
            A_grid = float(A_metrics.get("grid_density", 0.0))
            A_ratio = float(A_metrics.get("grid_ratio", 0.0))

            B_ink = float(B_metrics.get("ink_density", 0.0))
            B_grid = float(B_metrics.get("grid_density", 0.0))
            B_ratio = float(B_metrics.get("grid_ratio", 0.0))

            d_ratio = B_ratio - A_ratio
            d_grid = B_grid - A_grid
            d_ink = B_ink - A_ink

            v = verdict(d_ratio, d_ink)
            s = score_candidate(d_ratio, d_ink, d_grid)

            results.append({
                "tag": tag,
                "step": step,
                "hole": hole,
                "error": False,
                "A_ink_density": A_ink,
                "A_grid_density": A_grid,
                "A_grid_ratio": A_ratio,
                "B_ink_density": B_ink,
                "B_grid_density": B_grid,
                "B_grid_ratio": B_ratio,
                "delta_grid_ratio": d_ratio,
                "delta_grid_density": d_grid,
                "delta_ink_density": d_ink,
                "punched_density": float(B_metrics.get("punched_density", 0.0)),
                "verdict": v,
                "score": s,
                "debug_dir": str(hp_out),
            })

    # sort best first
    results_ok = [r for r in results if not r.get("error")]
    results_ok.sort(key=lambda r: r.get("score", -1e9), reverse=True)

    # Write JSON
    out_json = out_dir / "gridsearch_results.json"
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump({
            "image": str(img),
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "A_signal_metrics_path": str(signal_json),
            "params": {"steps": steps, "holes": holes},
            "results": results,
            "top": results_ok[: args.topk],
        }, f, ensure_ascii=False, indent=2)

    # Write CSV (only ok rows)
    out_csv = out_dir / "gridsearch_results.csv"
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=[
            "tag", "step", "hole",
            "A_grid_ratio", "B_grid_ratio", "delta_grid_ratio",
            "A_ink_density", "B_ink_density", "delta_ink_density",
            "A_grid_density", "B_grid_density", "delta_grid_density",
            "punched_density", "verdict", "score", "debug_dir"
        ])
        w.writeheader()
        for r in results_ok:
            w.writerow({k: r.get(k) for k in w.fieldnames})

    print(f"[OK] wrote: {out_json}")
    print(f"[OK] wrote: {out_csv}")
    print(f"[INFO] baseline A metrics: {A_metrics}")

    print("\n=== TOP CANDIDATES ===")
    for r in results_ok[: args.topk]:
        print(f"{r['tag']}: verdict={r['verdict']} score={r['score']:.4f} "
              f"d_ratio={r['delta_grid_ratio']:.4f} d_ink={r['delta_ink_density']:.4f} d_grid={r['delta_grid_density']:.4f}")


if __name__ == "__main__":
    main()
