# main_debug_batch_ocr_conf_v3_FIXED.py
from __future__ import annotations

import importlib.util
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

# ---------- utils ----------
def safe_float(x, default=0.0) -> float:
    try:
        return float(x)
    except Exception:
        return default

def pick_text(result: Dict[str, Any]) -> str:
    # accept several possible keys
    for k in ("text", "text_norm", "text_preview", "raw_text"):
        v = result.get(k)
        if isinstance(v, str) and v.strip():
            return v
    return ""

def count_math_tokens(text: str) -> Tuple[int, int, int]:
    # digits count: count of digit characters
    digits = sum(ch.isdigit() for ch in text)
    # operators: + - * / x × :
    ops = len(re.findall(r"[+\-*/x×:]", text))
    # equals count
    eq = text.count("=")
    return digits, ops, eq

def math_score(conf: float, digits: int, ops: int, eq: int) -> float:
    # simple heuristic score
    return conf * 5.0 + digits * 1.0 + ops * 1.5 + eq * 1.2

def decide_likely_phase1(conf: float, symbols_ok: bool, digits: int, ops: int, eq: int, score: float) -> Tuple[str, List[str]]:
    reasons = []
    if not symbols_ok:
        reasons.append("SYM_FAIL")
    if conf < 0.15:
        reasons.append("CONF_LOW")
    if digits < 3:
        reasons.append("DIGITS_TOO_FEW")
    if (ops + eq) < 2:
        reasons.append("OPS_EQ_TOO_FEW")
    if score < 6.0:
        reasons.append("MATH_SCORE_LOW")

    # Candidate rule (thầy có thể chỉnh sau):
    # - symbols_ok True
    # - conf >= 0.15
    # - digits >= 3
    # - (ops+eq) >= 2
    # - score >= 6
    if (symbols_ok and conf >= 0.15 and digits >= 3 and (ops + eq) >= 2 and score >= 6.0):
        return "LIKELY_PHASE1", reasons
    return "LIKELY_4V10", reasons

# ---------- dynamic loader (FIXED) ----------
def load_run_ocr_from_file(py_file: Path) -> Callable[..., Dict[str, Any]]:
    """
    Load run_ocr() from a .py file safely.
    Critical FIX: register module into sys.modules BEFORE exec_module()
    so @dataclass and other introspection can resolve module dict.
    """
    py_file = Path(py_file).resolve()
    mod_name = f"_dyn_{py_file.stem}"

    spec = importlib.util.spec_from_file_location(mod_name, str(py_file))
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load spec for {py_file}")

    module = importlib.util.module_from_spec(spec)

    # ---- THE FIX ----
    sys.modules[mod_name] = module

    spec.loader.exec_module(module)  # type: ignore

    run_ocr = getattr(module, "run_ocr", None)
    if not callable(run_ocr):
        raise RuntimeError(f"No callable run_ocr() in {py_file}")
    return run_ocr

# ---------- main ----------
def main():
    PHASE_DIR = Path(__file__).resolve().parent
    ROOT_V10_SYSTEM = PHASE_DIR.parents[1]
    SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
    OUT_DIR = PHASE_DIR / "output"
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    print("[DEBUG] PHASE_DIR =", PHASE_DIR)
    print("[DEBUG] ROOT_V10_SYSTEM =", ROOT_V10_SYSTEM)
    print("[DEBUG] SAMPLE_DIR =", SAMPLE_DIR, "exists=", SAMPLE_DIR.exists())
    print("[DEBUG] OUT_DIR =", OUT_DIR)

    # find engines
    math_engines = sorted(PHASE_DIR.glob("ocr_engine_tesseract_math_v*.py"))
    print("[DEBUG] found tesseract_math engines =", [p.name for p in math_engines])

    # always available (if present)
    gridkill_py = PHASE_DIR / "ocr_engine_gridkill_v1_1.py"
    if not gridkill_py.exists():
        print("[WARN] Missing ocr_engine_gridkill_v1_1.py. Gridkill will be skipped.")
        run_gridkill = None
    else:
        run_gridkill = load_run_ocr_from_file(gridkill_py)

    if len(math_engines) == 0:
        print("[WARN] No ocr_engine_tesseract_math_v*.py found. Will run only gridkill.")
        run_math = None
        best_math_path = None
    else:
        # choose latest by filename sort (v5, v6,...)
        best_math_path = math_engines[-1]
        run_math = load_run_ocr_from_file(best_math_path)

    # targets: IMG_001..IMG_016 auto
    targets = sorted(SAMPLE_DIR.glob("IMG_*.jpg"))
    print("[DEBUG] targets =", len(targets))

    rows = []
    for img_path in targets:
        name = img_path.name

        best = {
            "engine": None,
            "conf": 0.0,
            "symbols_ok": False,
            "digits": 0,
            "ops": 0,
            "eq": 0,
            "score": 0.0,
            "reasons": [],
        }

        def eval_engine(engine_name: str, run_ocr_fn):
            nonlocal best
            try:
                r = run_ocr_fn(str(img_path))
                conf = safe_float(r.get("confidence", 0.0))
                symbols_ok = bool(r.get("symbols_ok", False))
                text = pick_text(r)
                digits, ops, eq = count_math_tokens(text)
                score = math_score(conf, digits, ops, eq)
                if score > best["score"]:
                    best.update({
                        "engine": engine_name,
                        "conf": conf,
                        "symbols_ok": symbols_ok,
                        "digits": digits,
                        "ops": ops,
                        "eq": eq,
                        "score": score,
                    })
            except Exception as e:
                # keep running other engines
                print(f"[WARN] {name}: engine={engine_name} crashed: {e}")

        if run_gridkill is not None:
            eval_engine("ocr_engine_gridkill_v1_1", run_gridkill)

        if run_math is not None and best_math_path is not None:
            eval_engine(best_math_path.name.replace(".py", ""), run_math)

        decision, reasons = decide_likely_phase1(
            best["conf"], best["symbols_ok"], best["digits"], best["ops"], best["eq"], best["score"]
        )
        best["reasons"] = reasons

        print(
            f"{name}: BEST={best['engine']} conf={best['conf']:.3f} "
            f"digits={best['digits']} ops={best['ops']} eq={best['eq']} score={best['score']:.1f} "
            f"=> {decision} {reasons}"
        )

        rows.append({
            "image": name,
            "best_engine": best["engine"],
            "conf": best["conf"],
            "symbols_ok": best["symbols_ok"],
            "digits": best["digits"],
            "ops": best["ops"],
            "eq": best["eq"],
            "score": best["score"],
            "decision": decision,
            "reasons": reasons,
        })

    out_json = OUT_DIR / "batch_ocr_conf_v3_FIXED.json"
    out_json.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[DONE] wrote:", out_json)

if __name__ == "__main__":
    main()
