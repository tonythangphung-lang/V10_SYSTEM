# SPRINT 004 – DEPLOY 4V10 (API + Front-end hooks + log)
**Mục tiêu Sprint 004:** đóng gói 4V10 thành pipeline chạy được: **nhận ảnh → chấm → trả report → log casebook**.

---

## Vị trí lưu trên GitHub
✅ `V10_SYSTEM/00_CORE/03_GOVERNANCE/04_SPRINTS/SPRINT_004_DEPLOY_4V10_API_FRONTEND_LOG.md`

---

## 1) MVP deploy
### 1.1 CLI (bắt buộc)
- `python v10_deploy.py --input <folder_or_pdf> --out <out_dir> --model <gpt|gemini|deep> --mode 4v10`
- Output:
  - `report.md` (theo template)
  - `report.json` (theo schema)
  - `casebook_event.json`

### 1.2 API (khuyến nghị – gắn front-end)
- `POST /grade` → `job_id`
- `GET /grade/{job_id}` → report + status
- `POST /casebook` → ghi case + patch

### 1.3 Front-end hooks
- Upload ảnh/PDF
- Hiển thị report 1 trang
- Nút “Teacher Fix” → gửi patch vào `/casebook`
> Giai đoạn này chưa bắt buộc vẽ trực tiếp lên ảnh; nhưng phải có `evidence_ref` để tương lai vẽ được.

---

## 2) Logging/Observability (BẢN KHÓA)
- model + version prompt + version quy chế
- runtime + cost (nếu có)
- PASS/REVIEW/HUMANFLAG
- số lỗi + teacher overrides

---

## 3) KPI Sprint 004
- 100% job có report.json + report.md
- 0% job mất log casebook_event
- chạy batch 200 bài/ngày (sequential) trên máy thầy

---

## 4) Phân vai
- Orion: PM/Integrator – CLI/API skeleton + job flow + scoreboard deploy
- Trí Tâm V14: prompt pack + casebook write-back + hướng dẫn vận hành
- Minh Trí V3: QA chuẩn output + fail-safe + kiểm soát rủi ro trừ oan
