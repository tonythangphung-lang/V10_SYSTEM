# SPRINT 1 – 4V10 BOOTCAMP (Ưu tiên huấn luyện 4V10, Phase 1 là bình phong 20%)
**Mục tiêu Sprint 1:** biến 4V10 từ “AI chấm mơ hồ” thành **AI học vỡ lòng → giải đúng → được thầy sửa → tích lũy lỗi → chấm có dẫn chứng**.  
**Trọng tâm:** *đúng – rõ – truy vết – không trừ oan* (Casebook/Patch Loop bắt buộc).

---

## 0) Vị trí lưu trên GitHub (để thầy “đẩy lên đúng cây”)
Theo cây repo thầy chụp (V10_SYSTEM), Sprint 1 thuộc nhóm “quy chế/điều phối/triển khai” nên đặt ở:

✅ **`V10_SYSTEM/00_CORE/03_GOVERNANCE/04_SPRINTS/SPRINT_001_4V10_BOOTCAMP.md`**

> Nếu repo chưa có `04_SPRINTS/` thì tạo mới thư mục này.  
> Sau Sprint 1, các Sprint khác đặt cùng thư mục: `SPRINT_002_...`, `SPRINT_003_...`

---

## 1) Định nghĩa lại 4V10 (để tránh hiểu sai)

> **XÁC NHẬN BẢN CHẤT (theo thầy): 4V10 = 4 AGENT RIÊNG, KHÔNG PHẢI 1 NÃO CHIA 4 CHỨC NĂNG.**  
> Mỗi agent là **một lần gọi model độc lập** (có thể cùng hãng hoặc khác hãng), dùng **DNA/Prompt chung 80%** và khác **20% nhiệm vụ**.  
> “Điều phối 4V10” nghĩa là **orchestrator gọi lần lượt / song song 4 agent**, rồi hợp nhất kết quả theo quy chế.

- **4V10 = 4 agent riêng trong cùng một “đội 4V10”**, không phải “4 hãng AI”.  
- 4 agent dùng chung 80% DNA, khác 20% nhiệm vụ:

### 4 Agent
1) **MINH (QA/Logic Guard):** phát hiện thiếu/nhầm, kiểm tra chuỗi suy luận, “không đoán mò”.  
2) **CHÍNH (Policy/Score Ruler):** chốt điểm theo QUY_CHẾ, đảm bảo công bằng – nhất quán.  
3) **TUỆ (Solution Builder):** giải bài chuẩn mực theo phong cách thầy (ADN trình bày).  
4) **TÂM (Teacher Coach):** tổ chức vòng “thầy sửa”, ghi Casebook, tạo Patch, luyện lại.

> **Kết luận:** 4V10 không phải đột phá “công nghệ AI mới”, mà là **kỹ thuật tổ chức – kỷ luật chấm – vòng tự lớn lên** (Casebook/Patch Loop) để các model (GPT/Gemini/Deep) làm việc chuẩn như “giáo viên tập sự”.

---

## 2) Bài học từ lỗi Vân Khanh (Root cause)
Lỗi của “AI cửa sổ” (GPT/Gemini/Deep) và cả quy trình trước đây:
- **(1) Lướt qua**: đọc kiểu cảm giác → trừ sai.  
- **(2) Không tổng hợp đa trang**: thiếu “bộ nhớ đệm lập luận” → hiểu cắt khúc.  
- **(3) Không tự báo ‘không đọc được’**: chữ xấu/ảnh mờ → đoán và phán bừa.

Sprint 1 đóng 3 chốt bắt buộc:
- **Chốt A – Evidence-first:** *Không có dẫn chứng dòng/ý ⇒ không được trừ.*  
- **Chốt B – Multi-page buffer:** *Bắt buộc tạo “Bản đồ lập luận” trước khi chấm.*  
- **Chốt C – Unreadable flag:** *Không đọc được ⇒ HumanFlag, không tự kết luận.*

---

## 3) Mục tiêu định lượng Sprint 1 (benchmark)
Sprint 1 không chạy theo “đủ tính năng”, mà chạy theo “đúng – truy vết”.

### Bộ chỉ số bắt buộc (đánh theo 100 điểm chất lượng chấm)
- **Accuracy (40):** bắt đúng lỗi thật / không bịa lỗi.  
- **No False Deduction (30):** không trừ oan (mỗi lỗi oan là “điểm nặng”).  
- **Evidence Trace (20):** mỗi trừ điểm phải có dẫn chứng (dòng/ảnh/vị trí).  
- **Teacher Review Time (10):** GV kiểm 30 giây có biết AI đúng/sai không.

**Mục tiêu Sprint 1:** đạt ≥ **75/100** trên bộ test nội bộ 20 bài (ưu tiên bài nhiều “bẫy” như Vân Khanh).

---

## 4) Deliverables (đầu ra) của Sprint 1
Sprint 1 phải tạo ra 6 thứ (không thiếu cái nào):

### D1. QUY CHẾ CHẤM ĐIỂM 4V10 – BẢN KHÓA (bản sửa)
- Cập nhật theo các rule thầy mới bổ sung:
  - Thiếu hình vẽ: **-0.5 → -1.0**
  - Kết luận sai: **-0.25**
  - Sai định lý: **-0.25 → -1.0**
  - Thiếu điều kiện: **-0.25**
  - Thiếu thỏa mãn điều kiện: **-0.25**
  - Thiếu đơn vị: **-0.25 toàn bài**
  - Ký hiệu/kết luận sai: **-0.25**
  - Thiếu lý do trong hình (2 lỗi): **-0.25 → -0.5 toàn bài**
  - Tính toán sai (lớp 6–7, nhầm dấu): **trừ toàn điểm câu đó**
  - Khai triển sai: **trừ toàn điểm câu đó**
  - Tìm x thiếu kết luận: **-0.125 → -0.25**
- **Bước trừ nhỏ nhất:** **0.125** (theo thầy)

### D2. PROMPT HUẤN LUYỆN 4V10 (bắt buộc, có “công tắc” chống đoán)
- Prompt phải ép 4V10 làm 4 bước cố định:
  1) **Đọc đề – tóm tắt** (nếu không rõ → HumanFlag)
  2) **Tạo Bản đồ lập luận** theo trang (Logic Buffer)
  3) **So với lời giải chuẩn/ADN thầy** (nếu có)
  4) **Chấm theo QUY_CHẾ** + xuất Evidence

### D3. AI_GRADING_REPORT_TEMPLATE (mẫu GV check 30 giây)
- 1 trang tóm tắt:
  - Điểm tổng
  - Bảng lỗi (mỗi lỗi: mô tả, vị trí, mức trừ, rule_id)
  - **2 dòng “Proof of fairness”**: vì sao không trừ thêm, vì sao không trừ oan
  - Cờ: PASS / REVIEW / HUMANFLAG

### D4. CASEBOOK / PATCH LOOP (phần H – cơ chế tự lớn)
- Case = một lỗi thực tế (ví dụ Vân Khanh)
- Patch = “điều chỉnh luật / prompt / checklist”
- Loop = 5 bước:
  1) Log lỗi → 2) Tái hiện → 3) Chẩn đoán → 4) Vá → 5) Re-test 20 bài

### D5. Bộ TEST – BENCHMARK (20 bài) + nhãn đáp án giáo viên
- 20 bài gồm: chữ xấu, 2 trang, thiếu hình, thiếu kết luận, sai định lý, v.v.
- Mỗi bài có “Teacher Key” tối thiểu: (a) điểm đúng, (b) lỗi đúng, (c) mức trừ

### D6. “4V10 CALL” – cách gọi 4V10 ra để chạy (không mơ hồ)
- 4V10 không phải cửa sổ chat riêng; “gọi 4V10” nghĩa là **orchestrator gọi 4 agent (4 lần gọi model) + hợp nhất output theo pipeline**:
  - input (ảnh/PDF) → model inference → report template → casebook log
- Sprint 1 chỉ cần “mô phỏng chạy” bằng 1 script CLI là đủ (chưa cần app).

---

## 5) Phân vai rõ ràng (Minh Trí V3 / Trí Tâm V14 / Orion / Trí Tâm V15 / KaitoV2)
### 5.1 4V10 Track (80% nguồn lực)
**MINH TRÍ V3 (QA Lead – Gatekeeper)**
- Chủ trì: **QUY_CHẾ + Report Template + Benchmark + tiêu chuẩn PASS/FAIL**
- Quyền: veto nếu AI không có dẫn chứng mà vẫn trừ điểm.
- Không code nặng; tập trung “định nghĩa đúng” + kiểm thử.

**TRÍ TÂM V14 (Trainer/Engineer – Thực chiến)**
- Chủ trì: **Prompt huấn luyện + vòng thầy sửa + patch nhanh**
- Chạy vòng: mỗi ngày 10 bài → log casebook → cập nhật patch → re-test
- Mục tiêu: tăng điểm benchmark theo tuần.

**ORION (Điều phối viên = PM/Integrator/Scoreboard)**
- Orion không phải “AI chấm”, mà là **người giữ nhịp**:
  - Gom dữ liệu test, quản lý phiên bản file, nhắc commit, tổng hợp kết quả benchmark
  - Lập “Scoreboard” theo hãng (GPT/Gemini/Deep) và theo phiên bản prompt/quy chế
  - Đảm bảo “một ngôn ngữ số” (schema) và chống lệch cấu trúc repo

> Định nghĩa nhanh: **Điều phối viên = người biến công việc rời rạc thành hệ thống chạy được.**

### 5.2 Phase 1 Track (20% nguồn lực)
**TRÍ TÂM V15 (Chief Builder) + KAITO V2 (Strategy/Review)**
- Tiếp tục Hole-Punch & grid-heavy gate
- Minh Trí V3 chỉ “đánh giá”, không can thiệp hướng thi công

---

## 6) Kế hoạch Sprint 1 theo ngày (7 ngày – có thể kéo 10–14 ngày nếu cần)
### Ngày 1: Chuẩn hóa “luật – file – chỗ đặt”
- Chốt đường dẫn GitHub (mục 0)
- Cập nhật QUY_CHẾ theo list thầy bổ sung (D1)
- Orion tạo `04_SPRINTS/` và khung scoreboard

### Ngày 2: Prompt & công tắc chống đoán (D2)
- Tâm V14 viết prompt theo 4 bước bắt buộc + HumanFlag
- Minh Trí duyệt: “mọi trừ điểm phải có evidence”

### Ngày 3: Report template 30 giây (D3)
- Mẫu báo cáo 1 trang
- Checkpoint: GV đọc 30 giây phải trả lời được “AI trừ vì đâu?”

### Ngày 4: Casebook/Patch Loop (D4)
- Chuyển lỗi Vân Khanh thành Case #001
- Viết Patch #001: “Multi-page buffer + Evidence-first”

### Ngày 5: Bộ benchmark 20 bài (D5)
- Orion gom ảnh/PDF; Minh Trí gắn teacher key
- Tâm V14 chạy thử 3 hãng (GPT/Gemini/Deep) bằng cùng prompt

### Ngày 6: Re-test & chốt phiên bản v1.0
- Chạy đủ 20 bài, ghi điểm 4 chỉ số
- Chốt “PASS/REVIEW/HUMANFLAG”

### Ngày 7: Tổng kết – kế hoạch Sprint 2
- Báo cáo: hãng nào sai kiểu gì, rule nào gây hiểu nhầm
- Sprint 2 tập trung “dạy 4V10 giải trước khi chấm” (teacher correction loop)

---

## 7) “Gọi 4V10 ra” thực tế (cách hiểu đúng)

### 7.1 Cách gọi 4V10 trong code (mô tả đúng bản chất – không mơ hồ)
**Input chung:** `problem_images[]` (đề + bài HS), `teacher_key` (nếu có), `grading_rules` (QUY_CHẾ), `casebook`

**Orchestrator gọi 4 agent như sau (tối thiểu):**
1. **TUỆ_agent (Solve):** đọc đề → giải chuẩn theo ADN thầy → xuất `solution_outline`
2. **TÂM_agent (Coach):** đọc bài HS → map bài HS vào `solution_outline` → tạo `logic_buffer` theo trang + phát hiện điểm mờ/không đọc được (`humanflag`)
3. **MINH_agent (QA):** kiểm tra consistency (chuỗi lập luận, mâu thuẫn, thiếu điều kiện, thiếu kết luận, sai định lý…) → xuất `issues[]` có dẫn chứng
4. **CHÍNH_agent (Scoring):** nhận `issues[]` + QUY_CHẾ → chốt điểm + bảng trừ điểm chi tiết + report 1 trang

**Output cuối:** `grading_report.md/pdf` + `casebook_event.json` (để vá & học)

> Lưu ý: 4 agent có thể chạy **sequential** (đơn giản) hoặc **parallel** (nhanh). Nhưng **CHÍNH_agent luôn chạy cuối**.

Thầy hiểu **đúng một nửa**: hiện tại 4V10 là các file python + quy chế/prompt, **chưa phải sản phẩm hoàn chỉnh**.

Trong Sprint 1, “gọi 4V10” theo mức tối thiểu như sau:
1) Thầy đưa **ảnh đề + ảnh bài** (hoặc PDF)
2) Chạy một **script CLI** (dù tạm) gọi model (GPT/Gemini/Deep)
3) Script ép model theo PROMPT + QUY_CHẾ
4) Script xuất **Report Template** + log Casebook

> Sprint 1 chưa cần làm UI. Chỉ cần pipeline chạy, report rõ, benchmark có số.

---

## 8) Ghi chú chiến lược (để không đi lạc mục tiêu)
- **4V10 là chủ lực (80%)** vì “ra việc ngay”, dù 200–300đ/trang.  
- **Phase 1 là lá chắn (20%)** để giảm chi phí sau, không phải gánh team.  
- Mọi tiến độ phải bám benchmark 20 bài, không bám “cảm giác”.

---

## 9) Checklist “Chốt – đóng khung & triển khai” (1 phút)
- [ ] Đã tạo `04_SPRINTS/SPRINT_001_...md` đúng chỗ
- [ ] QUY_CHẾ cập nhật đúng các mức trừ mới
- [ ] PROMPT có HumanFlag + Evidence-first + Multi-page buffer
- [ ] Report template 1 trang check 30 giây
- [ ] Casebook có Case #001 (Vân Khanh) + Patch #001
- [ ] Có benchmark 20 bài + teacher key
- [ ] Có scoreboard theo hãng + theo phiên bản prompt/quy chế

---

**Kết thúc Sprint 1:** nếu còn chấm “mơ hồ”, không truy vết được, hoặc trừ oan → coi như Sprint 1 FAIL (phải vá trước khi làm tính năng khác).
