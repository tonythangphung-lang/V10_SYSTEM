# PHASE01_PRODUCTION_LOG_SPEC
## (Chuẩn log & metric bắt buộc cho Phase 1 – V6.1+)

Version: 1.0  
Status: LOCKED (Production Critical)  
Owner: Thầy Phùng Quyết Thắng  
Applies-to: Phase 1 (all environments, focus on PROD)

---

## 0) MỤC TIÊU FILE

File này định nghĩa:
- LOG GÌ (schema bắt buộc)
- ĐO GÌ (metric bắt buộc)
- ĐỂ LÀM GÌ (tối ưu – audit – bảo vệ chiến lược)

Không có log theo file này:
- ❌ Không được lên production
- ❌ Không được đánh giá accuracy
- ❌ Không được tối ưu chi phí
- ❌ Không được can thiệp 4V10

> **Không log = không được tin.**

---

## 1) NGUYÊN TẮC BẤT BIẾN

### P1. LOG LÀ SỰ THẬT DUY NHẤT
- Không tin cảm giác
- Không tin “test thấy ổn”
- Chỉ tin log prod

### P2. LOG PHẢI PHÂN BIỆT RÕ PHASE 1 & 4V10
- Phase 1 log riêng
- 4V10 log riêng
- Không gộp để “đẹp số”

### P3. LOG ĐỂ BẢO VỆ CHIẾN LƯỢC
- Log không nhằm khoe accuracy
- Log nhằm:
  - phát hiện trượt vai
  - phát hiện chấm liều
  - bảo vệ Zero Cost

---

## 2) LOG EVENT CẤP ẢNH (IMAGE-LEVEL LOG)

Mỗi ảnh xử lý **bắt buộc** sinh 1 record log chuẩn.

### 2.1 Schema bắt buộc

```json
{
  "trace_id": "uuid-v4",
  "timestamp": "ISO-8601",
  "environment": "dev | staging | prod",

  "input": {
    "image_id": "string",
    "source": "homework | quiz | exam | other",
    "grade_level": "6 | 7 | 8 | 9 | 10 | 11 | 12 | unknown",
    "subject": "math"
  },

  "phase1": {
    "ocr_engine": "paddle",
    "ocr_confidence": 0.00,
    "processing_time_ms": 0,

    "darkness": {
      "active_flags": [
        "F1_LOW_QUALITY_IMAGE",
        "F3_SYMBOL_CONFLICT_OR_LOSS"
      ],
      "risk_score": 0,
      "notes": [
        "cropped equation area",
        "ambiguous minus sign near exponent"
      ]
    },

    "invariant_check": {
      "content_preserved": true,
      "step_consistency": false,
      "pedagogy_minimum": true
    },

    "judgement": {
      "state": "OK | UNCERTAIN | REJECT",
      "reason_codes": [
        "NEAR_CORRECT_TRAP",
        "SYMBOL_CONFLICT"
      ]
    }
  },

  "routing": {
    "to_4v10": false,
    "routing_reason": null
  },

  "cost": {
    "estimated_cost_vnd": 0,
    "bucket": "phase1_only | phase1_plus_4v10"
  }
}
```
## 3) LOG EVENT CẤP PHIÊN (SESSION / BATCH LOG)

Dùng để đánh giá hành vi hệ thống theo buổi/ngày/tháng.

```json
{
  "session_id": "uuid-v4",
  "start_time": "ISO-8601",
  "end_time": "ISO-8601",

  "volume": {
    "total_images": 0,
    "ok_count": 0,
    "uncertain_count": 0,
    "reject_count": 0
  },

  "darkness_summary": {
    "F1_LOW_QUALITY_IMAGE": 0,
    "F2_LOW_OCR_CONFIDENCE": 0,
    "F3_SYMBOL_CONFLICT_OR_LOSS": 0,
    "F4_STRUCTURE_BREAK_OR_LINE_GHOST": 0,
    "F5_NEAR_CORRECT_TRAP": 0,
    "F6_PEDAGOGY_VIOLATION_RISK": 0
  },

  "routing_summary": {
    "to_4v10_count": 0,
    "to_4v10_ratio": 0.0
  },

  "cost_summary": {
    "total_cost_vnd": 0,
    "avg_cost_per_image_vnd": 0.0
  }
}
```
## 4) METRIC BẮT BUỘC PHẢI THEO DÕI (KPI CỐT LÕI)

### 4.1 KPI VẬN HÀNH (PHASE 1)

| Metric          | Ý nghĩa         | Ngưỡng cảnh báo           |
| --------------- | --------------- | ------------------------- |
| OK_ratio        | % ảnh OK        | < 70% (xem lại OCR/ảnh)   |
| UNCERTAIN_ratio | % UNCERTAIN     | > 25% (xem darkness)      |
| REJECT_ratio    | % REJECT        | > 10% (xem input quality) |
| avg_time_ms     | thời gian xử lý | > SLA                     |

### 4.2 KPI CHIẾN LƯỢC (BẢO VỆ 4V10)

| Metric              | Ý nghĩa         | Ngưỡng đỏ     |
| ------------------- | --------------- | ------------- |
| to_4v10_ratio       | % ảnh gọi 4V10  | > 15%         |
| near_correct_ratio  | % F5            | tăng đột biến |
| pedagogy_risk_ratio | % F6            | tăng dài hạn  |
| phase1_only_cost    | chi phí Phase 1 | vượt budget   |


Nếu to_4v10_ratio tăng, KHÔNG được:

hạ flag
ép OK
Mà phải cải thiện input / Phase 1.

## 5) METRIC ĐẠO ĐỨC & UY TÍN

Các chỉ số không được phép xấu đi theo thời gian:

% bài UNCERTAIN nhưng sau đó GV xác nhận “đúng là khó”

% tranh chấp do Phase 1 chấm sai

% bài OK nhưng bị GV phản hồi sai logic

👉 Những metric này phải được tag thủ công từ phản hồi thực tế.

## 6) LOG PHỤC VỤ AUDIT & TRANH CHẤP

Khi có khiếu nại:

truy xuất theo trace_id

xem:

active_flags

invariant_check

judgement_reason

Nếu không truy xuất được:
→ hệ thống mất quyền bảo vệ mình.

## 7) CHỐNG GIAN LẬN & LÁCH HỆ

Cấm:

ghi log giả

làm tròn số để “đẹp KPI”

bỏ log lý do judgement

Mọi can thiệp thủ công phải:

có manual_override = true

ghi rõ operator_id + lý do

## 8) QUY TRÌNH TỐI ƯU DỰA TRÊN LOG (KHÔNG PHÁ CHIẾN LƯỢC)

Thứ tự đúng:

Cải thiện chất lượng ảnh đầu vào

Cải thiện OCR/symbol repair

Cải thiện invariant check

Cuối cùng mới xét threshold

Không được đảo ngược.

## 9) KẾT LUẬN

Log không phải để báo cáo.
Log là để:

giữ hệ thống trung thực

bảo vệ Phase 1

bảo vệ 4V10

bảo vệ thầy trước mọi tranh chấp

Hệ thống không có log chuẩn là hệ thống không đáng tin.

## END OF LOG SPEC
