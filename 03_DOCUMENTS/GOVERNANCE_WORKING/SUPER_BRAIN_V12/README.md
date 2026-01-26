 CẤU TRÚC FOLDER DỰ ÁN

SUPER_BRAIN_V12/
│
├── core/
│   ├── __init__.py
│   ├── adn_solver.py           # Module 1: Tự giải đề
│   ├── reader_5_passes.py      # Module 2: Đọc 5 lần
│   ├── reconstructor.py        # Module 3: Tái hiện tư duy
│   ├── error_detector.py       # Module 4: Áp mã lỗi
│   ├── fair_scorer.py          # Module 5: Tính điểm
│   └── latex_generator.py      # Module 6: Xuất LaTeX
│
├── knowledge/
│   ├── ADN_DAI_SO_LOP_9_THI_VAO_10_V4.json
│   ├── ADN_GIAI_BAT_DANG_THUC_V2.json
│   ├── ADN_GIAI_HINH_HOC_THUAN_THCS_V3.json
│   ├── ADN_GIAI_TOAN_PHONG_CACH_THAY_THANG_V1.json
│   ├── DANH_MUC_LOI_V2.8.1.json
│   └── main.tex
│
├── utils/
│   ├── __init__.py
│   ├── ocr_normalizer.py       # Chuẩn hóa OCR
│   ├── math_verifier.py        # Kiểm tra toán SymPy
│   └── image_processor.py      # Xử lý ảnh
│
├── main.py                      # Hệ điều hành chính
├── requirements.txt
└── README.md
