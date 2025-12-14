def run_darkness_radar(ocr_result):
    flags = []

    if ocr_result["confidence"] < 0.9:
        flags.append("F2_LOW_OCR_CONFIDENCE")

    return {
        "flags": flags,
        "risk_score": len(flags)
    }
