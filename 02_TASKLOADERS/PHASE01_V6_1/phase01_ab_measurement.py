# phase01_ab_measurement.py
import argparse
import json
import re
from pathlib import Path

from ocr.ocr_engine import run_ocr
from phase01_5_hole_punch import hole_punch_image  # dùng output ảnh sạch
from phase01_signal_gate import decide_route


MATH_TOKENS = r"[0-9xXyY\+\-\=\^\(\)]"


def analyze_ocr_result(ocr_result: dict):
    text = ocr_result.get("text", "")
    confidence = ocr_result.get("confidence", 0.0)

    lines = [l.strip() for l in text.split("\n") if l.strip()]
    text_len = len(text)

    tokens = re.findall(MATH_TOKENS, text)
    math_token_count = len(tokens)

    parseable_lines = [
        l for l in lines if re.search(MATH_TOKENS, l)
    ]
    parseable_ratio = (
        len(parseable_lines) / len(lines) if lines else 0.0
    )

    return {
        "ocr_text_len": text_len,
        "math_token_count": math_token_count,
        "line_count": len(lines),
        "avg_confidence": confidence,
        "parseable_ratio": round(parseable_ratio, 3),
    }


def run_ab(image_path: str):
    image_path = Path(image_path)

    # ===== A: OCR gốc =====
    ocr_A = run_ocr(str(image_path))
    metrics_A = analyze_ocr_result(ocr_A)
    route_A = decide_route(metrics_A)

    # ===== B: OCR sau Hole Punch =====
    punched_image = hole_punch_image(str(image_path))
    ocr_B = run_ocr(str(punched_image))
    metrics_B = analyze_ocr_result(ocr_B)
    route_B = decide_route(metrics_B)

    return {
        "image": str(image_path),
        "A_baseline": {
            "ocr": ocr_A,
            "metrics": metrics_A,
            "route": route_A,
        },
        "B_hole_punch": {
            "ocr": ocr_B,
            "metrics": metrics_B,
            "route": route_B,
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    result = run_ab(args.image)

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"[OK] AB measurement written to {args.out}")


if __name__ == "__main__":
    main()
