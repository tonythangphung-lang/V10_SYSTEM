# phase01_ocrless_score_v1.py
import argparse, json, os
from typing import Any, Dict

def _load_json(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def _pick_metrics(d: Dict[str, Any]) -> Dict[str, float]:
    """
    Accepts multiple formats:
    1) {"metrics": {"ink_density":..., "grid_density":..., "grid_ratio":...}}
    2) {"baseline_metrics": {...}} or {"post_metrics": {...}}
    3) {"ink_density":..., "grid_density":..., "grid_ratio":..., "punched_density":...}
    """
    if "metrics" in d and isinstance(d["metrics"], dict):
        m = d["metrics"]
        return {
            "ink_density": float(m.get("ink_density", 0.0)),
            "grid_density": float(m.get("grid_density", 0.0)),
            "grid_ratio": float(m.get("grid_ratio", 0.0)),
            "punched_density": float(m.get("punched_density", 0.0)),
        }

    # schema style
    if "baseline_metrics" in d and isinstance(d["baseline_metrics"], dict):
        m = d["baseline_metrics"]
        return {
            "ink_density": float(m.get("ink_density", 0.0)),
            "grid_density": float(m.get("grid_density", 0.0)),
            "grid_ratio": float(m.get("grid_ratio", 0.0)),
            "punched_density": float(m.get("punched_density", 0.0)),
        }

    # raw
    return {
        "ink_density": float(d.get("ink_density", 0.0)),
        "grid_density": float(d.get("grid_density", 0.0)),
        "grid_ratio": float(d.get("grid_ratio", 0.0)),
        "punched_density": float(d.get("punched_density", 0.0)),
    }

def _safe_nonzero_check(name: str, m: Dict[str, float]) -> str:
    # If everything is zero => almost certainly wrong file or wrong keys.
    if (m["ink_density"] == 0.0 and m["grid_density"] == 0.0 and m["grid_ratio"] == 0.0):
        return f"{name}_ALL_ZERO"
    return ""

def score_ocrless(baseline: Dict[str, float], punched: Dict[str, float]) -> Dict[str, Any]:
    d_ratio = punched["grid_ratio"] - baseline["grid_ratio"]
    d_ink  = punched["ink_density"] - baseline["ink_density"]
    pden   = punched.get("punched_density", 0.0)

    # Thresholds from Minh Trí V3 risk envelope
    # Accept-min
    ok_d_ratio = (d_ratio <= -0.35)
    ok_d_ink   = (d_ink  >= 0.25)
    ok_pden    = (pden  <= 0.08)

    # Hard rollback
    hard_rb = (d_ratio < -0.55) or (d_ink < 0.15) or (pden > 0.10)

    if hard_rb:
        verdict = "ROLLBACK"
        reason = "HARD_ROLLBACK_RULE"
        score = 0.0
    else:
        # soft scoring (only a router signal)
        score = 0.0
        if ok_d_ratio: score += 1.0
        if ok_d_ink:   score += 1.0
        if ok_pden:    score += 1.0

        if score >= 2.5:
            verdict = "PROMISING"
            reason = "MEETS_2_OF_3_STRONG"
        elif score >= 2.0:
            verdict = "MAYBE"
            reason = "MEETS_2_OF_3"
        else:
            verdict = "UNKNOWN"
            reason = "NOT_ENOUGH_SIGNAL"

    return {
        "verdict": verdict,
        "score": score,
        "d_ratio": d_ratio,
        "d_ink": d_ink,
        "punched_density": pden,
        "reason": reason,
        "baseline": baseline,
        "punched": punched,
        "routing": {
            "recommended_path": (
                "OCR_AFTER_HOLE_PUNCH" if verdict in ("PROMISING", "MAYBE") else "ROUTE_4V10"
            ),
            "confidence": float(score / 3.0)
        }
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", required=True, help="signal gate output json (baseline metrics)")
    ap.add_argument("--punched", required=True, help="hole punch metrics json (post metrics)")
    ap.add_argument("--out", required=True, help="write score json")
    args = ap.parse_args()

    base_j = _load_json(args.baseline)
    punch_j = _load_json(args.punched)

    base_m = _pick_metrics(base_j)
    punch_m = _pick_metrics(punch_j)

    err1 = _safe_nonzero_check("BASELINE", base_m)
    err2 = _safe_nonzero_check("PUNCHED", punch_m)
    if err1 or err2:
        out = {
            "verdict": "ERROR_INPUT",
            "reason": "BAD_METRICS_JSON_OR_KEYS",
            "errors": [e for e in (err1, err2) if e],
            "hint": [
                "Check that --punched points to the hole-punch metrics.json (not a folder).",
                "Ensure metrics.json includes ink_density/grid_density/grid_ratio.",
                "If hole_punch writes schema-style json, scorer supports baseline_metrics/post_metrics too."
            ],
            "baseline": base_m,
            "punched": punch_m
        }
    else:
        out = score_ocrless(base_m, punch_m)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"[OK] wrote: {args.out}")
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
