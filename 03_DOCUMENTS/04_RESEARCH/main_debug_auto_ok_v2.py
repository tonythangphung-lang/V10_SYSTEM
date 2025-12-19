# main_debug_auto_ok_v2.py
import json
from pathlib import Path

from ocr.ocr_engine import run_ocr
from auto_ok_gate_v2_2 import auto_ok_gate_v2_2

def dump_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def main():
    script_dir = Path(__file__).resolve().parent
    # D:\V10_SYSTEM\02_TASKLOADERS\PHASE01_V6_1\main_debug_auto_ok_v2.py  -> parents[2] = D:\V10_SYSTEM
    root_v10 = Path(__file__).resolve().parents[2]
    sample_dir = root_v10 / "sample_images"
    out_dir = script_dir / "output"

    print("DEBUG_PATHS:")
    print(" script_dir =", script_dir)
    print(" root_v10   =", root_v10, "exists=", root_v10.exists())
    print(" sample_dir =", sample_dir, "exists=", sample_dir.exists())
    print(" out_dir    =", out_dir)

    for i in range(1, 17):
        img = sample_dir / f"IMG_{i:03d}.jpg"
        trace_id = f"TRACE_IMG_{i:03d}"
        print(f"\n=== RUN: {img} ===")

        if not img.exists():
            print("  !! missing:", img)
            continue

        ocr_raw = run_ocr(str(img))

        # Save raw
        dump_json(out_dir / f"ocr_raw_{trace_id}.json", ocr_raw)

        # Run fixed auto_ok
        auto_ok = auto_ok_gate_v2_2(ocr_raw)

        # Save auto_ok
        dump_json(out_dir / f"auto_ok_{trace_id}.json", auto_ok)

        # Also save a simple “ocr_norm” view for eyeballing (lines exploded)
        text = ocr_raw.get("text", "")
        dump_json(out_dir / f"ocr_norm_{trace_id}.json", {
            "trace_id": trace_id,
            "text_len": len(text) if isinstance(text, str) else None,
            "text_head_300": text[:300] if isinstance(text, str) else None,
            "auto_ok_summary": {
                "pass": auto_ok.get("pass"),
                "reason": auto_ok.get("reason"),
                "lines_total": auto_ok.get("lines_total"),
                "lines_valid": auto_ok.get("lines_valid"),
                "lines_ok": auto_ok.get("lines_ok"),
                "ok_ratio": auto_ok.get("ok_ratio"),
            },
            "checked_preview": auto_ok.get("checked", [])[:20],
        })

        print(" OCR_KEYS:", list(ocr_raw.keys()) if isinstance(ocr_raw, dict) else type(ocr_raw))
        print(" AUTO_OK :", {k: auto_ok.get(k) for k in ["pass","reason","lines_total","lines_valid","lines_ok","ok_ratio"]})

if __name__ == "__main__":
    main()
