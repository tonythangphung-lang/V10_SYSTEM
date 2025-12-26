"""
Phase01 OCR-less Scoring (V1) — Topology-only
- Không OCR, không đọc chữ.
- Chỉ chấm: Hole Punch có "đủ tốt để đi tiếp" hay phải rollback -> route 4V10.

Ngưỡng theo RISK_ENVELOPE_PHASE01_5_HOLE_PUNCH (Minh Trí V3):
- Accept min: d_ratio <= -0.35, d_ink >= +0.25, punched_density <= 0.08
- Rollback hard: d_ratio < -0.55 OR d_ink < +0.15 OR punched_density > 0.10
"""

from __future__ import annotations
import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any, Tuple


@dataclass
class ScoreResult:
    verdict: str  # "PROMISING" | "WEAK" | "ROLLBACK"
    score: float
    d_ratio: float
    d_ink: float
    punched_density: float
    reason: str


def _f(x: Any, default: float = 0.0) -> float:
    try:
        return float(x)
    except Exception:
        return default


def compute_deltas(baseline: Dict[str, Any], punched: Dict[str, Any]) -> Tuple[float, float]:
    """Return (d_ratio, d_ink)."""
    d_ratio = _f(punched.get("grid_ratio")) - _f(baseline.get("grid_ratio"))
    d_ink = _f(punched.get("ink_density")) - _f(baseline.get("ink_density"))
    return d_ratio, d_ink


def score_topology_only(
    baseline: Dict[str, Any],
    punched: Dict[str, Any],
    *,
    # ACCEPT MIN
    T_D_RATIO_MIN: float = -0.35,
    T_D_INK_MIN: float = 0.25,
    T_PUNCHED_MAX: float = 0.08,
    # ROLLBACK HARD
    T_D_RATIO_ROLL: float = -0.55,
    T_D_INK_ROLL: float = 0.15,
    T_PUNCHED_ROLL: float = 0.10,
) -> ScoreResult:
    d_ratio, d_ink = compute_deltas(baseline, punched)
    punched_density = _f(punched.get("punched_density"), default=0.0)

    # Rollback hard rules (không tranh luận)
    if (d_ratio < T_D_RATIO_ROLL) or (d_ink < T_D_INK_ROLL) or (punched_density > T_PUNCHED_ROLL):
        return ScoreResult(
            verdict="ROLLBACK",
            score=0.0,
            d_ratio=d_ratio,
            d_ink=d_ink,
            punched_density=punched_density,
            reason="HARD_ROLLBACK_RULE",
        )

    # Scoring heuristic (để xếp hạng trong gridsearch)
    # Ưu tiên: d_ratio giảm mạnh + d_ink tăng mạnh, nhưng phạt nếu punched_density cao.
    score = (-d_ratio) * 2.0 + (d_ink) * 2.0 - max(0.0, punched_density - 0.05) * 3.0

    # Accept minimum
    if (d_ratio <= T_D_RATIO_MIN) and (d_ink >= T_D_INK_MIN) and (punched_density <= T_PUNCHED_MAX):
        return ScoreResult(
            verdict="PROMISING",
            score=score,
            d_ratio=d_ratio,
            d_ink=d_ink,
            punched_density=punched_density,
            reason="MEET_ACCEPT_MIN",
        )

    return ScoreResult(
        verdict="WEAK",
        score=score,
        d_ratio=d_ratio,
        d_ink=d_ink,
        punched_density=punched_density,
        reason="NOT_MEET_ACCEPT_MIN",
    )


def load_json(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", required=True, help="Baseline metrics json (A).")
    ap.add_argument("--punched", required=True, help="Hole Punch metrics json (B).")
    ap.add_argument("--out", required=False, help="Write result json to this path.")
    args = ap.parse_args()

    baseline = load_json(args.baseline)
    punched = load_json(args.punched)

    # allow nested schema: { "metrics": {...} }
    if "metrics" in baseline and isinstance(baseline["metrics"], dict):
        baseline = baseline["metrics"]
    if "metrics" in punched and isinstance(punched["metrics"], dict):
        punched = punched["metrics"]

    res = score_topology_only(baseline, punched)

    payload = {
        "verdict": res.verdict,
        "score": res.score,
        "d_ratio": res.d_ratio,
        "d_ink": res.d_ink,
        "punched_density": res.punched_density,
        "reason": res.reason,
        "baseline": {
            "ink_density": _f(baseline.get("ink_density")),
            "grid_density": _f(baseline.get("grid_density")),
            "grid_ratio": _f(baseline.get("grid_ratio")),
        },
        "punched": {
            "ink_density": _f(punched.get("ink_density")),
            "grid_density": _f(punched.get("grid_density")),
            "grid_ratio": _f(punched.get("grid_ratio")),
            "punched_density": _f(punched.get("punched_density")),
            "params": punched.get("params", {}),
        },
    }

    print(json.dumps(payload, ensure_ascii=False, indent=2))

    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
        print(f"[OK] wrote: {args.out}")


if __name__ == "__main__":
    main()
