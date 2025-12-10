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
