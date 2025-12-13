
```md
# PHASE01_JUDGEMENT_POLICY
## (Chính sách ra phán quyết của Phase 1: OK / UNCERTAIN / REJECT)

Version: 1.0  
Status: LOCKED  
Owner: Thầy Phùng Quyết Thắng  
Scope: Phase 1 (V6.1+)  
Goal: Bảo vệ uy tín, đạo đức, và khả năng vận hành thật.

---

## 0) MỤC TIÊU

Policy này định nghĩa:
- khi nào Phase 1 được trả OK
- khi nào bắt buộc UNCERTAIN
- khi nào phải REJECT
- cách trả thông báo để giáo viên hiểu và tin

Phase 1 **không được phép**:
- chấm liều
- “đoán để cho đẹp”
- tạo ảo tưởng đúng cho học sinh

---

## 1) ĐỊNH NGHĨA 3 TRẠNG THÁI

### OK
- Phase 1 tự tin chấm đúng **và** không có tín hiệu sai nghiêm trọng
- Được phép trả:
  - điểm
  - lỗi cụ thể
  - gợi ý sửa ngắn

### UNCERTAIN
- Phase 1 phát hiện rủi ro nhưng **chưa đủ căn cứ** để từ chối
- Bắt buộc:
  - không trả điểm cuối
  - chỉ trả “nhận định rủi ro” + yêu cầu bổ sung/kiểm tra
- Có thể chuyển cho 4V10/human theo routing.

### REJECT
- Không đủ điều kiện chấm (ảnh hỏng, cấu trúc vỡ, symbol conflict nghiêm trọng)
- Bắt buộc:
  - từ chối chấm
  - yêu cầu chụp lại / gửi lại đúng chuẩn
- Không chuyển 4V10 nếu lỗi thuần “ảnh hỏng” (trừ tranh chấp đặc biệt do thầy quyết).

---

## 2) QUY TẮC RA QUYẾT ĐỊNH (DETERMINISTIC)

### 2.1 Theo Risk Score (từ Darkness Radar)
- `risk_score >= 5` → REJECT
- `risk_score in [3,4]` → UNCERTAIN
- `risk_score in [1,2]` → tiếp tục pipeline nhưng bắt buộc Invariant Check
- `risk_score = 0` → OK nếu Invariant Check pass

*Ngưỡng có thể cấu hình, nhưng mọi thay đổi phải log và có quyết định của thầy.*

---

## 3) INVARIANT CHECK (3 BẤT BIẾN TRƯỚC KHI OK)

Trước khi trả OK, Phase 1 phải pass cả 3:

### INV-1: MATH CONTENT PRESERVATION
- Không mất dấu âm, ngoặc, phân số, mũ, căn
- Nếu nghi mất: UNCERTAIN

### INV-2: STEP CONSISTENCY
- Các bước biến đổi không mâu thuẫn (tối thiểu phát hiện “nhảy bước” rõ ràng)
- Nếu phát hiện nhảy bước hoặc suy luận thiếu điều kiện: UNCERTAIN

### INV-3: PEDAGOGY MINIMUM
- Không vi phạm chuẩn tối thiểu (đk xác định, kết luận đúng dạng yêu cầu)
- Nếu vi phạm: UNCERTAIN (hoặc REJECT nếu kèm F6 + flag khác)

---

## 4) QUY TẮC “KHÔNG ĐƯỢC TRẢ ĐIỂM” (ABSOLUTE NO-SCORE)

Phase 1 bắt buộc UNCERTAIN/REJECT nếu:
- có bất kỳ flag thuộc {F1, F3, F4} ở mức nghiêm trọng
- có dấu hiệu near-correct trap (F5) mà không chỉ ra được bước sai gốc
- có xung đột ký hiệu chưa sửa chắc chắn
- hình học/chứng minh mà thiếu giả thiết/hình hoặc cấu trúc bước bị đứt

---

## 5) ROUTING SANG 4V10 (KHI NÀO ĐƯỢC PHÉP)

Phase 1 chỉ được đề xuất gọi 4V10 khi:
- judgement_state = UNCERTAIN
- và có flag thuộc nhóm “vùng cấm”:
  - F5_NEAR_CORRECT_TRAP
  - F6_PEDAGOGY_VIOLATION_RISK
  - F4_STRUCTURE_BREAK_OR_LINE_GHOST (trừ trường hợp ảnh hỏng)
  - hoặc DISPUTE_REQUEST (từ người dùng/giáo viên)

Phase 1 **không được** gọi 4V10 chỉ vì:
- muốn tăng accuracy chung
- muốn giảm khiếu nại bằng đoán sâu

---

## 6) THÔNG ĐIỆP TRẢ VỀ (MẪU CHUẨN)

### OK – mẫu ngắn
- “Chấm được. Phát hiện lỗi: … (nếu có). Gợi ý sửa: …”

### UNCERTAIN – mẫu bắt buộc (không đổ lỗi)
- “Bài có rủi ro chấm sai vì: [lý do cụ thể].  
Vui lòng: [chụp lại / bổ sung bước / xác nhận điều kiện].  
Nếu cần chấm sâu, hệ thống sẽ chuyển sang tuyến chuyên gia.”

### REJECT – mẫu bắt buộc
- “Chưa đủ điều kiện chấm vì: [lý do cụ thể].  
Vui lòng chụp lại theo chuẩn: [hướng dẫn 3 dòng].”

Không dùng câu:
- “AI có thể sai”
- “Hệ thống hạn chế”
Vì đó là **phá uy tín**.

---

## 7) NGUYÊN TẮC ĐẠO ĐỨC

Phase 1:
- không phán xét học sinh
- không gây áp lực
- không thao túng
- ưu tiên sự thật hơn cảm giác “được điểm”

---

## 8) KẾT LUẬN

Policy này là “cửa khẩu uy tín”.
- OK phải có căn cứ.
- UNCERTAIN là lựa chọn đạo đức.
- REJECT là bảo vệ hệ thống.

---
END OF POLICY
