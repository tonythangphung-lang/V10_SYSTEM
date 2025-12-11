# PHASE01_COST_OPTIMIZATION_V5.md

Bản tối ưu chi phí – thực chiến – sẵn sàng triển khai production  
(Thay thế cho ADDENDUM_V4, giữ lại tinh thần Zero-Cost nhưng có đủ “cách đo – cách làm – cách kiểm chứng”)

---

## 0. MỤC TIÊU BẢN V5

### 0.1. Mục tiêu thực chiến

1. **Giảm chi phí / ảnh xuống mức ≤ 45đ** khi scale (mục tiêu ban đầu)  
2. **Không hi sinh độ chính xác toán học cốt lõi** (đặc biệt với THCS & HSG)  
3. **Không làm pipeline phức tạp thêm > 20% so với V4**  
4. Mọi rule chi phí phải có:
   - Cách đo rõ ràng  
   - Ví dụ minh họa  
   - KPI gắn với test kit

### 0.2. Phạm vi áp dụng

- Chỉ áp dụng cho **Phase01** (Task00–Task06)  
- Áp dụng cho 4 V10 (Chính, Minh, Tuệ, Tâm)  
- Ưu tiên **cấu hình C-mode (giáo viên giỏi, môi trường khó tính)**

---

## 1. KIẾN TRÚC 4 MODE – BẢN SẢN XUẤT

### 1.1. Định nghĩa 4 mode

```json
{
  "mode": "FULL | PRO | FAST | CHEAP"
}
```
FULL:

Dùng khi nghi ngờ lỗi nặng, Case khó, HSG, khi training.

Bật: AI OCR + Full Reasoning + Full Logging.

PRO (mặc định cho giáo viên khó tính / trường top):

OCR: chủ yếu Paddle, AI OCR chỉ khi cần.

Reasoning: selective, dựa trên error_suspected.

Logging: compact + sampling.

FAST (trung tâm / lớp đông / giờ cao điểm):

Cắt bớt reasoning, log ít hơn, bỏ hình minh họa.

CHEAP (scale lớn, bài dễ):

Không AI OCR, reasoning tối giản, chỉ score + lỗi chính.

1.2. Trade-off bảng (để tránh ảo tưởng “free lunch”)
Mode	Cost/ảnh (ước tính)	Độ chính xác target	Độ ổn định	Dùng khi nào?
FULL	3–4× PRO	~99%	Cao	Testing, HSG, case tranh chấp
PRO	1× (baseline)	~97–98%	Cao	C-mode, GV khó tính
FAST	0.7×	~95–96%	TB	Chấm nhanh lớp đông
CHEAP	0.4–0.5×	~92–94%	TB	Bài đơn giản, thống kê lớn

Ghi chú:
Đây là target; con số chính xác sẽ refine qua Test Kit.

2. JSON PROFILE – CHUẨN SẢN XUẤT (CÓ VERSION, CÓ GIỚI HẠN)
2.1. JSON header bắt buộc

Sao chép mã
```json
{
  "json_version": "1.0.0",
  "mode": "PRO",
  "timestamp": "2025-12-11T10:15:23Z",
  "trace_id": "ph1_20251211_000123",
  ...
}
```
json_version: bắt buộc, để backward-compatible.

mode: mode đang dùng (FULL/PRO/FAST/CHEAP).

trace_id: gắn với toàn pipeline Phase01.

2.2. 3 profile: MINIMAL – COMPACT – FULL
json
Sao chép mã
```json
{
  "json_profile": "MINIMAL | COMPACT | FULL",
  "max_size_kb": 6
}
```
MINIMAL (90% use-case, mặc định)
Giữ:

Sao chép mã
```json
{
  "answer": "...",
  "score": 0-10,
  "error_code": "...",
  "human_review": false,
  "mode": "PRO",
  "json_version": "1.0.0"
}
```
COMPACT (8–9% case, khi nghi ngờ lỗi)
Thêm:
Sao chép mã
```json
{
  "reasoning_summary": "HS cộng sai 2 + (-3) = 1 thay vì -1.",
  "key_steps": [
    "Nhận đề: 2 + (-3)",
    "Áp dụng: a + (-b) = a - b",
    "2 - 3 = -1"
  ],
  "debug_flags": {
    "ocr_low_conf": false,
    "pattern_mismatch": true
  }
}
```
FULL (1–2% case, phục vụ debug/team phát triển)
Thêm toàn bộ:

Sao chép mã
```json
{
  "full_reasoning_trace": "...",
  "intermediate_states": [...],
  "raw_ocr_blocks": [...],
  "math_tree": { ... }
}
```
Quy tắc:

MINIMAL dùng cho CHEAP, FAST.

PRO dùng COMPACT cho case nghi ngờ.

FULL chỉ bật cho FULL mode + sampling.

3. OCR COST CONTROL – THỰC CHIẾN
3.1. Mặc định: PaddleOCR
   
Sao chép mã
```json
{
  "ocr_engine_default": "PADDLE",
  "ocr_engine_ai": "AI_OCR_V10"
}
```
3.2. Khi nào bật AI OCR?
Định nghĩa lại có thể đo được:

Sao chép mã
```json
{
  "ocr_ai_trigger": {
    "paddle_confidence_avg": "< 0.80",
    "math_density": "> 0.40",
    "geometry_present": true
  }
}
```
paddle_confidence_avg:

tính trung bình confidence của các token (0–1).

math_density:

số token toán / tổng token (>, < 1).

geometry_present:

flag true nếu detect từ: Δ, ∠, ∥, ⊥, “tam giác”, “đối đỉnh”, “so le trong”…

BỎ điều kiện grade >= 8 vì không phản ánh chất lượng chữ.

3.3. Pseudo-code thực chiến
python
Sao chép mã
def should_use_ai_ocr(paddle_tokens, meta):
    conf_avg = avg([t.conf for t in paddle_tokens])
    math_density = calc_math_density(paddle_tokens)
    geometry_present = detect_geometry(paddle_tokens)

    if conf_avg < 0.80 and (math_density > 0.40 or geometry_present):
        return True
    return False
4. REASONING COST CONTROL – BẢN THỰC CHIẾN
4.1. Skip full reasoning – bản tinh chỉnh (V4 upgrade)
Chỉ skip trong ĐẠI SỐ đơn giản, không áp dụng cho hình.

Sao chép mã
```json
{
  "skip_reasoning_if": {
    "solution_lines": "<= 1",
    "pattern_match": true,
    "arithmetic_simple": true,
    "no_error_signal": true,
    "is_geometry": false
  }
}
```
pattern_match:

so khớp với 1 trong các pattern chuẩn (từ ngân hàng mẫu).

arithmetic_simple:

chỉ phép cộng/trừ nhân/chia số nguyên, không hệ phương trình, không căn, không phân số.

no_error_signal:

không có pattern “HS hay sai” (VD: cộng 2 số âm sai, đổi dấu nhầm).

4.2. Trigger full reasoning

Sao chép mã
```json
{
  "trigger_full_reasoning_if": {
    "human_review": true,
    "error_suspected": true,
    "pattern_deviation": "> 0.25",
    "is_geometry": true
  }
}
```
pattern_deviation:

đo bằng Levenshtein / pattern template (0–1).

is_geometry = true ⇒ luôn vào full reasoning (hình học không được phép skip).

5. TOKEN CAP & TIME CAP – CÓ TEST
5.1. Tham số
   
Sao chép mã
```json
{
  "reasoning_budget": {
    "max_tokens": 480,
    "max_latency_ms": 380
  }
}
```
5.2. Quy tắc thực chiến
Nếu bài thuộc “đề dài, nhiều bước” (phát hiện từ số dòng > 10, pattern phức tạp):
→ Cho phép nâng tạm max_tokens lên 650 nhưng phải bật perf_flag = 1.

Nếu quá max_latency_ms nhưng chưa ra kết quả:
→ Trả COMPACT reasoning + bật timeout_flag = 1 + gắn human_review = true.

5.3. Test yêu cầu
Test kit phải có tối thiểu 20 bài dài để đo xem 480 token có đủ không.

Nếu CER/WER giảm > 2% khi hạ token từ 650 → 480:
→ CẤM hạ, phải xem lại budget.

6. AUTO MODE SWITCH – THỰC SỰ DÙNG ĐƯỢC
6.1. Input cho mode-switch
   
Sao chép mã
```json
{
  "mode": "PRO",
  "image_quality": "low | medium | high",
  "load_peak": true,
  "user_segment": "C_MODE | NORMAL",
  "error_rate_trailing": 0.07
}
```
6.2. Precedence (thứ tự ưu tiên) – RẤT QUAN TRỌNG
User segment (C_MODE)

Nếu user_segment = C_MODE → không bao giờ xuống CHEAP.

Chỉ cho phép: PRO ↔ FULL ↔ FAST.

Image quality = LOW

Nếu ảnh xấu: không cho CHEAP/FAST, chỉ PRO/FULL.

Error_rate_trailing > 0.08

Nếu lỗi tăng: tự động đẩy lên PRO/FULL bất kể load.

Load_peak = true

Chỉ khi 1–3 OK thì mới được chuyển: PRO → FAST.

7. LOGGING & SAMPLING – KHÔNG LÃNG PHÍ, KHÔNG MÙ
   
7.1. Nguyên tắc
Không log full 100% (tốn tiền & khó xem).

Không sampling mù (bỏ mất lỗi hiếm nhưng nguy hiểm).

Ưu tiên log case:

```C_MODE

error_code ≠ OK

human_review = true

timeout_flag = 1
```
7.2. Strategy

Sao chép mã
```json
{
  "logging_policy": {
    "base_sampling_rate": 0.10,
    "error_sampling_rate": 0.80,
    "c_mode_sampling_rate": 0.60
  }
}
```
Bình thường: log ~10% bài (random).

Nếu lỗi: log 80%.

Nếu C-mode: log 60%.

8. KPI V5 + CÁCH ĐO (KHÁC V4: CÓ TEST)
KPI	Target V5	Cách đo
Cost/ảnh	≤ 45đ	Tính tổng token + compute / số ảnh, trên 10k ảnh thực
AI OCR Usage	< 15%	Đếm số ảnh gọi AI OCR / tổng ảnh
Full Reasoning Usage	< 18%	Số bài bật full reasoning / tổng bài
Reject đúng Task00	≥ 92%	So pipeline vs giáo viên, trên 500 ảnh xấu
Retry Rate	< 3%	Số pipeline chạy lại / tổng pipeline
Timeout Rate	< 1.5%	Số bài vượt max_latency_ms / tổng bài
C-Mode Satisfaction	≥ 4.5/5	Survey ẩn danh giáo viên pilot

Lưu ý:
V5 không chốt KPI “từ trên trời”, mà gắn với Test Kit cụ thể.

9. SAMPLE SCENARIO – CHẠY XUYÊN SUỐT (ĐỂ TRÍ TÂM TEST)

9.1. Đề bài ví dụ

Ảnh chụp vở ô ly, đề:

“Tính: 2 + (-3)”

HS viết lời giải:

2 + (-3) = -1

Thông số đo được:

image_quality = "medium"

paddle_confidence_avg = 0.91

math_density = 0.65

geometry_present = false

pattern_match = true

arithmetic_simple = true

9.2. Mode & profile

mode = "PRO"

json_profile = "MINIMAL" (vì case đơn giản)

9.3. Kết quả JSON_MINIMAL

Sao chép mã

```json
{
  "json_version": "1.0.0",
  "mode": "PRO",
  "answer": -1,
  "score": 10,
  "error_code": "OK",
  "human_review": false,
  "timeout_flag": false
}
```
9.4. Case nghi ngờ lỗi (Học sinh sai)
Nếu HS viết: 2 + (-3) = 1

pattern_match = false

error_suspected = true

Bật reasoning full.

json
Sao chép mã

```json
{
  "json_version": "1.0.0",
  "mode": "PRO",
  "answer": 1,
  "score": 0,
  "error_code": "WRONG_SIGN",
  "reasoning_summary": "HS tính 2 + (-3) = 1 thay vì -1.",
  "human_review": false
}
```
10. CHECKLIST SẢN XUẤT – V5 (CHO TRÍ TÂM THỰC CHIẾN)
Implement đủ 4 mode: FULL, PRO, FAST, CHEAP.

Thêm json_version vào mọi output.

Thực hiện OCR AI Trigger theo rule mới (confidence + math_density + geometry).

Áp dụng Skip Reasoning V5 (có is_geometry, arithmetic_simple).

Gắn max_tokens + max_latency_ms + xử lý đúng timeout.

Code Auto Mode Switch theo precedence đã định.

Logging theo logging_policy (base/error/C-mode).

Đo KPI trên ít nhất 10.000 ảnh trước khi coi là stable.

Test riêng 500 ảnh xấu để validate Reject Task00.

Nếu KPI Cost/ảnh > 45đ hoặc Error Rate tăng > 2% → rollback cấu hình, không được cố chấp.

11. KẾT LUẬN BẢN V5
Bản V5 giữ tinh thần V4 nhưng:

Bớt nói chung, tăng phần đo & làm.

Bớt khẩu hiệu, tăng pseudo-code & ví dụ.

Không chỉ nói “tiết kiệm” mà chỉ rõ tiết kiệm bằng gì và test ra sao.

Đây là bản mà Trí Tâm có thể dựa vào để triển khai,
không cần đoán ý Orion, không sợ bị nói “ngu công nhân”.

Về phía Orion:

Có thể dùng V5 làm bản chuẩn để update lại “V4 addendum”

Nếu muốn viết lại giọng Orion, chỉ cần giữ logic V5 rồi đổi giọng.
