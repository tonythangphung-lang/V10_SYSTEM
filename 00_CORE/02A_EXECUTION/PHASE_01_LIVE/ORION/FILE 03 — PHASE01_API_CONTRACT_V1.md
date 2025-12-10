# PHASE01_API_CONTRACT_V1.md

### V10 — Phase 01 API Contract
### Orion – Kiến trúc đặc tả pipeline

# 1. MỤC TIÊU

Định nghĩa giao thức API thống nhất giữa 7 TaskLoader trong Phase 01:

Chuẩn hóa input/output JSON

Sử dụng chung trace_id

Quy định retry/timeout

Đảm bảo không có task nào bị hiểu sai

# 2. NGUYÊN TẮC BẤT DI BẤT DỊ

JSON phải hợp lệ tuyệt đối (không dùng ...)

Không được tự ý thêm/bớt field mà không có RFC update.

Tất cả API phải stateless → dựa vào input JSON là đủ.

Mỗi task chỉ được gọi task kế tiếp (không nhảy task).

trace_id đi xuyên suốt toàn pipeline.

# 3. API CHO TỪNG TASK
## 👉 Task01 — /ocr
### Input JSON
```json
{
  "image_id": "img_001",
  "trace_id": "uuid_1234"
}
```
### Output JSON
```json
{
  "blocks": [
    {
      "block_id": "blk_01",
      "type": "text",
      "bbox": { "x": 10, "y": 20, "width": 700, "height": 120 },
      "lines": [],
      "quality_score": 0.87
    }
  ],
  "overall_quality_score": 0.84,
  "next_task": "Task02",
  "trace_id": "uuid_1234"
}
``` 
### Ghi chú:
Full cấu trúc của blocks được mô tả chi tiết trong file JSON_OUTPUT_STANDARD_V10.md

## 👉 Task02 — /crop
### Input JSON
```json
{
  "blocks": [],
  "trace_id": "uuid_1234"
}
```
### Output JSON
```json
{
  "question_region": {
    "x": 10,
    "y": 50,
    "width": 700,
    "height": 200
  },
  "answer_region": {
    "x": 10,
    "y": 260,
    "width": 700,
    "height": 300
  },
  "next_task": "Task03",
  "trace_id": "uuid_1234"
}
```

## 👉 Task03 — /line_seg
### Input JSON
```json
{
  "answer_region": {
    "x": 10,
    "y": 260,
    "width": 700,
    "height": 300
  },
  "trace_id": "uuid_1234"
}
```
### Output JSON
```json
{
  "lines": [
    {
      "line_id": "line_01",
      "text_raw": "",
      "bbox": { "x": 20, "y": 270, "width": 680, "height": 40 }
    }
  ],
  "next_task": "Task04",
  "trace_id": "uuid_1234"
}
```
## 👉 Task04 — /formula_extract
### Input JSON
```json
{
  "lines": [],
  "trace_id": "uuid_1234"
}
```
### Output JSON
```json
{
  "formula_blocks": [
    {
      "id": "fm_01",
      "latex": "\\frac{1}{2}x + 3",
      "confidence": 0.92
    }
  ],
  "next_task": "Task05",
  "trace_id": "uuid_1234"
}
```
## 👉 Task05 — /reasoning
### Input JSON
```json
{
  "formula_blocks": [],
  "trace_id": "uuid_1234"
}
```
### Output JSON
```json
{
  "steps": [
    {
      "step_id": "st_01",
      "extracted_text": "",
      "logic_type": "calculation",
      "confidence": 0.89
    }
  ],
  "next_task": "Task06",
  "trace_id": "uuid_1234"
}
```
## 👉 Task06 — /assessment
### Input JSON
```json
{
  "steps": [],
  "trace_id": "uuid_1234"
}
```
### Output JSON
```json
{
  "score": 0.75,
  "is_correct": false,
  "feedback": "HS làm đúng ý tưởng nhưng sai bước cuối.",
  "next_task": "Task07",
  "trace_id": "uuid_1234"
}
```
## 👉 Task07 — /report
### Input JSON
```json
{
  "score": 0.75,
  "is_correct": false,
  "feedback": "HS làm đúng ý tưởng nhưng sai bước cuối.",
  "trace_id": "uuid_1234"
}
```
### Output JSON
```json
{
  "report_id": "rep_001",
  "student_summary": "Sai bước cuối, nên kiểm tra lại chuyển vế.",
  "teacher_summary": "Bài làm có tiến bộ, sai sót nhỏ.",
  "trace_id": "uuid_1234",
  "status": "DONE"
}
```
# 4. CHÍNH SÁCH RETRY – TIMEOUT – FAILOVER
 Retry

Mỗi task được retry tối đa 2 lần nếu lỗi 5xx.

Timeout

OCR: 12s

Crop: 4s

LineSeg: 5s

Formula: 8s

Reasoning: 10s

Assessment: 6s

Report: 3s

Failover

Nếu lỗi lặp lại → gán human_review_flag = true và kết thúc pipeline.

# 5. QUY TẮC TRUYỀN DỮ LIỆU

trace_id không bao giờ được thay đổi

Output của task trước là input duy nhất của task sau

Không được nhảy task

# 6. VERSIONING
v1.0  – Bản đầu tiên  
v1.1  – Bổ sung quy tắc JSON hợp lệ  
v1.2  – Thêm ví dụ chi tiết và chuẩn hóa dữ liệu  

# 7. KẾT LUẬN

Đây là API Contract chuẩn công nghiệp, bảo đảm:

Không mơ hồ

Không chồng chéo

Không sai JSON

Triển khai được ngay
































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
  "reasons": [...],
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
  "blocks": [
    {
      "block_id": "blk_01",
      "type": "text",
      "lines": [],
      "quality_score": 0.87
    }
  ],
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
