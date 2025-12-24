"""
Phase01 Signal Gate (Router)
- Không đọc bài.
- Không OCR-centric.
- Chỉ quyết định "đưa ảnh này cho ai xử lý" dựa trên metrics/tín hiệu.

Vai trò này được chốt trong chỉ đạo: Signal Gate = Router; Hole Punch = mũi khoan. 
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Any, Optional


@dataclass
class RouteDecision:
    route: str  # "OCR", "HOLE_PUNCH", "4V10", "REJECT"
    reason_code: str
    details: Dict[str, Any]


def classify_paper_type(metrics: Dict[str, Any]) -> str:
    """
    Phân loại paper_type theo grid_ratio (tham chiếu gợi ý kernel).
    - PLAIN/LINED/LIGHT_GRID/OLY_DENSE
    """
    grid_ratio = float(metrics.get("grid_ratio", 0.0))
    # Ngưỡng khởi tạo, sẽ tune theo batch thật:
    if grid_ratio >= 0.10:
        return "OLY_DENSE"
    if grid_ratio >= 0.06:
        return "LIGHT_GRID"
    if grid_ratio >= 0.03:
        return "LINED"
    return "PLAIN"


def signal_gate_route(
    task00_valid: bool,
    task00_reasons: Optional[list],
    metrics: Dict[str, Any],
    ocr_preview: Optional[Dict[str, Any]] = None,
) -> RouteDecision:
    """
    Router cấp 1:
    - Nếu Task00 fail -> REJECT
    - Nếu OLY_DENSE -> HOLE_PUNCH (Phase01.5)
    - Nếu không dense -> OCR local
    - Nếu OCR preview rác -> 4V10 (theo ROI, không full page)
    """
    if not task00_valid:
        return RouteDecision(
            route="REJECT",
            reason_code="REJECT_TASK00_INVALID",
            details={"task00_reasons": task00_reasons or []},
        )

    paper_type = classify_paper_type(metrics)
    blur_score = float(metrics.get("blur_score", 9999.0))
    glare_ratio = float(metrics.get("glare_ratio", 0.0))

    # Reject nếu chất lượng ảnh quá tệ (cần tune)
    if blur_score < float(metrics.get("THRESH_BLUR_MIN", 60.0)):
        return RouteDecision(
            route="REJECT",
            reason_code="REJECT_IMAGE_TOO_BLUR_OR_DARK",
            details={"paper_type": paper_type, "blur_score": blur_score},
        )

    # Ô-ly dày: ưu tiên Hole Punch
    if paper_type == "OLY_DENSE":
        return RouteDecision(
            route="HOLE_PUNCH",
            reason_code="ROUTE_HOLE_PUNCH_OLY_DENSE",
            details={"paper_type": paper_type, "grid_ratio": metrics.get("grid_ratio")},
        )

    # Không dense: OCR local
    if ocr_preview is None:
        return RouteDecision(
            route="OCR",
            reason_code="ROUTE_OCR_LOCAL",
            details={"paper_type": paper_type, "glare_ratio": glare_ratio},
        )

    # Có OCR preview thì quyết định: OK cho Phase01 hay route 4V10
    ocr_conf = float(ocr_preview.get("confidence", 0.0))
    symbols_ok = bool(ocr_preview.get("symbols_ok", False))

    th_ocr_ok = float(metrics.get("THRESH_OCR_OK", 0.25))
    if ocr_conf >= th_ocr_ok and symbols_ok:
        return RouteDecision(
            route="OCR",
            reason_code="ROUTE_OCR_LOCAL_CONF_OK",
            details={"paper_type": paper_type, "ocr_conf": ocr_conf, "symbols_ok": symbols_ok},
        )

    return RouteDecision(
        route="4V10",
        reason_code="ROUTE_4V10_OCR_LOW_CONF",
        details={
            "paper_type": paper_type,
            "ocr_conf": ocr_conf,
            "symbols_ok": symbols_ok,
            "note": "Prefer ROI-based prompts (READ_ROI_MIN/OCR_FIX_MIN).",
        },
    )
