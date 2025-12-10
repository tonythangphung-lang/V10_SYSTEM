# PHASE01_API_CONTRACT_V1
(Chuẩn API duy nhất – bắt buộc – cho toàn Phase 01)

**Version:** 1.0  
**Owner:** Orion  
**Scope:** Định nghĩa giao thức API giữa 7 TaskLoader trong Phase 01.  
**Audience:** Trí Tâm (Implementation), Minh Trí (Review), Orion (Architect), Grok (QA).

---

# 1. NGUYÊN TẮC CỐT LÕI
1. Mỗi Task là một micro-function: nhận JSON chuẩn → trả JSON chuẩn.  
2. Không Task nào được phép gọi ngược về Task trước.  
3. Dùng `trace_id` xuyên suốt pipeline.  
4. Timeout mặc định: **3 giây/task**.  
5. Retry rule: **Retry tối đa 1 lần**, chỉ với lỗi hệ thống (500 / OCR crash).  

---

# 2. FLOW PIPELINE (BẤT BIẾN)
**Task00 → Task01 → Task02 → Task03 → Task04 → Task05 → Task06 → END**

---

# 3. API CONTRACT TỪNG TASK

---

## 👉 Task00 — /validate_image  
**Input JSON**
```json
{
  "image_id": "img_001",
  "image_bytes": "...base64...",
  "trace_id": "uuid_1234"
}
```
**Output JSON**
```json
{
  "valid": true,
  "reasons": [],
  "flags": {
    "maybe_not_math": false,
    "too_blurry": false
  },
  "suggested_action": "FORWARD",
  "next_task": "Task01",
  "trace_id": "uuid_1234"
}
```
## 👉 Task01 — /ocr

**Input JSON**
```json
{
  "image_id": "img_001",
  "trace_id": "uuid_1234"
}
```

**Output JSON**:

(chuẩn hóa theo V10 – không được phép cắt bớt)
```json
{
  "blocks": [...],
  "overall_quality_score": 0.84,
  "next_task": "Task02",
  "trace_id": "uuid_1234"
}
```
## 👉 Task02 — /crop
```json
{
  "question_region": {...},
  "answer_region": {...},
  "next_task": "Task03",
  "trace_id": "uuid_1234"
}
```
## 👉 Task03 — /line_seg
```json
{
  "lines_detected": [],
  "next_task": "Task04",
  "trace_id": "uuid_1234"
}
```
## 👉 Task04 — /parse_formula
```json
{
  "formula_raw": "x + 5 = 12",
  "formula_tokens": [...],
  "math_tree": {...},
  "next_task": "Task05",
  "trace_id": "uuid_1234"
}
```
## 👉 Task05 — /reasoning
```json
{
  "deduced_steps": [...],
  "answer": 7,
  "next_task": "Task06",
  "trace_id": "uuid_1234"
}
```
## 👉 Task06 — /assessment
```json
{
  "is_correct": true,
  "score": 1.0,
  "feedback": "Bài làm đúng!",
  "next_task": "END",
  "trace_id": "uuid_1234"
}
```
# 4. VERSIONING RULES

Tăng version khi thay đổi output JSON: v1 → v1.1

Không được thay đổi cấu trúc cũ; chỉ mở rộng.

# 5. TIMEOUT / RETRY POLICY
```yaml
Task	Timeout	Retry
00	    1.5s	0
01	      3s	1
02	    1.5s	0
03	    1.5s	0
04	      2s	0
05	      2s	0
06	      1s	0
```
# 6. ERROR CODE POLICY
Mọi lỗi đều map về file PHASE01_ERROR_MAP_V1.md.
