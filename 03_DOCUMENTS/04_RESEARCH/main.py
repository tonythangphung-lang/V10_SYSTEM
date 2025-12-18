import json
from intake.image_quality_gate import check_image_quality
from ocr.ocr_engine import run_ocr
from darkness_radar.radar import run_darkness_radar
from invariants.invariant_check import check_invariants

from auto_ok_gate_v2 import auto_ok_gate_v2  # ✅ đúng tên hàm

from judgement.judgement_engine import judge
from routing.routing_logic import route_case
from output.formatter import format_output
from logging.production_logger import log_production
from pathlib import Path

OUTPUT_FILE = Path(__file__).parent / "output" / "output_result.json"


def run_pipeline(image_path: str):
    trace_id = f"TRACE_{Path(image_path).stem}"

    quality = check_image_quality(image_path)
    ocr_result = run_ocr(image_path)

    radar = run_darkness_radar(ocr_result)
    invariants = check_invariants(ocr_result)

    # ===== AUTO OK GATE V2 (Phase01.5) =====
    auto_ok = auto_ok_gate_v2(
        ocr_result=ocr_result,
        radar=radar,
        invariants=invariants,
        pattern_library_path=str(Path(__file__).parent / "pattern_library.json"),
    )

    if auto_ok.get("pass") is True:
        judgement = "OK"
        routing = {"to_4v10": False, "reason": "AUTO_OK_GATE_V2_PASS"}
        output = format_output(judgement, routing)
        output["auto_ok"] = auto_ok  # ✅ giữ debug
    else:
        judgement = judge(radar, invariants)
        routing = route_case(judgement, radar)
        output = format_output(judgement, routing)
        output["auto_ok"] = auto_ok  # ✅ giữ debug (fail_reason)

    output["trace_id"] = trace_id

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    log_production(
        trace_id=trace_id,
        image_path=image_path,
        quality=quality,
        radar=radar,
        invariants=invariants,
        judgement=judgement,
        routing=routing,
        auto_ok=auto_ok,
    )

    return output


if __name__ == "__main__":
    for i in range(1, 17):
        image_path = f"sample_images/IMG_{i:03d}.jpg"
        print("\n=== RUN:", image_path, "===")
        result = run_pipeline(image_path)
        print("PIPELINE RESULT:", result)
