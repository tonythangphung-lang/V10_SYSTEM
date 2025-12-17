import json
from intake.image_quality_gate import check_image_quality
from ocr.ocr_engine import run_ocr
from darkness_radar.radar import run_darkness_radar
from invariants.invariant_check import check_invariants
from judgement.judgement_engine import judge
from routing.routing_logic import route_case
from output.formatter import format_output
from logging.production_logger import log_production
from pathlib import Path
# các import khác giữ nguyên

OUTPUT_FILE = Path(__file__).parent / "output" / "output_result.json"

def run_pipeline(image_path: str):
    
    trace_id = f"TRACE_{Path(image_path).stem}"

    quality = check_image_quality(image_path)
    ocr_result = run_ocr(image_path)
    radar = run_darkness_radar(ocr_result)
    invariants = check_invariants(ocr_result)
    judgement = judge(radar, invariants)
    routing = route_case(judgement, radar)
    output = format_output(judgement, routing)
    output["trace_id"] = trace_id

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    log_production(
        trace_id=trace_id,
        image_path=image_path,
        radar=radar,
        invariants=invariants,
        judgement=judgement,
        routing=routing
    )

    return output

if __name__ == "__main__":
    for i in range(1, 11):
        image_path = f"sample_images/IMG_{i:03d}.jpg"
        print("\n=== RUN:", image_path, "===")
        result = run_pipeline(image_path)
        print("PIPELINE RESULT:", result)

