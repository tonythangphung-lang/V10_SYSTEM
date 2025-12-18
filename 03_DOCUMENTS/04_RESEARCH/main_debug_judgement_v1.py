"""
PHASE01_V6.1 — Debug Runner (Safe, Copy-Paste)
Mục tiêu: Chấm dứt tình trạng auto_ok luôn FAIL vì "NO_LINES"
- Dump OCR raw + OCR normalized ra output/
- Normalize OCR về schema chuẩn {"lines":[{"text","conf"}]}
- Chạy AUTO_OK_GATE v2.2 để xem pass/fail + checked (lý do từng dòng)

CÁCH DÙNG:
1) Lưu file này cạnh main.py, đặt tên: main_debug_judgement_v1.py
2) Lưu file auto_ok_gate_v2_2.py (ở dưới) cùng thư mục
3) Chạy:  python main_debug_judgement_v1.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

# --- Giữ đúng import theo repo (nếu thiếu module nào, file vẫn cố chạy phần OCR+AUTO_OK) ---
try:
    from ocr.ocr_engine import run_ocr
except Exception as e:
    raise RuntimeError("Không import được ocr.ocr_engine.run_ocr — kiểm tra đường dẫn repo") from e

try:
    from intake.image_quality_gate import check_image_quality
except Exception:
    check_image_quality = None  # type: ignore

try:
    from darkness_radar.radar import run_darkness_radar
except Exception:
    run_darkness_radar = None  # type: ignore

try:
    from invariants.invariant_check import check_invariants
except Exception:
    check_invariants = None  # type: ignore

try:
    from judgement.judgement_engine import judge
except Exception:
    judge = None  # type: ignore

try:
    from routing.routing_logic import route_case
except Exception:
    route_case = None  # type: ignore

try:
    from output.formatter import format_output
except Exception:
    format_output = None  # type: ignore

try:
    from logging.production_logger import log_production
except Exception:
    log_production = None  # type: ignore


from auto_ok_gate_v2_2 import auto_ok_gate_v2_2  # NEW gate file


OUTPUT_DIR = Path(__file__).parent / "output"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def _dump(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def normalize_ocr_result(ocr_result: Any) -> Dict[str, Any]:
    """
    Chuẩn hóa OCR về:
      {"lines":[{"text": "...", "conf": float}], "raw": <original>}
    """
    out: Dict[str, Any] = {"lines": [], "raw": ocr_result}

    # case 1: đúng schema sẵn
    if isinstance(ocr_result, dict) and isinstance(ocr_result.get("lines"), list):
        lines: List[Dict[str, Any]] = []
        for x in ocr_result["lines"]:
            if isinstance(x, str):
                t = x.strip()
                if t:
                    lines.append({"text": t, "conf": 0.9})
            elif isinstance(x, dict):
                t = str(x.get("text", "")).strip()
                if t:
                    conf = float(x.get("conf", x.get("confidence", 0.8)))
                    lines.append({"text": t, "conf": conf})
        out["lines"] = lines
        return out

    # case 2: dict có text lớn
    if isinstance(ocr_result, dict):
        for key in ("text", "raw_text", "full_text", "content"):
            if isinstance(ocr_result.get(key), str):
                lines = [t.strip() for t in ocr_result[key].splitlines() if t.strip()]
                out["lines"] = [{"text": t, "conf": 0.9} for t in lines]
                return out

        # case 3: dict có blocks/paragraphs/sentences
        for key in ("blocks", "paragraphs", "sentences"):
            if isinstance(ocr_result.get(key), list):
                texts: List[str] = []
                for b in ocr_result[key]:
                    if isinstance(b, dict):
                        t = str(b.get("text", "")).strip()
                        if t:
                            texts.append(t)
                    elif isinstance(b, str):
                        t = b.strip()
                        if t:
                            texts.append(t)
                if texts:
                    out["lines"] = [{"text": t, "conf": 0.8} for t in texts]
                    return out

    # case 4: list[str] hoặc list[dict]
    if isinstance(ocr_result, list):
        if all(isinstance(x, str) for x in ocr_result):
            out["lines"] = [{"text": x.strip(), "conf": 0.9} for x in ocr_result if x.strip()]
            return out
        if all(isinstance(x, dict) for x in ocr_result):
            lines2: List[Dict[str, Any]] = []
            for x in ocr_result:
                t = str(x.get("text", "")).strip()
                if t:
                    conf = float(x.get("conf", x.get("confidence", 0.8)))
                    lines2.append({"text": t, "conf": conf})
            out["lines"] = lines2
            return out

    return out


def _try_invariants(ocr_norm: Dict[str, Any], raw_ocr: Any) -> Dict[str, Any]:
    if not check_invariants:
        return {"status": "SKIPPED", "reason": "check_invariants_not_available"}

    # Thử 2 kiểu input để tránh mismatch schema
    try:
        return check_invariants(ocr_norm)
    except Exception as e1:
        try:
            return check_invariants(raw_ocr)
        except Exception as e2:
            return {"status": "ERROR", "e1": str(e1), "e2": str(e2)}


def _try_judge(iq, radar, invariants, ocr_norm, auto_ok) -> Any:
    if not judge:
        return "UNCERTAIN"

    # cố gắng gọi theo nhiều signature phổ biến
    try:
        return judge(
            image_quality=iq,
            radar=radar,
            invariants=invariants,
            ocr=ocr_norm,
            auto_ok=auto_ok,
        )
    except Exception:
        try:
            return judge(iq, radar, invariants, ocr_norm, auto_ok)
        except Exception:
            try:
                return judge(iq, radar, invariants)
            except Exception:
                return "UNCERTAIN"


def _try_route(judgement, auto_ok, invariants) -> Dict[str, Any]:
    if not route_case:
        return {"to_4v10": True, "reason": "route_case_not_available"}

    try:
        return route_case(judgement, auto_ok=auto_ok, invariants=invariants)
    except Exception:
        try:
            return route_case(judgement)
        except Exception:
            return {"to_4v10": True, "reason": "route_case_error"}


def run_one(image_path: str) -> Dict[str, Any]:
    trace_id = f"TRACE_{Path(image_path).stem}"

    # 0) check file exists
    if not Path(image_path).exists():
        return {
            "trace_id": trace_id,
            "error": "IMAGE_NOT_FOUND",
            "image_path": image_path,
        }

    # 1) OCR raw + dump
    raw_ocr = run_ocr(image_path)
    _dump(OUTPUT_DIR / f"ocr_raw_{trace_id}.json", raw_ocr)

    # 2) Normalize + dump
    ocr_norm = normalize_ocr_result(raw_ocr)
    _dump(OUTPUT_DIR / f"ocr_norm_{trace_id}.json", ocr_norm)

    print("OCR_KEYS:", list(raw_ocr.keys()) if isinstance(raw_ocr, dict) else type(raw_ocr))
    print("OCR_LINES_LEN:", len(ocr_norm.get("lines", [])))

    # 3) AUTO_OK
    auto_ok = auto_ok_gate_v2_2(ocr_norm)
    _dump(OUTPUT_DIR / f"auto_ok_{trace_id}.json", auto_ok)

    # 4) optional: other signals
    iq = check_image_quality(image_path) if check_image_quality else {"status": "SKIPPED"}
    radar = run_darkness_radar(image_path) if run_darkness_radar else {"status": "SKIPPED"}
    invariants = _try_invariants(ocr_norm, raw_ocr)

    # 5) judgement + routing (fallback-safe)
    if auto_ok.get("pass") is True:
        judgement = "OK"
        routing = {"to_4v10": False, "reason": auto_ok.get("reason_code", "OK_AUTO_OK_GATE")}
    else:
        judgement = _try_judge(iq, radar, invariants, ocr_norm, auto_ok)
        routing = _try_route(judgement, auto_ok, invariants)

    result = {
        "trace_id": trace_id,
        "image_path": image_path,
        "auto_ok": auto_ok,
        "judgement": judgement,
        "routing": routing,
        "debug": {
            "ocr_lines_len": len(ocr_norm.get("lines", [])),
        },
    }

    # 6) output contract (nếu có formatter)
    if format_output:
        try:
            output = format_output(
                trace_id=trace_id,
                image_path=image_path,
                image_quality=iq,
                radar=radar,
                invariants=invariants,
                auto_ok=auto_ok,
                judgement=judgement,
                routing=routing,
            )
            _dump(OUTPUT_DIR / f"output_{trace_id}.json", output)
            result["output"] = output
        except Exception as e:
            _dump(OUTPUT_DIR / f"formatter_error_{trace_id}.json", {"error": str(e)})

    if log_production:
        try:
            log_production(result)
        except Exception:
            pass

    return result


if __name__ == "__main__":
    for i in range(1, 17):
        image_path = f"sample_images/IMG_{i:03d}.jpg"
        print("\n=== RUN:", image_path, "===")
        r = run_one(image_path)
        print("PIPELINE RESULT:", {
            "trace_id": r.get("trace_id"),
            "judgement": r.get("judgement"),
            "auto_ok_reason": r.get("auto_ok", {}).get("reason"),
            "to_4v10": r.get("routing", {}).get("to_4v10")
        })
