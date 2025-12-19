# main_debug_auto_ok_v3.py
import json
from pathlib import Path

from ocr.ocr_engine import run_ocr
from auto_ok_gate_v2_3 import auto_ok_gate_v2_3

def dump_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def main():
    script_dir = Path(__file__).resolve().parent
    root_v10 = Path(__file__).resolve().parents[2]  # D:\V10_SYSTEM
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
        dump_json(out_dir / f"ocr_raw_{trace_id}.json", ocr_raw)

        auto_ok = auto_ok_gate_v2_3(ocr_raw)
        dump_json(out_dir / f"auto_ok_{trace_id}.json", auto_ok)

        # thêm 1 file "ocr_head" để nhìn 300 ký tự đầu (trong trường hợp OCR quá dị)
        text = ocr_raw.get("text", "")
        dump_json(out_dir / f"ocr_head_{trace_id}.json", {
            "trace_id": trace_id,
            "confidence": ocr_raw.get("confidence"),
            "symbols_ok": ocr_raw.get("symbols_ok"),
            "text_head_300": text[:300] if isinstance(text, str) else None,
            "text_len": len(text) if isinstance(text, str) else None,
            "auto_ok_summary": {k: auto_ok.get(k) for k in [
                "pass","reason","equations_total","equations_ok","ok_ratio"
            ]}
        })

        print(" OCR_KEYS:", list(ocr_raw.keys()) if isinstance(ocr_raw, dict) else type(ocr_raw))
        print(" AUTO_OK :", {k: auto_ok.get(k) for k in [
            "pass","reason","equations_total","equations_ok","ok_ratio"
        ]})

if __name__ == "__main__":
    main()
