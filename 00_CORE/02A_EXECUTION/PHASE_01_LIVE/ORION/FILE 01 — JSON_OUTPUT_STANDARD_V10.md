# JSON_OUTPUT_STANDARD_V10.md
## Chuẩn JSON duy nhất toàn hệ V10 Phase 01

---

Mọi file JSON đều cần:
- `"image_id"`
- `"trace_id"`
- `"next_task"`
- `"error_code"` (nếu fail)
- Không bao giờ có ký tự lạ hoặc placeholder.

---

### Ví dụ chuẩn:
```json
{
  "image_id": "IMG_1001",
  "trace_id": "uuid_9981",
  "payload": {},
  "next_task": "Task02",
  "error_code": null
}
```
