# SƠ ĐỒ LUỒNG DỮ LIỆU

```mermaid
graph TD
    A[Bài thi đầu vào] --> B[Preprocessor]
    B --> C[Classifier]
    C --> D[Rule Engine]
    C --> E[Small AI Pool]
    C --> F[Large AI Router]
    D --> G[Consensus Engine]
    E --> G
    F --> G
    G --> H[Stopping Rule]
    H --> I{Đạt 99%?}
    I -->|Có| J[Xuất kết quả]
    I -->|Không| K[Vòng xoáy sâu]
    K --> G
```
LUỒNG XỬ LÝ CHI TIẾT
Bài thi → OCR → Text

Text → Phân loại độ khó

Bài dễ → Rule Engine

Bài trung → Small AI Pool

Bài khó → Large AI Router

Kết quả → Kiểm chéo → Xuất
