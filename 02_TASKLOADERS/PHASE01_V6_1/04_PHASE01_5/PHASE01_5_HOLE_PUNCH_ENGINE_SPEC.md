# PHASE01.5 – HOLE PUNCH ENGINE (GRID SEPARATION)
Status: SPEC V1 (execution-ready)
Owner: Thầy Phùng Quyết Thắng (final)
Execution Lead: Trí Tâm V15D (Hole Punch Engineer)
Scope: ONLY grid separation for OLY_DENSE notebooks. No grading.

---

## 0) Objective (khóa mục tiêu)
Tạo nhánh Phase01.5 để "phá liên thông của lưới ô ly" nhưng giữ nét chữ,
nhằm tạo input đủ sạch cho OCR/parse ở Phase01.
Không thay thế OCR. Không thay thế 4V10.
Hole Punch = mũi khoan topology, không phải bộ đọc chữ.

Evidence: OCR-centric đã fail trên ô ly dày; Signal Gate chỉ routing, không tách chữ khỏi grid. :contentReference[oaicite:2]{index=2}

---

## 1) When to run (Routing Contract)
SignalGate quyết định chạy Hole Punch khi:
- paper_profile == OLY_DENSE  OR
- grid_ratio >= T_grid_high  AND ocr_empty_rate high  OR
- OCR preview digits/ops near-zero nhưng ink_density high

Output của SignalGate phải cung cấp:
- paper_profile
- grid_ratio, glare_ratio, sharpness
- roi_blocks (optional; nếu ink-block detection có)

---

## 2) I/O Contract
### Input
- image_path (jpg/png)
- optional: roi_blocks (list bbox) để xử lý từng vùng
- meta: trace_id, student_id (optional)
- params: profile thresholds (by paper_profile)

### Output (MUST)
- cleaned_image (same size) OR cleaned_rois[]
- debug_bundle_dir containing:
  - 01_gray.png
  - 02_bin_inv.png
  - 03_grid_mask.png
  - 04_clean_gray.png
  - 05_bin_ocr.png
  - 06_bin_ocr_thin.png
  - metrics.json
  - routing_hint.json (PASS_A/PASS_B + reasons)

---

## 3) Metrics bắt buộc (metrics.json)
- grid_ratio_before
- grid_ratio_after
- ink_ratio_before
- ink_ratio_after
- ink_after_grid_ratio (ink_after / grid_after)
- glare_ratio
- sharpness
- stroke_width_stats: p50, p75, p90 (if available)
- grid_connectivity_break: (count of long connected components before/after)
- ocr_probe:
  - ocr_conf
  - digits_count
  - ops_count (+-*/=)
  - valid_equations_count (parseable)
  - text_len

---

## 4) Algorithm (Execution Steps) – V1
### Step A — Normalize (safe)
- gray = to_grayscale
- optional CLAHE LIGHT (only if glare_ratio low)
- optional deskew if angle_est <= 7deg (avoid heavy rotation)

### Step B — INK candidate mask
- bin_inv = adaptive_threshold(gray)  # ink=1
- denoise: open(1-2) then close(1-2) small kernel

### Step C — Hole Punch CORE (topology perforation)
Goal: break long straight grid continuity while keeping local strokes.

Two sub-modes (auto-chosen by paper_profile):
1) MODE_SW (stroke-width protect)
- skeleton = skeletonize(bin_inv)
- dt = distance_transform(bin_inv)
- thickness_on_skel = 2*dt at skeleton
- INK_PROTECT = thickness_on_skel >= percentile(p60~p75)
- expand INK_PROTECT by small dilation (1-2)

2) MODE_PERF (perforation)
- build perforation mask P:
  - sample points on detected grid lines OR periodic lattice
  - punch radius r=1..2 pixels (adaptive by grid spacing)
  - ensure NOT overlapping INK_PROTECT
- apply P to bin_inv to break grid connectivity
NOTE: P must be sparse. Aim break connectivity, not erase.

### Step D — GRID mask extraction
- extract horizontal lines with morph kernel (H large, V small)
- extract vertical lines with morph kernel (V large, H small)
- GRID_MASK = (H_lines OR V_lines)
- GRID_MASK = GRID_MASK minus INK_PROTECT (hard protect)
- optional: remove tiny components in GRID_MASK (noise)

### Step E — Remove + Inpaint (conservative)
- removed = gray with GRID_MASK pixels set to local background estimate
- inpaint 1 pass (small radius)
- produce clean_gray

### Step F — OCR Probe (scoring only)
- run OCR engine on clean_gray or bin_ocr
- collect ocr_probe metrics (no judgement here)

---

## 5) DoD (Definition of Done) – 2 tầng
### Tier A (đủ điều kiện cho Phase01 OCR)
PASS_A if all:
- grid_ratio_after <= grid_ratio_before * (1 - R_min_drop)  (e.g. drop >= 35%)
- ink_ratio_after >= ink_ratio_before * (1 - I_max_loss)    (e.g. loss <= 15%)
- grid_connectivity_break improves (long components reduced)
- glare_ratio <= T_glare_max (else route glare-fix or 4V10)

### Tier B (đủ điều kiện cho Phase01 parse)
PASS_B if:
- ocr_conf >= 0.18 AND digits_count >= 8 AND ops_count >= 3
- valid_equations_count >= 1
- (optional) consistency checks pass on parseable equations

If FAIL_B but PASS_A:
- still forward to Phase01 with note "cleaned_ok_but_ocr_weak"
- allow ROI-level OCR retry

---

## 6) Failure Modes (bắt buộc log reason_code)
- HP-01: pencil_thin_strokes (stroke width too close to grid)
- HP-02: glare_overpower (threshold unreliable)
- HP-03: heavy_skew (deskew fails)
- HP-04: grid_spacing_irregular (periodicity unreliable)
- HP-05: overwriting/erasures (ink blocks fragmented)

Each failure mode maps to routing:
- -> ROI_4V10
- -> retake request (if blur/glare too high)
- -> fallback "no_punch" (avoid damage)

---

## 7) Test Protocol (thực chiến)
Dataset:
- 16 ảnh ô ly hiện tại (IMG_001..016)
- + 10 ảnh mới mỗi tuần, đa dạng bút/ánh sáng
For each image:
- run baseline (no punch) -> record ocr_probe
- run hole_punch v1 -> record metrics, compare
Success criteria:
- PASS_A >= 70% on OLY_DENSE set
- OCR digits/ops improvement median >= 2x
- "ink_loss" median <= 10%
- ZERO cases where punch deletes answer line completely (manual spot check 10%)

No feelings. Only metrics.

---

## 8) Integration (non-breaking)
Hole Punch is a branch called by SignalGate.
Phase01 core logic unchanged.
All outputs logged with trace_id and stage labels.

---

## 9) Next Implementation Files
- phase01_5_hole_punch.py (engine)
- main_debug_hole_punch_v1.py (one-image debug)
- metrics_schema.json (for validator)
