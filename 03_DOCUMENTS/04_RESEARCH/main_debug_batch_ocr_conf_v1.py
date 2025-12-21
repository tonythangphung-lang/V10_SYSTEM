from pathlib import Path
import json
import re

# Import OCR engine tốt nhất hiện tại của thầy (đang dùng v5)
# Nếu file tên khác, thầy sửa đúng tên module ở đây.
from ocr_engine_tesseract_math_v5 import run_ocr as run_ocr_v5

from paper_type_gate_v1 import grid_ratio_of_image  # nếu module khác tên, sửa lại

ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = Path(__file__).resolve().parent / "output"
OUT_DIR.mkdir(exist_ok=True)

def list_images(sample_dir: Path):
    imgs = sorted(sample_dir.glob("IMG_*.jpg"))
    # fallback nếu có png
    imgs += sorted(sample_dir.glob("IMG_*.png"))
    # unique
    seen = set()
    out = []
    for p in imgs:
        if p.name not in seen:
            out.append(p)
            seen.add(p.name)
    return out

def main():
    print("[DEBUG] ROOT_V10_SYSTEM =", ROOT_V10_SYSTEM)
    print("[DEBUG] SAMPLE_DIR =", SAMPLE_DIR, "exists=", SAMPLE_DIR.exists())
    imgs = list_images(SAMPLE_DIR)
    print("[DEBUG] targets =", len(imgs))

    rows = []
    for p in imgs:
        try:
            gr = grid_ratio_of_image(str(p))
        except Exception as e:
            gr = None
            print(f"[WARN] grid_ratio failed for {p.name}: {e}")

        try:
            r = run_ocr_v5(str(p), debug_dir=str(OUT_DIR / "debug_batch_v5"))
            conf = float(r.get("confidence", 0.0) or 0.0)
            symbols_ok = bool(r.get("symbols_ok", False))
            text = (r.get("text", "") or "")
        except Exception as e:
            conf = 0.0
            symbols_ok = False
            text = ""
            print(f"[ERR] OCR failed for {p.name}: {e}")

        # “có nghĩa” thô: có số + có dấu toán hoặc dấu '='
        has_digits = bool(re.search(r"\d", text))
        has_ops = ("=" in text) or bool(re.search(r"[+\-*/()]", text))

        verdict = "PHASE1_CANDIDATE" if (conf >= 0.30 and symbols_ok and has_digits and has_ops and (gr is None or gr < 0.09)) else "LIKELY_4V10"
        rows.append({
            "file": p.name,
            "grid_ratio": gr,
            "ocr_conf": conf,
            "symbols_ok": symbols_ok,
            "has_digits": has_digits,
            "has_ops_or_eq": has_ops,
            "verdict": verdict,
        })

        print(f"{p.name}: grid_ratio={gr} conf={conf:.3f} symbols_ok={symbols_ok} => {verdict}")

    out_path = OUT_DIR / "batch_ocr_conf_v1.json"
    out_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[DONE] wrote:", out_path)

if __name__ == "__main__":
    main()
