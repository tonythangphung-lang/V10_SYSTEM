# PHASE01_ORCHESTRATOR_SPEC_V2.md

## 1. Header

Title: Phase 01 Orchestrator Specification

Version: 2.0

Phase: 01 – Image to Structured Packet

Owner: phase01_orchestrator_team

Status: LIVE

## 2. Purpose

Tài liệu này định nghĩa hành vi của Orchestrator trong Phase 01:

Điều phối luồng thực thi từ task00 đến task06.

Quản lý trạng thái pipeline, chuyển tiếp next_task.

Quản lý error_code, human_review_flag.

Hợp nhất payload giữa các task theo Dataflow Mapping.

Thực hiện chiến lược fail_fast và retry để tối ưu chi phí.

Orchestrator không xử lý ảnh, không làm OCR, không parse công thức.
Orchestrator chỉ quyết định gọi task nào, khi nào dừng, và trả output cuối cùng cho Phase 02.

## 3. Scope
### 3.1 In scope

Nhận input Phase 01 từ lớp ingestion.

Gọi lần lượt các task:

task00_image_quality_gate

task01_ocr

task02_region_detection

task03_line_segmentation

task04_formula_parsing

task05_reasoning_parsing

task06_assessment_packet_builder

Merge payload giữa các task.

Xử lý quy tắc reject / warn / accept của Task00.

Xử lý error_code từ từng task.

Phát sinh event cho hệ thống observability.

### 3.2 Out of scope

Logic nội bộ bên trong từng task.

Định nghĩa chi tiết JSON của từng task (nằm trong API Contract).

Triển khai hạ tầng queue, worker, hay scaling.

## 4. Input (JSON)

Input này được gửi từ hệ thống ingestion sang Orchestrator khi tạo một phiên xử lý Phase 01.
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "image_base64": "BASE64_STRING",
  "metadata": {
    "device": "Samsung A12",
    "timestamp": "2025-01-01T12:00:00Z",
    "source": "zalo_upload"
  }
}
```

image_id: mã định danh duy nhất cho ảnh.

trace_id: mã định danh duy nhất cho phiên pipeline.

image_base64: nội dung ảnh đã mã hóa base64.

metadata: thông tin thêm phục vụ quan sát và debug.

## 5. Output (JSON)

Output cuối cùng của Orchestrator sau khi pipeline Phase 01 kết thúc (thành công hoặc thất bại).

### 5.1 Trường bắt buộc
```json
{
  "image_id": "IMG_001",
  "trace_id": "uuid_123",
  "payload": {},
  "next_task": null,
  "error_code": null,
  "human_review_flag": false
}
```

payload: chứa assessment_packet, error_map và các trường đã chuẩn hóa cần thiết cho Phase 02.

next_task: luôn là null khi Phase 01 kết thúc.

error_code: null nếu pipeline thành công, hoặc mã lỗi chuẩn nếu dừng giữa chừng.

human_review_flag: TRUE nếu cần người kiểm tra, FALSE nếu không.

### 5.2 Ví dụ output thành công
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
### 5.3 Ví dụ output khi Task00 reject

```json
{
  "image_id": "IMG_002",
  "trace_id": "uuid_456",
  "payload": {},
  "next_task": null,
  "error_code": "E00-03",
  "human_review_flag": false
}
```
### 5.4 Ví dụ output khi task khác lỗi

```json
{
  "image_id": "IMG_003",
  "trace_id": "uuid_789",
  "payload": {},
  "next_task": null,
  "error_code": "E03-01",
  "human_review_flag": true
}
```
## 6. Logic
### 6.1 Task order

Orchestrator luôn gọi task theo thứ tự cố định:

task00_image_quality_gate

task01_ocr

task02_region_detection

task03_line_segmentation

task04_formula_parsing

task05_reasoning_parsing

task06_assessment_packet_builder

Không có cơ chế bỏ qua task. next_task trong output của từng task phải khớp với thứ tự này, ngoại trừ khi có lỗi hoặc Task00 reject.

### 6.2 Task00 quality gate logic

Sau khi gọi Task00, Orchestrator xử lý theo:

Nếu quality_level = "reject":

Gán error_code nhận từ Task00.

Đặt human_review_flag = FALSE.

Không gọi thêm task nào khác.

Trả output cuối cùng.

Nếu quality_level = "warn":

Ghi event task00_warn_suboptimal_image.

Tiếp tục gọi Task01.

Nếu quality_level = "accept":

Không event đặc biệt.

Tiếp tục gọi Task01.

### 6.3 Successful flow

Một pipeline Phase 01 được coi là thành công khi:

Tất cả task từ Task00 tới Task06 chạy xong mà không trả error_code.

Task06 trả next_task = null.

Orchestrator trả error_code = null.

### 6.4 Error handling

Nếu một task trả về error_code khác null:

Orchestrator dừng pipeline.

Ghi event task_fail với task_name và error_code.

Đặt next_task = null.

Đặt human_review_flag:

TRUE nếu lỗi thuộc nhóm cần người kiểm tra theo Risk Matrix.

FALSE nếu lỗi thuộc nhóm reject ngay (ví dụ ảnh mờ ở Task00).

### 6.5 Retry rules

Orchestrator áp dụng retry cho một số task:

task01_ocr: tối đa 1 lần retry nếu lỗi timeout hoặc OCR rỗng.

task03_line_segmentation: tối đa 1 lần retry nếu segmentation confidence thấp.

task04_formula_parsing: tối đa 1 lần retry nếu parsing confidence thấp.

Pseudo logic:

Nếu error_code thuộc nhóm cho phép retry và retry_count < max_retry → gọi lại task.

Nếu vẫn lỗi → dừng pipeline như mục 6.4.

### 6.6 Payload merge rules

Sau mỗi task, Orchestrator merge payload như sau:

Bắt đầu với payload trống {}.

Sau mỗi task, hợp nhất payload mới bằng quy tắc:

Nếu key chưa tồn tại → thêm mới.

Nếu key đã tồn tại và là map → merge theo từng field con.

Không truyền ảnh gốc dưới dạng base64 qua lại giữa các task, chỉ dùng image_ref hoặc cropped_image_ref.

assessment_packet và error_map chỉ được tạo ở Task06.

## 7. Workflow
### 7.1 Step-by-step

Nhận input từ ingestion (mục 4).

Gọi Task00, nhận kết quả quality gate.

Nếu Task00 reject → dừng tại bước này, trả output lỗi.

Nếu Task00 warn hoặc accept → gọi Task01.

Gọi lần lượt các task 01 → 06 theo thứ tự.

Sau mỗi task:

Kiểm tra error_code.

Nếu có lỗi → xử lý theo 6.4.

Nếu không lỗi → merge payload.

Khi Task06 hoàn thành, build output cuối cùng (mục 5).

Gửi output cho Phase 02.

Ghi log và event tương ứng trong hệ thống observability.

### 7.2 Fail-fast workflow

Nếu Task00 đánh giá ảnh không đạt → pipeline dừng ở bước 3.

Không gọi Task01–Task06 trong trường hợp này.

Điều này giúp giảm 20–40 phần trăm chi phí compute cho các ảnh kém chất lượng.

## 8. KPI

Các KPI chính mà Orchestrator phải đạt:

Latency tổng Phase 01

P95 latency ≤ 1200 ms mỗi ảnh.

Tỷ lệ pipeline thành công

Tỷ lệ chạy hoàn tất Task06 mà không lỗi ≥ 95 phần trăm.

Tỷ lệ reject hợp lý của Task00

Tỷ lệ reject đúng (ảnh thực sự không thể xử lý) ≥ 95 phần trăm trong bộ test chuẩn.

Chi phí trung bình mỗi ảnh

Sau tối ưu, chi phí compute trung bình mỗi ảnh giảm tối thiểu 20 phần trăm so với thiết kế ban đầu.

Tỷ lệ retry

Tỷ lệ request phải retry ≤ 10 phần trăm.

## 9. Responsible

orchestrator_backend_team

Triển khai logic gọi task, retry, fail_fast, payload merge.

ml_task_owner_team

Đảm bảo từng task tuân thủ API Contract, trả đúng next_task và error_code.

observability_team

Thu thập event, log, metric từ Orchestrator.

qa_phase01_team

Xây và chạy Test Kit dựa trên spec này.

## 10. Notes

Tài liệu này phải được đọc cùng với:

03_PHASE01_API_CONTRACT_V1.md

10_PHASE01_DATAFLOW_MAPPING_V1.md

11_PHASE01_TASK00_IMAGE_QUALITY_GATE_V1.md

05_PHASE01_OBSERVABILITY_SPEC_V1.md

06_PHASE01_RISK_MATRIX_V1.md

08_PHASE01_ERROR_MAP_V1.md

07_PHASE01_TEST_KIT_V1.md

09_PHASE01_DELIVERY_CHECKLIST_V1.md

Bất kỳ thay đổi nào làm thay đổi thứ tự task, cách xử lý Task00, hoặc format output cuối cùng đều phải cập nhật vào tài liệu này trước khi triển khai.

Mọi JSON ví dụ trong tài liệu đều là JSON hợp lệ, có thể dùng làm mẫu cho unit test.
