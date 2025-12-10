📄 PHASE01_ORCHESTRATOR_SPEC_V2 — FULL V10_SYSTEM VERSION

(Đây là bản hoàn chỉnh thầy có thể copy thẳng vào GitHub không sợ lỗi)

# 1. HEADER

title: PHASE 01 ORCHESTRATOR SPECIFICATION

version: 2.0

module: phase01_execution_layer

owner: orchestrator_backend_team

status: LIVE

# 2. PURPOSE

Tài liệu này mô tả toàn bộ hành vi vận hành của Orchestrator trong Phase 01.

Mục đích:

Điều phối pipeline từ task00 đến task06.

Quản lý trạng thái pipeline: chạy – dừng – lỗi.

Kiểm soát next_task, error_code, human_review_flag.

Gộp payload giữa các task theo chuẩn Dataflow Mapping.

Áp dụng chiến lược fail_fast và retry để tối ưu chi phí.

Tạo output chuẩn để chuyển sang Phase 02.

Orchestrator không trực tiếp xử lý ảnh, OCR, parsing hay reasoning.
Orchestrator chỉ quyết định task nào được chạy, khi nào dừng, và trả output cuối cùng.

# 3. SCOPE
3.1 IN SCOPE

Nhận input Phase 01 từ ingestion layer.

Gọi và điều phối lần lượt các task:

task00_image_quality_gate

task01_ocr

task02_region_detection

task03_line_segmentation

task04_formula_parsing

task05_reasoning_parsing

task06_assessment_packet_builder

Xử lý error_code và next_task.

Merge payload incremental sau mỗi task.

Áp dụng retry rule.

Trả output cuối cùng cho Phase 02.

3.2 OUT OF SCOPE

Logic nội bộ bên trong từng task.

Chi tiết API input/output của task (được mô tả riêng trong File 03 – API Contract).

Kết nối hạ tầng queue, load balancing, worker scaling.

# 4. INPUT STRUCTURE

Input mà Orchestrator nhận từ ingestion:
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
# 5. OUTPUT STRUCTURE
5.1 OUTPUT SUCCESS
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
5.2 OUTPUT WHEN TASK00 REJECTS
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
5.3 OUTPUT WHEN OTHER TASK FAILS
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
# 6. WORKFLOW LOGIC
6.1 TASK ORDER

Thứ tự thực thi cố định:

task00_image_quality_gate

task01_ocr

task02_region_detection

task03_line_segmentation

task04_formula_parsing

task05_reasoning_parsing

task06_assessment_packet_builder

Không được bỏ qua task hoặc nhảy task trừ khi pipeline dừng bởi lỗi.

6.2 TASK00 QUALITY GATE LOGIC

Task00 trả về 3 loại trạng thái: accept, warn, reject.

a. Nếu quality_level = "reject":

Pipeline dừng ngay.

Không gọi task nào sau đó.

human_review_flag = false.

Orchestrator trả output lỗi (mục 5.2).

b. Nếu quality_level = "warn":

Ghi event task00_warn_suboptimal_image.

Pipeline vẫn tiếp tục gọi Task01.

c. Nếu quality_level = "accept":

Tiếp tục gọi Task01.

6.3 ERROR HANDLING

Khi bất kỳ task nào trả:

error_code ≠ null


Orchestrator thực hiện:

Dừng pipeline.

Gán next_task = null.

Chọn human_review_flag:

TRUE nếu mã lỗi nằm trong nhóm yêu cầu duyệt người.

FALSE nếu lỗi thuộc nhóm reject ngay (như Task00).

Trả output cuối cùng.

6.4 RETRY RULES

Orchestrator cho phép retry duy nhất 1 lần cho các task:

Task	Số lần retry	Điều kiện
Task01 OCR	1	OCR timeout hoặc OCR rỗng
Task03 Line Segmentation	1	segmentation_confidence < 0.4
Task04 Formula Parsing	1	parse_confidence < 0.5

Pseudo logic chuẩn V10:

if task_error and retryable and retry_count < max_retry:
    retry task
else:
    stop pipeline

# 7. DATAFLOW / PAYLOAD MERGING
7.1 PRINCIPLES

Payload được gộp theo hướng tích lũy.

Không ghi đè dữ liệu trước đó trừ khi cùng key và cần cập nhật.

Không truyền image_base64 giữa các task.

Không truyền file lớn trong payload.

Dùng image_ref hoặc cropped_image_ref để thay thế.

7.2 MERGE RULE

Sau mỗi task:

Lấy payload hiện tại (current_payload).

Lấy payload của task vừa chạy (new_payload).

Merge theo quy tắc:

if key not exists: add
if key exists and is object: merge field-by-field
if key exists and is list: append

# 8. OBSERVABILITY

Các event phải được emit:

Event	Điều kiện kích hoạt
pipeline_start	Khi nhận input từ ingestion
task00_reject_low_quality	Khi quality_level = reject
task00_warn_suboptimal_image	Khi quality_level = warn
task_fail	Khi bất kỳ task nào trả error_code
pipeline_end_success	Khi Task06 hoàn tất và không lỗi
pipeline_end_fail	Khi pipeline dừng bởi lỗi

Sampling logs:

Error logs: 100%

Normal logs: 30–50%

# 9. KPI
KPI	Mục tiêu
Phase01 Latency (P95)	≤ 1200 ms
Success Rate	≥ 95%
Reject Accuracy Task00	≥ 95%
Retry Rate	≤ 10%
Compute Cost Reduction	≥ 20% so với thiết kế ban đầu
# 10. NOTES

Tài liệu này là lõi của toàn bộ Phase01.

Mọi file khác (Dataflow, Error Map, Test Kit…) phải tuân theo logic của Orchestrator.

Chỉ được thay đổi cấu trúc khi có approval từ architect.

Mọi JSON trong tài liệu đều là JSON thực — có thể dùng trực tiếp trong test.
