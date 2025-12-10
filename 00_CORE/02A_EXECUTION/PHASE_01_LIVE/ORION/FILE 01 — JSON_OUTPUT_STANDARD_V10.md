✅ FILE 01 — JSON_OUTPUT_STANDARD_V10.md

(Chuẩn JSON đầu ra duy nhất cho toàn hệ thống Phase 01)
# JSON_OUTPUT_STANDARD_V10
**Version:** 1.0  
**Owner:** Orion  
**Scope:** Chuẩn hóa toàn bộ output JSON của 7 TaskLoader trong Phase 01.  
**Mục tiêu:**  
- Tất cả output đều thống nhất.  
- Không để Trí Tâm suy đoán.  
- Đảm bảo chạy được trong môi trường production.  

---

# 1. NGUYÊN TẮC BẤT BIẾN (NON-NEGOTIABLE RULES)

1. JSON **luôn nằm trong code block**  
   ```json
   {
     "key": "value"
   }
   ```
Dùng snake_case cho toàn bộ key.

Không viết comment trong JSON.

Không trộn Markdown vào JSON.

Mọi output phải có trường:

next_task

error_codes (có thể rỗng)

trace_id (để tracking pipeline)

# 2. CẤU TRÚC CHUẨN CHO MỌI TASK PHASE 01

Tất cả 7 task phải tuân theo schema tổng quát này:
```json
{
  "trace_id": "uuid_1234",
  "task_id": "Task01",
  "input_image_id": "img_001",
  "output": {},
  "error_codes": [],
  "next_task": "Task02"
}
```



