📘 PHASE01.5 – SIMPLE_MATH_AUTO_OK

(Thiết kế mở rộng an toàn cho Phase01_V6.1)

I. MỤC TIÊU CỐT LÕI
1. Vấn đề hiện tại (Phase01_V6.1)

Tất cả ảnh (xấu + đẹp) → UNCERTAIN

100% ảnh bị routing sang 4V10

An toàn nhưng:

❌ Không phân biệt bài rất dễ

❌ Cost cao

❌ Không khai thác được “ảnh sạch”

2. Mục tiêu Phase01.5

👉 Cho phép một tập con ảnh ĐƠN GIẢN được AUTO-OK, mà vẫn giữ nguyên:

Tính an toàn

Không làm sai kết quả

Không làm hỏng Phase01

II. NGUYÊN TẮC THIẾT KẾ (CỰC KỲ QUAN TRỌNG)
🚫 Không làm

❌ Không sửa logic 4V10

❌ Không “đoán mò”

❌ Không dùng AI suy luận sâu

✅ Chỉ làm

✔ Thêm 1 gate mới

✔ Dựa trên whitelist rõ ràng

✔ Có log – đo được – rollback được

III. VỊ TRÍ CỦA PHASE01.5 TRONG PIPELINE
```css
Pipeline mới (mở rộng an toàn):
intake
 → OCR
 → invariants
 → simple_math_gate   ← (PHASE01.5 – MỚI)
 → judgement
 → routing
```

📌 simple_math_gate là lớp lọc trước JUDGEMENT

IV. ĐỊNH NGHĨA “ẢNH AUTO-OK”

Một ảnh được AUTO-OK nếu thỏa TOÀN BỘ điều kiện sau:

1️⃣ Điều kiện kỹ thuật

OCR confidence ≥ threshold (ví dụ: 0.90)

OCR không bị mất dòng

2️⃣ Điều kiện nội dung (WHITELIST)

Chỉ chứa:

Chữ số: 0–9

Toán tử: + -

Dấu ngoặc: ( )

Dấu bằng =

🚫 KHÔNG chứa:

Biến số (x, y, a, b)

Căn (√)

Phân số viết tay phức tạp

Văn bản giải thích dài

3️⃣ Điều kiện cấu trúc

Số dòng ≤ 3

Mỗi dòng = 1 phép tính độc lập

Không có chuỗi suy luận nhiều bước

🎯 Ví dụ ĐƯỢC AUTO-OK
(-5) + (-3) = -8
(-10) - (-2) = -8
9 + (-4) = 5

❌ Ví dụ KHÔNG AUTO-OK
Giải phương trình:
√(x-1) = 5

V. LOGIC CỦA SIMPLE_MATH_GATE
Pseudocode (mô tả, không phải code thật)
```python
def simple_math_gate(ocr_result):
    if not ocr_result.confidence >= THRESHOLD:
        return False

    if contains_variables_or_roots(ocr_result):
        return False

    if line_count > 3:
        return False

    if all_lines_match_simple_math_pattern:
        return True

    return False
```
VI. THAY ĐỔI TRONG JUDGEMENT (RẤT NHỎ – RẤT AN TOÀN)
Trước (Phase01):
→ judgement = UNCERTAIN
→ routing.to_4v10 = True

Sau (Phase01.5):
if simple_math_gate == True:
    judgement = "OK"
    routing.to_4v10 = False
else:
    judgement = "UNCERTAIN"


📌 Không đụng tới logic expert – chỉ thêm nhánh “cho qua an toàn”

VII. LOG & ĐO LƯỜNG (BẮT BUỘC)
Mỗi ảnh cần log thêm:
"auto_ok": true | false,
"auto_ok_reason": "simple_integer_arithmetic"

KPI cần đo:

% ảnh AUTO-OK

% ảnh vẫn sang 4V10

Cost/ảnh trước & sau Phase01.5

False-positive = 0 (bắt buộc)

VIII. ĐÁNH GIÁ ẢNH 14–16 CỦA THẦY
Ảnh	Đánh giá
IMG_014	✅ AUTO-OK
IMG_015	✅ AUTO-OK
IMG_016	✅ AUTO-OK

👉 Việc chúng bị đẩy 4V10 hiện tại là đúng Phase01,
👉 Nhưng là target chuẩn cho Phase01.5

IX. VÌ SAO PHASE01.5 CÓ THỂ “ĐÁNH BẠI” ĐỐI THỦ

Bing / Copilot:

❌ Xử lý chung chung

❌ Không có gate sư phạm

Phase01.5:

✅ Hiểu bài tập học sinh Việt

✅ Giảm cost

✅ Không mạo hiểm

X. TRẠNG THÁI HIỆN TẠI

✅ Phase01_V6.1: ổn định – an toàn

✅ Phase01.5: thiết kế xong

🔜 Bước tiếp theo: triển khai gate + test 3 ảnh AUTO-OK

## AUTO_OK_GATE – CỔNG THOÁT SỚM AN TOÀN (PHASE01.5)

### 1. Mục đích
AUTO_OK_GATE được thiết kế để:
- Cho phép **một tập con rất nhỏ các bài toán cực đơn giản** được xử lý hoàn toàn trong Phase01
- Giảm chi phí và tải cho 4V10
- **KHÔNG đánh đổi độ an toàn hay tính sư phạm**

AUTO_OK_GATE **không thay thế JUDGEMENT**, mà chỉ là một cổng lọc bổ sung có điều kiện rất chặt.

---

### 2. Vị trí AUTO_OK_GATE trong pipeline
```css
IMAGE
↓
INTAKE
↓
OCR
↓
INVARIANTS
↓
AUTO_OK_GATE ← (Phase01.5 – NEW)
│
├─ PASS → AUTO_OK → END
│
└─ FAIL → JUDGEMENT → ROUTING → 4V10
```

- Nếu PASS → kết thúc tại Phase01
- Nếu FAIL → quay lại logic Phase01 gốc, **không thay đổi hành vi**

---

### 3. Cây quyết định AUTO_OK_GATE

```css
AUTO_OK_GATE
│
├─ (A) OCR_CONFIDENCE ≥ THRESHOLD ?
│ ├─ NO → FAIL
│ └─ YES
│
├─ (B) STRUCTURE_SIMPLE ?
│ ├─ NO → FAIL
│ └─ YES
│
├─ (C) INVARIANTS_STRONG ?
│ ├─ NO → FAIL
│ └─ YES
│
├─ (D) NO_AMBIGUITY_SIGN ?
│ ├─ NO → FAIL
│ └─ YES
│
└─ (E) PEDAGOGY_SAFE ?
├─ NO → FAIL
└─ YES → AUTO_OK
```

> Chỉ cần **FAIL 1 điều kiện** → ảnh **bị từ chối AUTO_OK** và quay về Phase01 an toàn.

---

### 4. Giải thích chi tiết từng điều kiện

#### (A) OCR_CONFIDENCE ≥ THRESHOLD
- OCR phải đọc **chắc chắn**, không suy đoán.
- FAIL nếu:
  - Nét chữ mờ
  - Chồng nét
  - Nghiêng mạnh
  - Mất ký tự

Mục tiêu: tránh AUTO_OK trên dữ liệu không đáng tin.

---

#### (B) STRUCTURE_SIMPLE
Chỉ cho phép cấu trúc **cực kỳ đơn giản**:

**PASS**
- 1 phép tính / 1 dòng
- Cộng hoặc trừ số nguyên
- Không biến
- Không suy luận nhiều bước

**FAIL**
- Nhiều dòng
- Nhiều phép tính liên tiếp
- Biến số, ký hiệu lạ
- Bài giải dài

---

#### (C) INVARIANTS_STRONG
Kế thừa toàn bộ invariants của Phase01, và bổ sung:

- Không mất dòng
- Không nhảy dòng
- Mỗi dòng độc lập logic

Chỉ cần vi phạm 1 invariant → FAIL.

---

#### (D) NO_AMBIGUITY_SIGN
AUTO_OK chỉ áp dụng cho bài **không gây hiểu nhầm**.

FAIL nếu có:
- Gạch xóa
- Ghi đè kết quả
- Hai đáp án khác nhau
- Ký hiệu tự chế của học sinh

AUTO_OK **không được phép đoán ý học sinh**.

---

#### (E) PEDAGOGY_SAFE
Điều kiện sư phạm bắt buộc.

PASS nếu:
- Kết quả đúng/sai rõ ràng
- Không gây hiểu sai kiến thức
- Không cần giải thích bằng lời

FAIL nếu:
- Dạng bẫy
- Sai tinh vi
- Có nguy cơ dạy sai

Nếu có rủi ro sư phạm → bắt buộc chuyển 4V10.

---

### 5. Nguyên tắc an toàn

- AUTO_OK là **opt-in**
- Phase01 gốc **không bị sửa**
- Có thể bật/tắt AUTO_OK_GATE độc lập
- Mọi quyết định AUTO_OK đều được log đầy đủ

---

### 6. Định hướng mở rộng

- Phase01.5 (hiện tại):
  - Chỉ 1 phép tính
  - 1 dòng
  - Cộng/trừ số nguyên

- Phase01.6 (tương lai):
  - 2–3 phép tính cùng dạng
  - Không biến
  - Không suy luận dài

Mọi mở rộng đều phải giữ nguyên triết lý:
**an toàn > chi phí > tiện lợi**.



