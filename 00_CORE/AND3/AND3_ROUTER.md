# AND-3 Router & Fusion — Design

## 1. Router rules (priority)
1. If avg_conf >= 0.90 and no confusable tokens -> accept 6A.
2. If avg_conf < conf_threshold OR tokens contain confusable group -> route to symbolic.
3. If geometric anomalies (split/merge bbox) -> route to refinement (TríTâm module).
4. If Kaito filter fails (policy veto) -> human_flag.

## 2. Token fusion (voting)
- Each module outputs tokens with `conf` in [0,1].
- Assign weights:
  - w_grok = 0.4 (fast, robust)
  - w_tritam = 0.35 (symbolic specialist)
  - w_minhtri = 0.25 (orchestrator fallback)
- For each token position:
  - Compute weighted score per candidate character.
  - Accept candidate with max weighted score if score >= fusion_threshold (e.g., 0.6).
  - Else -> mark uncertain -> send to human review queue.

## 3. Fallback ladder
- Level A: 6A -> pass
- Level B: 7A symbolic rules -> pass
- Level C: heuristic corrector (regex, math-normalizers)
- Level D: HumanFlag

## 4. Implementation hints
- Keep router as lightweight function (no heavy models).
- Expose monitoring counters: routed_to_7A, fusion_confidence_hist, human_flag_rate.
