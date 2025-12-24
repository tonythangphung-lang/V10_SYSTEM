```yaml
V10_FINAL_PIPELINE (1-page)

INPUT (Zalo/Upload)
  |
  v
TASK00_IMAGE_VALIDATION
  - wrong_subject? -> REJECT(E00-01)
  - too_blur/dark/flash? -> REJECT(E00-02/03/09)
  - no_handwriting? -> REJECT(E00-05)
  - only_problem_no_solution? -> REJECT(E00-06)
  |
  v
PHASE01_SIGNAL_GATE (Router)
  - paper_type_gate: PLAIN/LINED/LIGHT_GRID/OLY_DENSE
  - quality_gate: blur/brightness/glare
  - ROI_SELECTOR: ink_mask -> 1-3 ROI blocks
  |
  +--> if OLY_DENSE:
  |      PHASE01_5_HOLE_PUNCH (ROI-only)
  |        -> metrics + DoD_A/DoD_B
  |        -> if DoD_B pass: PHASE01_JUDGEMENT (ROI/line-level)
  |        -> else: 4V10 (ROI-only, min-cost promptkit)
  |
  +--> else (not dense):
         OCR_LOCAL (ROI-only)
         -> PHASE01_JUDGEMENT (segmentation-first, per-segment verify)
         -> if uncertain: 4V10 (ROI-only)

OUTPUT
  - decision: OK / REJECT / UNCERTAIN->4V10
  - reason_code + metrics + trace_id
  - production_log.json (per-image, per-ROI)
  |
  v
LEARNING LOOP (Spiral)
  - 4V10/GV feedback -> update pattern/rules safely -> tăng coverage Phase01
```
