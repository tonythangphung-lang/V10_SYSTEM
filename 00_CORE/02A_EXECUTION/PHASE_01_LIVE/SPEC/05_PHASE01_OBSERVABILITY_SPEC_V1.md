# 📄 05_PHASE01_OBSERVABILITY_SPEC_V1_FULL.md

Version: 1.0

Module: Phase01 Observability

Owner: observability_team

Status: FINAL

# 1. PURPOSE

Tài liệu này định nghĩa:

Các event cần được emit trong Phase01.

Log format thống nhất cho toàn hệ thống.

Metric phục vụ giám sát hiệu năng & chi phí.

Chuẩn trace_id / image_id cho pipeline.

Quy tắc sampling để tránh tăng chi phí lưu trữ.

Mục tiêu: đảm bảo Phase01 có thể được giám sát đầy đủ, debug nhanh và đo đạc chi phí chính xác.

# 2. SCOPE
2.1 IN SCOPE

Mọi event của Orchestrator và Task00–Task06.

Log request/response của từng task.

Log retry, fail-fast, reject.

Metric latency và confidence.

2.2 OUT OF SCOPE

Logging của hệ thống Phase02/Phase03.

Lưu trữ ảnh như binary (được xử lý ở nơi khác).

Hệ thống BI hoặc dashboard ngoài Observability.

# 3. IDENTIFICATION

Mọi pipeline Phase01 phải có 2 mã:

trace_id – định danh phiên xử lý duy nhất.

image_id – định danh ảnh đầu vào.

Tất cả event, log, metric đều bắt buộc gắn cả hai.

Ví dụ:

{
  "trace_id": "uuid_123",
  "image_id": "IMG_001"
}

# 4. EVENT MODEL

Phase01 phát ra 9 loại event chuẩn hóa.

4.1 pipeline_start
```json
{
  "event": "pipeline_start",
  "trace_id": "uuid_123",
  "image_id": "IMG_001",
  "timestamp": "2025-01-01T12:00:00Z"
}
```
4.2 task_start
```json
{
  "event": "task_start",
  "task": "task02_region_detection",
  "trace_id": "uuid_123",
  "image_id": "IMG_001",
  "timestamp": "2025-01-01T12:00:01Z"
}
```

4.3 task_end
```
{
  "event": "task_end",
  "task": "task02_region_detection",
  "duration_ms": 108,
  "status": "success",
  "trace_id": "uuid_123",
  "image_id": "IMG_001",
  "timestamp": "2025-01-01T12:00:01Z"
}
```
4.4 task_fail
```json
{
  "event": "task_fail",
  "task": "task03_line_segmentation",
  "error_code": "E03-01",
  "trace_id": "uuid_123",
  "image_id": "IMG_001",
  "timestamp": "2025-01-01T12:00:02Z"
}
```
4.5 task_retry
```json
{
  "event": "task_retry",
  "task": "task01_ocr",
  "retry_count": 1,
  "reason": "ocr_empty",
  "trace_id": "uuid_123",
  "image_id": "IMG_001"
}
```
4.6 task00_reject_low_quality
```json
{
  "event": "task00_reject_low_quality",
  "quality_score": 0.12,
  "orientation": 37.5,
  "trace_id": "uuid_123",
  "image_id": "IMG_002"
}
```
4.7 task00_warn_suboptimal_image
```json
{
  "event": "task00_warn_suboptimal_image",
  "quality_score": 0.42,
  "orientation": 19.0,
  "trace_id": "uuid_321",
  "image_id": "IMG_007"
}
```
4.8 pipeline_end_success
```json
{
  "event": "pipeline_end_success",
  "duration_ms": 736,
  "trace_id": "uuid_123",
  "image_id": "IMG_001"
}
```
4.9 pipeline_end_fail
{
  "event": "pipeline_end_fail",
  "error_code": "E04-01",
  "trace_id": "uuid_888",
  "image_id": "IMG_005"
}

# 5. LOGGING MODEL

Có 3 loại log:

5.1 request_log (ghi input của mỗi task)
```json
{
  "log_type": "task_request",
  "task": "task04_formula_parsing",
  "trace_id": "uuid_123",
  "image_id": "IMG_001",
  "payload_size": 1120
}
```
5.2 response_log (ghi output của mỗi task)
{
  "log_type": "task_response",
  "task": "task04_formula_parsing",
  "trace_id": "uuid_123",
  "image_id": "IMG_001",
  "status": "success",
  "error_code": null
}
```
5.3 error_log
```json
{
  "log_type": "error",
  "task": "task04_formula_parsing",
  "error_code": "E04-01",
  "message": "Formula parsing failed.",
  "trace_id": "uuid_123",
  "image_id": "IMG_001"
}
```
# 6. METRIC MODEL

Hệ thống phải ghi lại các metric sau:

6.1 Task Latency (ms)

task00_latency_ms

task01_latency_ms

…

task06_latency_ms

6.2 Pipeline Latency

phase01_latency_p95

phase01_latency_avg

6.3 OCR Metrics

ocr_confidence_avg

ocr_failure_rate

6.4 Region Detection Metrics

region_missing_rate

region_confidence_avg

6.5 Segmentation Metrics

line_detection_failure_rate

avg_lines_detected

6.6 Quality Gate Metrics

quality_reject_rate

quality_warn_rate

# 7. SAMPLING RULES

Mục tiêu: giảm tải log storage ~50%.

7.1 Log Sampling
Log	Sampling
task_request	30%
task_response	30%
error_log	100%
retry_log	100%
task00_reject	100%
7.2 Response Payload Sampling

Không ghi toàn payload trong mỗi log.
Chỉ log:

kích thước (payload_size)

các field quan trọng

error_code nếu có

# 8. TRACEABILITY MODEL

Mỗi event và log phải track qua 4 trường chuẩn:

{
  "trace_id": "uuid_123",
  "image_id": "IMG_001",
  "task": "task03_line_segmentation",
  "timestamp": "2025-01-01T12:00:00Z"
}

# 9. FAILURE DEBUGGING RULES

Nếu fail Task00 → kiểm tra input quality.

Nếu fail Task01 → ưu tiên kiểm tra OCR engine.

Nếu fail Task03 → phân tích box và crop alignment.

Nếu fail Task04 → logging thêm LaTeX + raw_text.

Nếu retry nhưng vẫn fail → ghi error_log + pipeline_end_fail.

# 10. NOTES

Không được log ảnh (base64) vào hệ thống Observability.

Mọi timestamp dùng ISO-8601.

Định danh trace_id tuyệt đối không được trùng pipeline.

Khi mở rộng Phase02, giữ nguyên rules để không vỡ chuỗi phân tích.
