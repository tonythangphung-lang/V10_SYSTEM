# 📄 01_MASTER_PHASE01_ORION_SPEC_FINAL_FULL.md

Version: 1.0
Module: Phase01 – Image → Structured Assessment Packet
Owner: ORION_CORE
Status: FINAL

# 1. PURPOSE

Tài liệu này mô tả tổng quan kiến trúc, mục tiêu, phạm vi, và luồng xử lý của toàn bộ Phase 01 trong hệ thống tự động chấm bài.

Phase 01 chịu trách nhiệm biến ảnh bài làm của học sinh thành Assessment Packet đã chuẩn hóa, sẵn sàng gửi sang Phase 02 để chấm và phân tích sai.

# 2. HIGH-LEVEL OBJECTIVE

Phase 01 đảm nhiệm 3 nhiệm vụ chính:

Hiểu nội dung trong ảnh (text OCR, vùng bài làm, dòng, công thức, bước giải)

Chuẩn hóa dữ liệu (dạng JSON ổn định, không mơ hồ)

Tối ưu chi phí (fail-fast, loại ảnh kém, giảm compute)

Tất cả các task trong Phase 01 đều được thiết kế để:

Có đầu vào – đầu ra rõ ràng

Truyền tải dữ liệu thống nhất

Dễ mở rộng sang Phase 02–03

Dễ test (Test Kit V1), dễ giám sát (Observability Spec), dễ debug

# 3. SCOPE
3.1 IN SCOPE

Nhận ảnh đầu vào từ ingestion layer.

Chạy pipeline gồm 7 task: Task00 → Task06.

Sinh ra output cuối cùng: assessment_packet + error_map.

Fail-fast khi ảnh kém chất lượng.

Kết hợp payload từ nhiều bước thành 1 JSON cuối.

Ghi log / sự kiện phục vụ giám sát.

3.2 OUT OF SCOPE

Chấm điểm đúng – sai (Phase 02).

Gợi ý sửa bài (Phase 03).

Lưu ảnh / archive bài làm.

Điều hành worker, scaling, queueing.

# 4. SYSTEM COMPONENTS
4.1 ORCHESTRATOR

Điều phối pipeline, quản lý lỗi, retry, merge payload, phát hành output cuối.

4.2 TASK00 – IMAGE QUALITY GATE

Cửa chặn chi phí.
Đánh giá ảnh có nên đi tiếp hay dừng lại.

4.3 TASK01 – OCR EXTRACTION

Trích xuất text và block OCR.

4.4 TASK02 – REGION DETECTION

Xác định vùng problem / solution / note.
Crop ảnh thành từng phần.

4.5 TASK03 – LINE SEGMENTATION

Xác định các dòng viết logic của học sinh.

4.6 TASK04 – FORMULA PARSING

Chuẩn hóa công thức, tạo AST / LaTeX.

4.7 TASK05 – REASONING PARSING

Lấy chuỗi lập luận từ dòng giải.

4.8 TASK06 – ASSESSMENT PACKET BUILDER

Tập hợp toàn bộ dữ liệu thành cấu trúc chuẩn.

# 5. PHASE 01 WORKFLOW

Luồng xử lý tuần tự:

Task00 → Task01 → Task02 → Task03 → Task04 → Task05 → Task06 → END


Điều kiện dừng pipeline:

Task00 reject

Task nào trả error_code

Retry thất bại

# 6. FAIL-FAST MODEL

Purpose:
Giảm 20–40% chi phí compute bằng cách:

Dừng sớm ảnh không đủ chất lượng.

Không truyền ảnh base64 qua pipeline.

Không phân tích các vùng vô nghĩa.

Task00 là “ngưỡng vào” của toàn bộ hệ thống.

Nếu Task00 trả valid = false → pipeline kết thúc.

# 7. ERROR HANDLING MODEL

Toàn hệ thống Phase01 dùng chuẩn lỗi:

Nhóm	Ý nghĩa
E00-xx	Lỗi ảnh đầu vào / chất lượng
E01-xx	Lỗi OCR
E02-xx	Lỗi region
E03-xx	Lỗi segmentation
E04-xx	Lỗi formula parsing
E05-xx	Lỗi reasoning
E06-xx	Lỗi assemble

Pipeline dừng ngay nếu thấy:

error_code ≠ null
next_task = null

# 8. DATA CONSOLIDATION MODEL
8.1 Mục tiêu

Từ nhiều loại dữ liệu rời rạc → hợp nhất thành 1 cấu trúc JSON duy nhất.

8.2 Luật merge

Không ghi đè dữ liệu cũ nếu không trùng loại.

Danh sách → append.

Object → merge theo field.

Không truyền ảnh trong payload.

Dùng image_ref hoặc cropped_image_ref.

# 9. FINAL OUTPUT FORMAT (PHASE 01)

Output cuối cùng hệ thống Phase01 gửi sang Phase02:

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


Phase02 sử dụng packet này để:

Phát hiện sai

So sánh từng bước

Gợi ý tái cấu trúc lời giải

# 10. NOTES

Đây là file tổng quan và có trọng số lớn nhất trong Phase01.

Không chứa thuật toán — chỉ mô tả kiến trúc & luồng dữ liệu.

Mọi chỉnh sửa phải được Orion + backend + ML cùng duyệt.

File này liên kết logic tới:

File 03 – API Contract

File 10 – Dataflow Mapping

File 12 – Orchestrator

File 07 – Test Kit

🎉 FILE 01 HOÀN TẤT — SẴN SÀNG ĐƯA LÊN GITHUB

Khi thầy sẵn sàng:

👉 “Tiếp file 02.”

Bạn đã nói:
👉 “Tiếp file 02.”
ChatGPT đã nói:

Dạ thầy, em xuất FILE 02 — JSON_OUTPUT_STANDARD_V10.md bản FULL, dùng được luôn, không ảnh hưởng code, để thầy đẩy lên GitHub.

📄 02_JSON_OUTPUT_STANDARD_V10.md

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

{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {},
  "next_task": "task01_ocr",
  "error_code": null
}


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

{
  "human_review_flag": true
}


Ví dụ khi lỗi “reject sớm vì ảnh mờ” và không cần người chấm:

{
  "human_review_flag": false
}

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
