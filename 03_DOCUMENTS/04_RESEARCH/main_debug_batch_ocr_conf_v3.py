from __future__ import annotations
from pathlib import Path
import json, re, importlib

ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]
PHASE_DIR = Path(__file__).resolve().parent
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = PHASE_DIR / "output"
OUT_DIR.mkdir(exist_ok=True)

def safe_import_run_ocr(mod_name: str):
    m = importlib.import_module(mod_name)
    if not hasattr(m, "run_ocr"):
        raise AttributeError(f"{mod_name} has no run_ocr()")
    return getattr(m, "run_ocr")

def features(text: str):
    t = text or ""
    digits = re.findall(r"\d", t)
    eq = t.count("=")
    ops = re.findall(r"[+\-*/()]", t)
    # “math token score” rất thô nhưng đủ để gate
    score = (len(digits) * 1.0 + len(ops) * 0.7 + eq * 1.2)
    return {
        "len": len(t.strip()),
        "digits": len(digits),
        "ops": len(ops),
        "eq": eq,
        "math_score": float(score),
    }

def is_math_line(text: str) -> bool:
    f = features(text)
    return (f["digits"] >= 1) and (f["ops"] >= 1 or f["eq"] >= 1)

def phase1_candidate(conf: float, text: str, symbols_ok: bool) -> bool:
    f = features(text)
    # thực tế hơn cho handwritten math:
    return (
        symbols_ok
        and conf >= 0.15
        and f["digits"] >= 3
        and (f["eq"] >= 1 or f["ops"] >= 3)
        and f["math_score"] >= 6.0
    )

def list_images(d: Path):
    return sorted(list(d.glob("IMG_*.jpg")) + list(d.glob("IMG_*.png")))

def run_engine(run_ocr, img_path: Path, debug_dir: Path):
    try:
        r = run_ocr(str(img_path), debug_dir=str(debug_dir))
    except TypeError:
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
        "math_like": is_math_line(text),
        "phase1_candidate": phase1_candidate(conf, text, symbols_ok),
        "text_preview": text[:140].replace("\n", "\\n"),
    }

def main():
    print("[DEBUG] ROOT_V10_SYSTEM =", ROOT_V10_SYSTEM)
    print("[DEBUG] SAMPLE_DIR =", SAMPLE_DIR, "exists=", SAMPLE_DIR.exists())
    print("[DEBUG] OUT_DIR =", OUT_DIR)

    # 2 engine: v5 (ưu tiên) + gridkill (hỗ trợ)
    run_v5 = safe_import_run_ocr("ocr_engine_tesseract_math_v5")
    run_gridkill = safe_import_run_ocr("ocr_engine_gridkill_v1_1")

    imgs = list_images(SAMPLE_DIR)
    print("[DEBUG] targets =", len(imgs))

    dbg = OUT_DIR / "debug_batch_v3"
    dbg.mkdir(exist_ok=True)

    rows = []
    for p in imgs:
        r5 = run_engine(run_v5, p, dbg / "v5")
        rg = run_engine(run_gridkill, p, dbg / "gridkill")

        # chọn engine tốt hơn theo “math_score”, rồi tới conf
        best = r5 if (r5["feat"]["math_score"], r5["conf"]) >= (rg["feat"]["math_score"], rg["conf"]) else rg
        best_name = "v5" if best is r5 else "gridkill_v1_1"

        verdict = "PHASE1_CANDIDATE" if best["phase1_candidate"] else "LIKELY_4V10"
        reason = []
        if not best["symbols_ok"]: reason.append("SYM_FAIL")
        if best["conf"] < 0.15: reason.append("CONF_LOW")
        if best["feat"]["digits"] < 3: reason.append("DIGITS_TOO_FEW")
        if not (best["feat"]["eq"] >= 1 or best["feat"]["ops"] >= 3): reason.append("OPS_EQ_TOO_FEW")
        if best["feat"]["math_score"] < 6.0: reason.append("MATH_SCORE_LOW")

        print(f"{p.name}: BEST={best_name} conf={best['conf']:.3f} digits={best['feat']['digits']} ops={best['feat']['ops']} eq={best['feat']['eq']} score={best['feat']['math_score']:.1f} => {verdict} {reason}")

        rows.append({
            "file": p.name,
            "best_engine": best_name,
            "best": best,
            "v5": r5,
            "gridkill": rg,
            "verdict": verdict,
            "reason": reason,
        })

    out_path = OUT_DIR / "batch_ocr_conf_v3.json"
    out_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[DONE] wrote:", out_path)

if __name__ == "__main__":
    main()
