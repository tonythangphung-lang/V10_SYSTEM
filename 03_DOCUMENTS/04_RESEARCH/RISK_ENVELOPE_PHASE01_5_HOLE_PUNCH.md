# RISK ENVELOPE – PHASE01.5 HOLE PUNCH
Author: Minh Trí V3  
Scope: Phase01.5 – Grid Topology Breaker  
Status: ACTIVE REVIEW  
Last update: 2025-12-26

---

## 1. MỤC TIÊU CỦA RISK ENVELOPE

Tài liệu này xác định **ranh giới an toàn** cho kỹ thuật Hole Punch trong Phase01.5 nhằm:

- Ngăn Hole Punch làm xấu dữ liệu so với baseline
- Đảm bảo mọi tác động đều **đo được bằng số**
- Tránh lan rủi ro sang toàn pipeline
- Giữ 4V10 ở vai trò não chiến lược, không bị kéo xuống làm thợ

---

## 2. BẢN CHẤT KỸ THUẬT (KHÓA PHẠM VI)

Hole Punch:
- KHÔNG đọc chữ
- KHÔNG OCR
- KHÔNG suy luận nội dung
- CHỈ phá **tính liên thông hình học của grid**

Hole Punch chỉ được xem là:
> Topology Breaker – không phải Recognition Engine

---

## 3. ĐIỀU KIỆN ĐƯỢC PHÉP KÍCH HOẠT

Hole Punch **CHỈ chạy khi thỏa đồng thời**:

1. Signal Gate = GRID_HEAVY  
2. PaperType Gate ∈ {ô ly, grid vuông}  
3. Baseline grid_ratio ≥ 0.85  

Nếu thiếu **bất kỳ điều kiện nào** → BỎ QUA Hole Punch.

---

## 4. NGƯỠNG AN TOÀN BẮT BUỘC (FAIL-SAFE)

Sau khi Hole Punch chạy, **BẮT BUỘC đo**:

- Δgrid_ratio
- Δink_density
- punched_density

### Ngưỡng chấp nhận tối thiểu
Δgrid_ratio ≤ -0.35
Δink_density ≥ +0.25
punched_density ≤ 0.08

### Ngưỡng rollback cứng (KHÔNG TRANH LUẬN)
Δgrid_ratio < -0.55 → ROLLBACK
Δink_density < +0.15 → ROLLBACK
punched_density > 0.10 → ROLLBACK


Rollback = bỏ kết quả Hole Punch → route thẳng 4V10.

---

## 5. RỦI RO CHÍNH & BIỆN PHÁP KHÓA

### R1. Phá chữ nét mảnh
- Nguy cơ: chữ viết nhỏ, bút bi mảnh
- Biện pháp:
  - Không đục vùng stroke core
  - Ưu tiên đục theo grid orientation

### R2. Bias theo loại vở
- Nguy cơ: ô nhỏ / ô lớn / kẻ ngang
- Biện pháp:
  - Hole Punch không universal
  - Mỗi loại vở có profile riêng (cache)

### R3. Over-processing
- Nguy cơ: xử lý ảnh vốn đã dễ
- Biện pháp:
  - Signal Gate đứng trước
  - Grid nhẹ → bỏ Hole Punch

---

## 6. RANH GIỚI QUYỀN LỰC TRONG PIPELINE

| Thành phần | Vai trò | Không được làm |
|----------|--------|----------------|
| Signal Gate | Router | Không xử lý ảnh |
| Hole Punch | Phá grid | Không đọc chữ |
| OCR | Nhận dạng | Không xử lý grid |
| 4V10 | Hiểu bài | Không tiền xử lý hàng loạt |

Bất kỳ vi phạm nào → thiết kế SAI.

---

## 7. TIÊU CHÍ DỪNG DỰ ÁN (KILL SWITCH)

Phase01.5 – Hole Punch **PHẢI DỪNG** nếu:

- Pass rate thực tế < 40% sau 50 ảnh
- False-negative tăng (đẩy ảnh dễ sang 4V10)
- Không chứng minh được chi phí < OCR+4V10

Không cứu bằng cảm xúc.

---

## 8. KẾT LUẬN CỦA MINH TRÍ V3

- Hole Punch là **đột phá hợp lý**
- Nhưng chỉ an toàn khi:
  - Có gate
  - Có số
  - Có rollback
- Không cho phép “niềm tin kỹ thuật” thay thế số liệu

> Phase 1 sống lại nhờ kỷ luật, không nhờ phép màu.
