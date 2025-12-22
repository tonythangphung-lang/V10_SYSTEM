# Phase01 — KMD Drill Report (V1)

## Goal (72h)
Reverse Phase01 grid-oly bottleneck: revive peaks/lines; route dense grid to 4V10; get OCR signal on non-dense.

## Run command
python main_debug_kmd_v1.py --img_dir "D:\V10_SYSTEM\sample_images" --out_dir ".\output"

## KPI definitions (per image)
- grid_ratio: 0..1 (how dominant grid lines are)
- ink_ratio: 0..1 (how much foreground ink remains after binarize)
- peaks_count: integer (projection peaks after gridkill)
- lines_detected: integer (Hough line segments count)
- ocr_conf: 0..1 (mean word confidence / 100) [None if OCR unavailable]
- digits: count of 0-9 in OCR text
- ops: count of + - * / ( ) in OCR text
- eq: count of '='
- math_score: heuristic = min(1, (digits/12)*0.55 + (ops/6)*0.35 + (eq>0)*0.10)
- decision: PASS_PHASE1 | OLY_DENSE_ROUTE_4V10 | RECAPTURE

## DoD V1
PASS_PHASE1 if:
- (peaks_count > 10 OR lines_detected >= 8)
- ocr_conf >= 0.20
- digits >= 8 AND ops >= 3

ROUTE_4V10 if:
- grid_ratio >= 0.55 (dense) AND ink_ratio >= 0.01  (still has ink)

RECAPTURE otherwise.

## What to check after run
1) output/summary.json and output/IMG_xxx.json
2) output/debug_images/* (orig, mask, nogrid, bin)
3) Count PASS images. Need >= 5/16.

## Next branch-kill rule
If a branch doesn’t improve PASS count after 2 tweaks => kill branch.
Priority: keep ink > kill grid > OCR.
