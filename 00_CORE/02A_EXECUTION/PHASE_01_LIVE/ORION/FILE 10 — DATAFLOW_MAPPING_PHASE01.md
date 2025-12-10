# DATAFLOW_MAPPING_PHASE01.md
## Bản đồ luồng dữ liệu Task00 → Task06

---

# 1. Mappings
```json
{
  "Task00_to_Task01": {
    "valid": "required",
    "orientation": "required",
    "quality_score": "required"
  },
  "Task01_to_Task02": {
    "blocks": "required",
    "overall_quality_score": "optional"
  },
  "Task02_to_Task03": {
    "question_region": "required",
    "answer_region": "required"
  },
  "Task03_to_Task04": {
    "lines": "required"
  },
  "Task04_to_Task05": {
    "formulas": "required"
  },
  "Task05_to_Task06": {
    "reasoning_chain": "required"
  }
}
```

---

# 2. Luật chung
- Không đổi tên trường.  
- Không được xóa trường từ task trước.  
- Task sau phải validate task trước.  

---

# 3. Kết luận
Bản đồ này đảm bảo thi công không sai lệch.  
