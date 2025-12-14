import json
from pathlib import Path
# các import khác giữ nguyên

OUTPUT_FILE = Path(__file__).parent / "output" / "output_result.json"

def run_pipeline(image_path: str):
    trace_id = "TRACE_DEMO_001"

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
