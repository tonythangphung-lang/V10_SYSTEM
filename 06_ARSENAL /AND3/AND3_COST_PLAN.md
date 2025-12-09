# Cost & Timeline (estimates, local currency VND assumed)

## Goal: Minimal deployable AND-3 for Task01/03

A) **Budget 20M (lean MVP)** — deliverable in ~30–45 days
- Use open-source 6A (tesseract/easyocr): 0
- 7A LITE: rule-based + small Transformer-lite (distil) / or just heuristics: 6M
- Integration & router + API + simple frontend: 6M
- Testing + dataset labeling (small, 3k lines): 4M
- Contingency & infra first month (cloud cpu): 4M

B) **Budget 40M (improved)** — deliverable in ~45–75 days
- Replace 7A LITE with fine-tuned small transformer (training & GPU): +10M
- Add model server + quantized ONNX pipeline: +6M
- More labeled data (10k lines) + quality assurance: +4M
- Additional monitoring & rollout (SLA): +0-5M extra

## Recommendation
Start with 20M MVP. If signups/feedback strong, invest extra 20M to reach market-grade robustness (40M total).
