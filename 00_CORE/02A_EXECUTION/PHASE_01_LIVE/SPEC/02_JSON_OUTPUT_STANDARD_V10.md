# 📄 02_JSON_OUTPUT_STANDARD_V10.md

Version: 1.0

Module: Phase01 – JSON Output Standard

Owner: ORION_CORE

Status: FINAL

# 1. PURPOSE

Tài liệu này chuẩn hóa cấu trúc JSON được dùng trong toàn bộ Phase 01:

Làm chuẩn chung cho tất cả Task00 → Task06.

Giảm sai khác giữa các module.

Giúp Orchestrator và Phase 02 đọc dữ liệu ổn định.

Tránh dùng JSON “tùy hứng” mỗi chỗ một kiểu.

# 2. NGUYÊN TẮC CHUNG

Snake_case cho tất cả key:

image_id, trace_id, error_code, quality_level…

JSON phải hợp lệ 100%

Không dùng "string", "number", [...], ... trong ví dụ.

Mỗi list mẫu phải có ít nhất 1 phần tử thật.

Định nghĩa rõ 4 tầng JSON:

Lớp ngoài: image_id, trace_id, payload, next_task, error_code, human_review_flag.

Lớp payload: dữ liệu kỹ thuật của Phase01 (lines, regions, formulas, reasoning…).

Lớp assessment_packet: gói cuối dùng cho Phase02.

Lớp error_map: bản đồ lỗi chuẩn.

Không nhét binary lớn (ảnh) vào JSON

Chỉ dùng image_ref, cropped_image_ref.

# 3. STRUCTURE CHUNG CỦA MỌI TASK

Mọi task trong Phase01 (Task00–Task06) đều có format chung sau khi trả kết quả cho Orchestrator:
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {},
  "next_task": "task01_ocr",
  "error_code": null
}
```

payload: chứa dữ liệu riêng của từng task.

next_task: tên task sẽ được chạy tiếp, hoặc null nếu dừng.

error_code: null nếu task thành công; khác null nếu lỗi.

# 4. STANDARD TOP-LEVEL JSON (SAU KHI KẾT THÚC PHASE 01)

Đây là chuẩn duy nhất mà Phase 02 sẽ đọc:
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {
    "assessment_packet": {
      "steps": [
        "3x + 5 = 11",
        "3x = 6",
        "x = 2"
      ],
      "formula": [
        "3x + 5 = 11"
      ],
      "raw_data": {
        "regions_used": 1,
        "lines_used": 3
      }
    },
    "error_map": {}
  },
  "next_task": null,
  "error_code": null,
  "human_review_flag": false
}
```

Giải thích:

assessment_packet: dữ liệu cuối cùng phục vụ chấm bài.

error_map: bản đồ lỗi từ Phase01 (nếu có).

human_review_flag: cần người xem lại hay không.

# 5. CHUẨN PAYLOAD GIỮA CÁC TASK

payload là object chứa dữ liệu dùng chung dần dần được tích lũy.

5.1. Tầng OCR
```json
{
  "payload": {
    "raw_text": "3x + 5 = 11\nx = 2",
    "tokens": [
      "3x", "+", "5", "=", "11", "x", "=", "2"
    ],
    "ocr_blocks": [
      {
        "text": "3x + 5 = 11",
        "confidence": 0.94,
        "box": [120, 80, 460, 130]
      },
      {
        "text": "x = 2",
        "confidence": 0.91,
        "box": [120, 160, 460, 210]
      }
    ],
    "ocr_confidence": 0.92
  }
}
```
5.2. Tầng Region Detection
```json
{
  "payload": {
    "regions": [
      {
        "region_type": "problem",
        "box": [50, 60, 520, 220],
        "confidence": 0.91
      }
    ],
    "cropped_images": [
      {
        "type": "problem",
        "image_ref": "IMG_001_problem"
      }
    ]
  }
}
```

Ghi chú ENUM (ngoài JSON):

region_type ∈ {"problem", "solution", "note"}.

5.3. Tầng Line Segmentation
```json
{
  "payload": {
    "lines": [
      {
        "line_id": "L1",
        "text": "3x + 5 = 11",
        "box": [120, 80, 460, 130],
        "confidence": 0.94
      },
      {
        "line_id": "L2",
        "text": "x = 2",
        "box": [120, 160, 460, 210],
        "confidence": 0.91
      }
    ]
  }
}
```
5.4. Tầng Formula Parsing
```json
{
  "payload": {
    "normalized_formula": [
      {
        "line_id": "L1",
        "latex": "3x + 5 = 11",
        "ast": {},
        "parse_confidence": 0.87
      }
    ]
  }
}
```
5.5. Tầng Reasoning Parsing
```json
{
  "payload": {
    "reasoning_chain": [
      {
        "step_index": 1,
        "text": "3x + 5 = 11",
        "confidence": 0.85
      },
      {
        "step_index": 2,
        "text": "3x = 6",
        "confidence": 0.88
      },
      {
        "step_index": 3,
        "text": "x = 2",
        "confidence": 0.90
      }
    ]
  }
}
```
# 6. CHUẨN ASSESSMENT_PACKET

Đây là “sản phẩm” cuối của Phase01.
```json
{
  "assessment_packet": {
    "steps": [
      "3x + 5 = 11",
      "3x = 6",
      "x = 2"
    ],
    "formula": [
      "3x + 5 = 11"
    ],
    "raw_data": {
      "regions_used": 1,
      "lines_used": 3
    }
  }
}

```
steps: danh sách từng bước giải (string).

formula: danh sách công thức then chốt.

raw_data: thông tin thống kê, hỗ trợ debug / QA.

# 7. CHUẨN ERROR_MAP

error_map là object chứa thông tin lỗi Phase 01 (nếu có).
Nếu không có lỗi → {}.

Ví dụ khi có lỗi ở Task03 (line segmentation):
```json
{
  "error_map": {
    "phase": "phase01",
    "task": "task03_line_segmentation",
    "error_code": "E03-01",
    "message": "Line segmentation failed.",
    "details": {
      "lines_detected": 0,
      "image_id": "IMG_004"
    }
  }
}
```
# 8. CHUẨN HUMAN_REVIEW_FLAG

Trường này ở top-level để UI và Phase 02 biết có cần người kiểm tra không.

Ví dụ khi có lỗi khó:
```json
{
  "human_review_flag": true
}


Ví dụ khi lỗi “reject sớm vì ảnh mờ” và không cần người chấm:

{
  "human_review_flag": false
}
```
# 9. CHUẨN TOP-LEVEL ERROR OUTPUT

Khi pipeline Phase01 dừng giữa chừng do lỗi bất kỳ task, output phải luôn dạng:
```json
{
  "image_id": "IMG_010",
  "trace_id": "uuid_999",
  "payload": {},
  "next_task": null,
  "error_code": "E03-01",
  "human_review_flag": true
}
```

Không được để payload chứa nửa vời nhiều dữ liệu khó hiểu.

# 10. NOTES

Mọi task Phase 01 bắt buộc tuân chuẩn này.

Phase 02 chỉ dựa trên:

assessment_packet

error_map

error_code

human_review_flag

Khi thay đổi format, phải sửa:

API Contract (File 03)

Orchestrator (File 12)

Test Kit (File 07)

Dataflow Mapping (File 10)
