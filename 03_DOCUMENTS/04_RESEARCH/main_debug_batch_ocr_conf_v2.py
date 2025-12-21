from __future__ import annotations
from pathlib import Path
import json
import re
import importlib

ROOT_V10_SYSTEM = Path(__file__).resolve().parents[2]
PHASE_DIR = Path(__file__).resolve().parent
SAMPLE_DIR = ROOT_V10_SYSTEM / "sample_images"
OUT_DIR = PHASE_DIR / "output"
OUT_DIR.mkdir(exist_ok=True)

# (A) TỰ DÒ OCR ENGINE
# Thầy chỉ cần đảm bảo trong Phase01_V6_1 có 1 file OCR engine với hàm run_ocr(image_path, debug_dir=...)
OCR_CANDIDATE_MODULES = [
    # các tên có khả năng tồn tại
    "ocr_engine_tesseract_math_v5",
    "ocr_engine_tesseract_v5",
    "ocr_engine_gridkill_v1_1",
    "ocr_engine_tesseract_math_v4",
    "ocr_engine_tesseract_math_v3",
]

def load_run_ocr():
    last_err = None
    for mod_name in OCR_CANDIDATE_MODULES:
        try:
            m = importlib.import_module(mod_name)
            if hasattr(m, "run_ocr"):
                return mod_name, getattr(m, "run_ocr")
        except Exception as e:
            last_err = e
            continue

    # Nếu vẫn không thấy -> báo file py nào có trong thư mục để thầy nhìn
    py_files = sorted([p.name for p in PHASE_DIR.glob("ocr_engine_*.py")])
    raise ModuleNotFoundError(
        "Không tìm thấy OCR module trong danh sách OCR_CANDIDATE_MODULES.\n"
        f"Files hiện có (ocr_engine_*.py) trong thư mục: {py_files}\n"
        f"Lỗi cuối: {last_err}"
    )

# (B) GRID RATIO (optional)
def try_load_grid_ratio():
    # thầy đang có main_debug_paper_type_gate_v1.py chạy được,
    # nhưng tên module/func có thể khác. Ta cố import mềm.
    candidates = [
        ("paper_type_gate_v1", "grid_ratio_of_image"),
        ("main_debug_paper_type_gate_v1", "grid_ratio_of_image"),
    ]
    for mod, fn in candidates:
        try:
            m = importlib.import_module(mod)
            if hasattr(m, fn):
                return mod, getattr(m, fn)
        except Exception:
            pass
    return None, None

def list_images(sample_dir: Path):
    imgs = sorted(sample_dir.glob("IMG_*.jpg")) + sorted(sample_dir.glob("IMG_*.png"))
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
    print("[DEBUG] PHASE_DIR =", PHASE_DIR)
    print("[DEBUG] SAMPLE_DIR =", SAMPLE_DIR, "exists=", SAMPLE_DIR.exists())
    print("[DEBUG] OUT_DIR =", OUT_DIR)

    ocr_mod, run_ocr = load_run_ocr()
    print("[DEBUG] OCR_ENGINE_MODULE =", ocr_mod)

    grid_mod, grid_ratio_fn = try_load_grid_ratio()
    print("[DEBUG] GRID_RATIO_PROVIDER =", grid_mod if grid_ratio_fn else "None")

    imgs = list_images(SAMPLE_DIR)
    print("[DEBUG] targets =", len(imgs))

    rows = []
    dbg_dir = OUT_DIR / "debug_batch"
    dbg_dir.mkdir(exist_ok=True)

    for p in imgs:
        # grid ratio (nếu có)
        gr = None
        if grid_ratio_fn:
            try:
                gr = float(grid_ratio_fn(str(p)))
            except Exception as e:
                print(f"[WARN] grid_ratio failed for {p.name}: {e}")
                gr = None

        # OCR
        try:
            r = run_ocr(str(p), debug_dir=str(dbg_dir))
        except TypeError:
            # một số run_ocr không nhận debug_dir
            r = run_ocr(str(p))

        conf = float(r.get("confidence", 0.0) or 0.0)
        symbols_ok = bool(r.get("symbols_ok", False))
        text = (r.get("text", "") or "")

        # sanity signals
        has_digits = bool(re.search(r"\d", text))
        has_eq = ("=" in text)
        has_ops = bool(re.search(r"[+\-*/()]", text))

        # verdict (đơn giản)
        # mục tiêu thầy muốn: conf >= 0.30 (30%) mới hi vọng Phase01 tự xử
        verdict = "PHASE1_CANDIDATE" if (conf >= 0.30 and symbols_ok and has_digits and (has_eq or has_ops)) else "LIKELY_4V10"

        row = {
            "file": p.name,
            "ocr_engine_module": ocr_mod,
            "grid_ratio": gr,
            "ocr_conf": conf,
            "symbols_ok": symbols_ok,
            "has_digits": has_digits,
            "has_eq": has_eq,
            "has_ops": has_ops,
            "verdict": verdict,
            "text_preview": text[:120].replace("\n", "\\n"),
        }
        rows.append(row)

        print(f"{p.name}: conf={conf:.3f} symbols_ok={symbols_ok} grid={gr} => {verdict}")

    out_path = OUT_DIR / "batch_ocr_conf_v2.json"
    out_path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print("[DONE] wrote:", out_path)

if __name__ == "__main__":
    main()
