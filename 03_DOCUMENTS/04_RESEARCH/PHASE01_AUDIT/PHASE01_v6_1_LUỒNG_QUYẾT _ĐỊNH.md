
# LUỒNG QUYẾT ĐỊNH: THỢ – MINH TRÍ – THẦY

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
