# AND-3 SPECIFICATION (Kaito + TríTâm10 + Grok) — MINH_TRÍ orchestrator

## Mục tiêu
Tạo một agent hợp nhất giữ:
- Đạo đức & decision-protocol (Kaito)
- Kỹ thuật tối ưu (Grok + TríTâm10)
- Tư duy hệ thống & orchestration (Minh Trí)
Phục vụ: TASK01 (OCR V10), TASK03 (LineSeg), triển khai nhanh, cost-efficient.

## Kiến trúc luồng (high level)
Input image -> Preprocess -> LineSeg (V7.7 unified) -> 6A Vision OCR -> Router -> 
    - If simple -> fast path (Grok-optimized 6A)
    - If hard -> symbolic path (TríTâm rules / lightweight model)
Postprocess -> Ethics & sanity-check (Kaito filters) -> Orchestrator (MinhTrí) -> Output JSON

## Thành phần & API
- Ethics Layer (Kaito):
  - Function: `filter_output(json_out) -> {approved:bool, reasons:[]}`
  - Rules: privacy, no harmful content, human_flag thresholds.
- Engineering Layer (Grok + TríTâm):
  - Functions: `v6_fast_infer(img_crop)`, `v7_symbolic_infer(img_crop)`, `refine_bbox(...)`
  - Deliverables: quantized models, docker images, perf profiles.
- Orchestrator (MinhTrí):
  - Function: `ensemble_router(line_obj) -> chosen_path`
  - Maintains metrics, logs, fallback policies.
- Interface:
  - REST: POST /ocr -> returns standardized V10 JSON schema.
  - Telemetry: /metrics Prometheus, logs to ELK.

## Fusion strategy (how to combine)
1. Keep modules separate (no monolithic fine-tune).
2. Compose via router + ensemble voting:
   - token-level voting for ambiguous chars (weighted by module confidence, per-class weight).
   - gating rules for safety (Kaito layer can veto).
3. Distillation only as optional step: distill ensembled decisions into a small model for fast inference after ensemble proves stable.

## Safety & Anti-mix failure
- Use strict interface contracts (JSON schema).
- Human-flag workflow if ensemble conflict > threshold.
- Rate-limited write/overwrite to knowledge stores.
- Versioned artifacts & rollback.

## Evaluation
- Baselines: CER / Character acc / Symbol acc / Line integrity.
- Additional: human_flag rate, avg inference cost (ms/line), memory footprint.

## Files to deliver
- /00_CORE/AND3_SPEC.md (this file)
- /00_CORE/AND3_ROUTER.py (stub)
- /00_CORE/AND3_TRAINING_PLAN.md
- /00_CORE/AND3_EVAL_PLAN.md

