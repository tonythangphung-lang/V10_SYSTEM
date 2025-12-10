# 📄 07_PHASE01_TEST_KIT_V1_FULL.md

Version: 1.0

Module: Phase01 Test Kit

Owner: qa_phase01_team

Status: FINAL

# 1. PURPOSE

Tài liệu này mô tả:

Bộ test-case chuẩn của Phase01

Dùng để kiểm thử Orchestrator và Task00–Task06

Dùng để đảm bảo mọi tình huống thực tế đều được bao phủ

Giảm chi phí debug khi triển khai thật

Test Kit phải chạy được dưới 3 dạng:

Unit Test – kiểm từng task

Integration Test – chạy cả pipeline

Edge Case Test – mô phỏng trường hợp bất thường

# 2. SCOPE
2.1 IN SCOPE

Toàn bộ pipeline Phase01

Tất cả output JSON của từng task

Retry, fail-fast, error_code, next_task

Human_review_flag

Bản đồ lỗi (error_map)

2.2 OUT OF SCOPE

Chấm điểm (Phase02)

Gợi ý sửa (Phase03)

Performance benchmark (được tách riêng)

# 3. TEST DATA REQUIREMENTS

Mỗi test cần có:
```json
{
  "test_id": "TC01",
  "description": "Text mô tả",
  "input": {
    "image_id": "IMG_...",
    "trace_id": "uuid_...",
    "image_base64": "BASE64_STRING",
    "metadata": {}
  },
  "expected_output": {}
}
```

Lưu ý:
Không được dùng [ ... ], "string", "number", hoặc placeholder.

# 4. TASK00 TEST CASES — IMAGE QUALITY GATE
TC00_01 — Ảnh mờ phải bị reject
```json
{
  "test_id": "TC00_01",
  "description": "Reject ảnh mờ quality_score < 0.3",
  "input": {
    "image_id": "IMG_001",
    "trace_id": "uuid_001",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": null,
    "error_code": "E00-03",
    "human_review_flag": false
  }
}
```
TC00_02 — Ảnh nghiêng nhưng đủ tốt → warn
```json
{
  "test_id": "TC00_02",
  "description": "Warn ảnh nghiêng nhưng quality_score >= 0.3",
  "input": {
    "image_id": "IMG_002",
    "trace_id": "uuid_002",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": "task01_ocr",
    "error_code": null
  }
}
```
# 5. TASK01 TEST CASES — OCR
TC01_01 — OCR trả rỗng → retry
```json
{
  "test_id": "TC01_01",
  "description": "OCR output empty → retry",
  "input": {
    "image_id": "IMG_010",
    "trace_id": "uuid_010",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": "E01-01",
    "human_review_flag": true
  }
}
```
TC01_02 — OCR nhận dạng tốt
```json
{
  "test_id": "TC01_02",
  "description": "OCR tốt với confidence cao",
  "input": {
    "image_id": "IMG_011",
    "trace_id": "uuid_011",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": "task02_region_detection",
    "error_code": null
  }
}
```
# 6. TASK02 TEST CASES — REGION DETECTION
TC02_01 — Không tìm thấy region
```json
{
  "test_id": "TC02_01",
  "description": "region = [] thì task02 phải fail",
  "input": {
    "image_id": "IMG_020",
    "trace_id": "uuid_020",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": "E02-01",
    "next_task": null,
    "human_review_flag": true
  }
}
```
TC02_02 — Tìm được region hợp lệ
```json
{
  "test_id": "TC02_02",
  "description": "region detection thành công",
  "input": {
    "image_id": "IMG_021",
    "trace_id": "uuid_021",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": "task03_line_segmentation",
    "error_code": null
  }
}
```
# 7. TASK03 TEST CASES — LINE SEGMENTATION
TC03_01 — segmentation rỗng → retry
```json
{
  "test_id": "TC03_01",
  "description": "Segmentation empty → retry",
  "input": {
    "image_id": "IMG_030",
    "trace_id": "uuid_030",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": "E03-01",
    "human_review_flag": true
  }
}
```
TC03_02 — segmentation đúng
```json
{
  "test_id": "TC03_02",
  "description": "Lines detected OK",
  "input": {
    "image_id": "IMG_031",
    "trace_id": "uuid_031",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": "task04_formula_parsing",
    "error_code": null
  }
}
```
# 8. TASK04 TEST CASES — FORMULA PARSING
TC04_01 — parse fail → retry
```json
{
  "test_id": "TC04_01",
  "description": "normalized_formula = []",
  "input": {
    "image_id": "IMG_040",
    "trace_id": "uuid_040",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": "E04-01",
    "human_review_flag": true
  }
}
```
TC04_02 — parse tốt
```json
{
  "test_id": "TC04_02",
  "description": "AST và LaTeX parse OK",
  "input": {
    "image_id": "IMG_041",
    "trace_id": "uuid_041",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": "task05_reasoning_parsing",
    "error_code": null
  }
}
```
# 9. TASK05 TEST CASES — REASONING PARSING
TC05_01 — reasoning rỗng
```json
{
  "test_id": "TC05_01",
  "description": "reasoning_chain empty",
  "input": {
    "image_id": "IMG_050",
    "trace_id": "uuid_050",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": "task06_assessment_packet_builder",
    "error_code": null
  }
}
```
TC05_02 — reasoning tốt
```json
{
  "test_id": "TC05_02",
  "description": "reasoning_chain đầy đủ",
  "input": {
    "image_id": "IMG_051",
    "trace_id": "uuid_051",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "next_task": "task06_assessment_packet_builder",
    "error_code": null
  }
}
```
# 10. TASK06 TEST CASES — ASSESSMENT PACKET
TC06_01 — packet thiếu dữ liệu → lỗi
```json
{
  "test_id": "TC06_01",
  "description": "Thiếu steps hoặc formula",
  "input": {
    "image_id": "IMG_060",
    "trace_id": "uuid_060",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": "E06-01",
    "next_task": null,
    "human_review_flag": true
  }
}
```
TC06_02 — packet hoàn chỉnh
```json
{
  "test_id": "TC06_02",
  "description": "Assessment packet đủ cấu trúc",
  "input": {
    "image_id": "IMG_061",
    "trace_id": "uuid_061",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": null,
    "next_task": null
  }
}
```
# 11. FULL PIPELINE TESTS
TC_PIPE_01 — pipeline hoàn chỉnh không lỗi
```json
{
  "test_id": "TC_PIPE_01",
  "description": "Ảnh đạt chuẩn → pipeline chạy tới Task06",
  "input": {
    "image_id": "IMG_100",
    "trace_id": "uuid_100",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": null,
    "next_task": null,
    "human_review_flag": false
  }
}
```
TC_PIPE_02 — lỗi ở Task03 → dừng pipeline
```json
{
  "test_id": "TC_PIPE_02",
  "description": "Segmentation fail → pipeline dừng",
  "input": {
    "image_id": "IMG_101",
    "trace_id": "uuid_101",
    "image_base64": "BASE64_FAKE",
    "metadata": {}
  },
  "expected_output": {
    "error_code": "E03-01",
    "next_task": null,
    "human_review_flag": true
  }
}
```
# 12. NOTES

Test Kit phải chạy tự động mỗi lần build.

Mỗi test case có thể map sang Edge Case Library (File 04).

Khi thêm risk hoặc edge-case mới → phải cập nhật Test Kit.

Tất cả expected_output phải đúng format JSON V10_SYSTEM.
