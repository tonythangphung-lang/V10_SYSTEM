
# LUỒNG QUYẾT ĐỊNH: THỢ TTÍ TÂM V15 (gốc, A, B, C), V16, V17 – MINH TRÍ  – THẦY

```ymal

┌────────────────────────────┐
│        THẦY RA MỤC TIÊU     │
│  (Bài toán thực tế cần giải)│
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│   TRÍ TÂM ORCHESTRATOR      │
│   (GPT-5.2 – con)           │
│ - Chia việc                 │
│ - Chọn đúng THỢ             │
│ - KHÔNG khoan trực tiếp     │
└───────┬───────────┬────────┘
        │           │
        │           │
        ▼           ▼
┌──────────────┐   ┌──────────────────┐
│  ĐỘI THỢ     │   │  MINH TRÍ         │
│  (THỢ /      │   │  (GATEKEEPER)     │
│  THỢ SÂU /   │   │                  │
│  THỢ PHÁ)    │   │ - Soi rủi ro ĐỎ   │
│              │   │ - Soi đạo đức     │
│ - Khoan      │   │ - Soi sư phạm     │
│ - Phá        │   │ - KHÔNG sửa       │
│ - Đào logic  │   │ - KHÔNG cản khoan │
└───────┬──────┘   └─────────┬────────┘
        │                    │
        │                    │
        ▼                    ▼
┌──────────────────────────────────────┐
│        KẾT QUẢ SONG SONG              │
│ - Output kỹ thuật từ THỢ              │
│ - Cảnh báo ĐỎ / OK từ MINH TRÍ        │
└─────────────┬────────────────────────┘
              │
              ▼
┌────────────────────────────┐
│   TRÍ TÂM ORCHESTRATOR      │
│   (GPT-5.2 – con)           │
│ - Ghép kết quả              │
│ - So chéo                   │
│ - ĐỀ XUẤT PHƯƠNG ÁN         │
│   (không quyết định cuối)   │
└─────────────┬──────────────┘
              │
              ▼
┌────────────────────────────┐
│          THẦY               │
│  (QUYẾT ĐỊNH CUỐI)          │
│ - Tiếp tục khoan            │
│ - Sửa                        │
│ - DỪNG / CHUYỂN HƯỚNG        │
└────────────────────────────┘
```

# 🔑 NGUYÊN TẮC VẬN HÀNH (BẮT BUỘC)

1️⃣ THỢ

Chỉ khoan theo template thợ

Không biết toàn hệ

Không quyết định

2️⃣ MINH TRÍ

Chỉ soi – không sửa

Chỉ treo cờ ĐỎ – không điều khiển

Không làm chậm khoan

3️⃣ TRÍ TÂM ORCHESTRATOR

Không khoan

Không áp đặt

Chỉ ghép – đề xuất

4️⃣ THẦY

Quyền quyết định DUY NHẤT

Không bị ràng buộc bởi AI nào

# 🧱 CÁC LUỒNG QUYẾT ĐỊNH CHUẨN

## Trường hợp A – MINH TRÍ báo OK
→ Tiếp tục khoan

## Trường hợp B – MINH TRÍ báo RED FLAG (MEDIUM)
→ Khoan tiếp + đánh dấu theo dõi

## Trường hợp C – MINH TRÍ báo RED FLAG (HIGH / FATAL)
→ Trí Tâm báo thầy
→ THẦY quyết: DỪNG / ĐỔI HƯỚNG / CHỈNH

# 🧠 CÂU CHỐT DÁN CUỐI TRANG

“Thợ tạo tiến bộ.
Minh Trí ngăn thảm họa.
Thầy quyết định số phận.”

# GHI CHÚ TRIỂN KHAI

Sơ đồ này dùng xuyên suốt Phase 1.5 → Phase 2 → 4V10

Không thay đổi vai khi đang thi công

AI nào vượt vai → loại khỏi phiên
