# PHASE01_TEST_KIT_V1.md
## Bộ kiểm thử Phase 01

---

# 1. Thành phần Test Kit
- 30 ảnh edge-case  
- 10 ảnh chuẩn  
- 10 ảnh borderline  
- 7 JSON chuẩn mẫu  
- Script kiểm thử tự động  
- Schema validator  

---

# 2. Checklist test bắt buộc

### ✔ JSON validity  
### ✔ Schema pass  
### ✔ Error Map đúng  
### ✔ API Contract đúng  
### ✔ Edge-case fail đúng task  
### ✔ Không skip task  
### ✔ Performance < 200ms/task  

---

# 3. Command mẫu
```bash
python3 run_phase01_test.py --input test_images/
```

---

# 4. Output kỳ vọng
```json
{
  "total_tests": 50,
  "passed": 50,
  "failed": 0
}
```
