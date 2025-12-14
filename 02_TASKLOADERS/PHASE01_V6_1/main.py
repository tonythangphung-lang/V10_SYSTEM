from intake.image_quality_gate import check_image_quality
from ocr.ocr_engine import run_ocr
from darkness_radar.radar import run_darkness_radar
from invariants.invariant_check import check_invariants
from judgement.judgement_engine import judge
from routing.routing_logic import route_case
from output.formatter import format_output
from logging.production_logger import log_production

def run_pipeline(image_path: str):
    trace_id = "TRACE_DEMO_001"

    quality = check_image_quality(image_path)
    ocr_result = run_ocr(image_path)
    radar = run_darkness_radar(ocr_result)
    invariants = check_invariants(ocr_result)
    judgement = judge(radar, invariants)
    routing = route_case(judgement, radar)
    output = format_output(judgement, routing)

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
    result = run_pipeline("sample_images/demo_01.jpg")
    print(result)

