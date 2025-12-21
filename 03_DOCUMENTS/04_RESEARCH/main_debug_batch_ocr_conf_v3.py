from __future__ import annotations
from pathlib import Path
import json, re, importlib.util

# -----------------------------
# Paths
# -----------------------------
PHASE_DIR = Path(__file__).resolve().parent
ROOT_V10_SYSTEM = PHASE_DIR.parents[1]          # D:\V10_SYSTEM
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = PHASE_DIR / "output"
OUT_DIR.mkdir(exist_ok=True)

# -----------------------------
# Dynamic loader: load module from .py file path
# -----------------------------
def load_run_ocr_from_file(py_path: Path):
    mod_name = f"_dyn_{py_path.stem}"
    spec = importlib.util.spec_from_file_location(mod_name, str(py_path))
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load spec for: {py_path}")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)  # type: ignore
    if not hasattr(m, "run_ocr"):
        raise AttributeError(f"{py_path.name} has no run_ocr()")
    return getattr(m, "run_ocr")

def pick_best_tesseract_math_engine():
    # find highest vN available in current folder
    cands = sorted(PHASE_DIR.glob("ocr_engine_tesseract_math_v*.py"))
    best = None
    best_v = -1
    for p in cands:
        m = re.search(r"_v(\d+)\.py$", p.name)
        if not m:
            continue
        v = int(m.group(1))
        if v > best_v:
            best_v = v
            best = p
    return best, best_v, cands

def list_images(d: Path):
    imgs = sorted(list(d.glob("IMG_*.jpg")) + list(d.glob("IMG_*.png")))
    return imgs

# -----------------------------
# Feature extraction (math-likeness)
# -----------------------------
def features(text: str):
    t = text or ""
    digits = re.findall(r"\d", t)
    eq = t.count("=")
    ops = re.findall(r"[+\-*/()]", t)
    score = (len(digits) * 1.0 + len(ops) * 0.7 + eq * 1.2)
    return {
        "len": len(t.strip()),
        "digits": len(digits),
        "ops": len(ops),
        "eq": eq,
        "math_score": float(score),
    }

def phase1_candidate(conf: float, text: str, symbols_ok: bool) -> bool:
    f = features(text)
    # threshold thực tế cho handwritten: 0.15 (không dùng 0.30)
    return (
        symbols_ok
        and conf >= 0.15
        and f["digits"] >= 3
        and (f["eq"] >= 1 or f["ops"] >= 3)
        and f["math_score"] >= 6.0
    )

def run_engine(run_ocr, img_path: Path, debug_dir: Path):
    debug_dir.mkdir(parents=True, exist_ok=True)
    try:
        r = run_ocr(str(img_path), debug_dir=str(debug_dir))
    except TypeError:
        # some engines don't accept debug_dir
        r = run_ocr(str(img_path))

    conf = float(r.get("confidence", 0.0) or 0.0)
    symbols_ok = bool(r.get("symbols_ok", False))
    text = (r.get("text", "") or "")
    f = features(text)

    return {
        "conf": conf,
        "symbols_ok": symbols_ok,
        "text": text,
        "feat": f,
        "phase1_candidate": phase1_candidate(conf, text, symbols_ok),
        "text_preview": text[:160].replace("\n", "\\n"),
    }

def pick_best(a, b):
    # prefer higher math_score, then higher conf
    if (a["feat"]["math_score"], a["conf"]) >= (b["feat"]["math_score"], b["conf"]):
        return a, "math"
    return b, "gridkill"

def main():
    print("[DEBUG] PHASE_DIR =", PHASE_DIR)
    print("[DEBUG] ROOT_V10_SYSTEM =", ROOT_V10_SYSTEM)
    print("[DEBUG] SAMPLE_DIR =", SAMPLE_DIR, "exists=", SAMPLE_DIR.exists())
    print("[DEBUG] OUT_DIR =", OUT_DIR)

    # Always load gridkill_v1_1 if exists
    gridkill_path = PHASE_DIR / "ocr_engine_gridkill_v1_1.py"
    if not gridkill_path.exists():
        raise FileNotFoundError(f"Missing: {gridkill_path.name} in {PHASE_DIR}")
    run_gridkill = load_run_ocr_from_file(gridkill_path)

    # Load best available tesseract_math_vN (if any)
    best_math_path, best_v, all_math = pick_best_tesseract_math_engine()
    print("[DEBUG] found tesseract_math engines =", [p.name for p in all_math])
    if best_math_path is None:
        print("[WARN] No ocr_engine_tesseract_math_v*.py found. Will run only gridkill.")
        run_math = None
        best_math_name = None
    else:
        run_math = load_run_ocr_from_file(best_math_path)
        best_math_name = best_math_path.stem
        print("[DEBUG] selected math engine =", best_math_path.name)

    imgs = list_images(SAMPLE_DIR)
    print("[DEBUG] targets =", len(imgs))

    dbg_root = OUT_DIR / "debug_batch_v3"
    dbg_root.mkdir(exist_ok=True)

    rows = []
    for p in imgs:
        rg = run_engine(run_gridkill, p, dbg_root / "gridkill")

        if run_math is not None:
            rm = run_engine(run_math, p, dbg_root / "math")
            best, best_tag = pick_best(rm, rg)
            best_engine = best_math_name if best_tag == "math" else "ocr_engine_gridkill_v1_1"
        else:
            rm = None
            best = rg
            best_engine = "ocr_engine_gridkill_v1_1"

        verdict = "PHASE1_CANDIDATE" if best["phase1_candidate"] else "LIKELY_4V10"

        reason = []
        if not best["symbols_ok"]:
            reason.append("SYM_FAIL")
        if best["conf"] < 0.15:
            reason.append("CONF_LOW")
        if best["feat"]["digits"] < 3:
            reason.append("DIGITS_TOO_FEW")
        if not (best["feat"]["eq"] >= 1 or best["feat"]["ops"] >= 3):
            reason.append("OPS_EQ_TOO_FEW")
        if best["feat"]["math_score"] < 6.0:
            reason.append("MATH_SCORE_LOW")

        print(
            f"{p.name}: BEST={best_engine} conf={best['conf']:.3f} "
            f"digits={best['feat']['digits']} ops={best['feat']['ops']} eq={best['feat']['eq']} "
            f"score={best['feat']['math_score']:.1f} => {verdict} {reason}"
        )

        rows.append({
            "file": p.name,
            "best_engine": best_engine,
            "best": best,
            "math": rm,
            "gridkill": rg,
            "verdict": verdict,
            "reason": reason,
        })

    out_path = OUT_DIR / "batch_ocr_conf_v3.json"
    out_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[DONE] wrote:", out_path)

if __name__ == "__main__":
    main()
