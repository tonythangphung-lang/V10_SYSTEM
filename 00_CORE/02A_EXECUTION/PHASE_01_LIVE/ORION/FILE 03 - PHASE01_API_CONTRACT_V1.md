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
