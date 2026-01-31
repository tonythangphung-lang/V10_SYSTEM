# THIẾT KẾ HỆ THỐNG V6.0

## 1. OVERVIEW
- Kiến trúc: Microservices + Pipeline
- Ngôn ngữ: Python 3.9+
- Database: SQLite (lightweight)

## 2. COMPONENTS
### 2.1. Rule Engine
- Xử lý: 60% bài toán cơ bản
- Chi phí: ~0
- Công nghệ: Regex + Heuristics

### 2.2. AI Pool
- 5 AI chuyên biệt
- Mỗi AI 1 chuyên môn
- Chi phí thấp

## 3. DATA FLOW
Input → Preprocess → Classify → Route → Process → Validate → Output
