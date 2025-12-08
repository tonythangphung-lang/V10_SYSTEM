# V10_PIPELINE_IO_MAP.md
# BẢN ĐỒ INPUT/OUTPUT TOÀN HỆ 02A

## 1. TỪ ẢNH GỐC → OCR
**Input:**  
- `image_raw` (JPEG/PNG từ Zalo, camera)

**Output:**  
```json
{
  "image_id": "...",
  "blocks": [
    {
      "block_id": "b1",
      "bbox": [x,y,w,h],
      "text_raw": "..."
    }
  ]
}
2. OCR → CROP

Input: output từ OCR

Output:

image_crops[] (1 ảnh / 1 câu / 1 khu vực lời giải)

3. CROP → LINE SEG

Input: image_crops[]

Output:

{
  "lines": [
    {
      "line_id":"L1",
      "bbox":[...],
      "text":"x - 5 = 3",
      "order":1
    }
  ]
}

4. LINE SEG → FORMULA PARSER

Input: mảng lines[]

Output:

{
  "steps": [
    {
      "step_id":"S1",
      "latex":"x - 5 = 3",
      "line_ref":"L1"
    }
  ]
}

5. FORMULA → REASONING

Input: steps[]

Output:

{
  "reasoning_steps": [
    {
      "step_id":"S1",
      "explanation":"Chuyển -5 sang vế phải thành +5",
      "valid":true,
      "rule_code":"R11"
    }
  ]
}

6. REASONING → ASSESSMENT

Input: reasoning_steps[]

Output:

{
  "score": 8.5,
  "max_score":10,
  "errors_found": [
    {"error_id":"E302","step_ref":"S3"}
  ],
  "overall_judgement":"good_but_careless"
}

7. ASSESSMENT → VISUALIZATION (P02)

Input: reasoning_steps[] + errors_found[]

Output:

Overlay JSON

overlay.png

8. ASSESSMENT → TEACHER REPORT (P03)

Input:

score

errors_found

reasoning_steps

Output:

{
  "summary":"",
  "key_errors":[],
  "strengths":[],
  "weaknesses":[]
}

9. TEACHER REPORT → STUDENT FEEDBACK (P04)

Input: Teacher report + ERROR_CATALOG

Output:

{
  "student_feedback": {
    "praise":"",
    "main_issue":"",
    "advice":"",
    "motivation":""
  }
}

10. STUDENT FEEDBACK → PLANNER & DASHBOARD

Planner dùng: lỗi lặp + topic

Dashboard dùng: thống kê lớp, cá nhân

11. TOÀN BỘ → PHASE 05 (LIFELONG, SELF-HEALING,…)

Phase 05 KHÔNG sửa IO format, chỉ:

học lại pattern lỗi

tinh chỉnh confidence

gợi ý nâng cấp rule
