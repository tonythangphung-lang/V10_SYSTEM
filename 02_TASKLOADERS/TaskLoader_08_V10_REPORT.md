# TASKLOADER 08 — SCORING ENGINE
                TaskLoader 08 — SCORING ENGINE (V10 TÂM – Giai đoạn 3)
                V10 Tâm cho điểm công bằng – theo “đạo công tâm” thầy đã định.
## 1. Mục tiêu
- Cho điểm dựa trên mức độ hiểu, không chỉ dựa đúng sai.
- Hệ thống thang điểm mềm (AI chấm như giáo viên).

## 2. Input
- Error JSON từ Task 07
- Alignment từ Task 06

## 3. Output
- Score JSON:
  {
    "total": 8.0,
    "explanations": [
        "Trừ 1 điểm vì sai đổi dấu bước 2",
        "Cộng 0.5 vì cách giải sáng tạo hợp lý"
    ]
  }

## 4. Quy trình
### 4.1 Xây dựng điểm nền
- Full score mặc định = 10

### 4.2 Trừ điểm theo trọng số
- M1: –1.0  
- M3: –1.5  
- C1: –0.5  
- L1/L2: –0.3  
- S1: –2.0 (nặng nhất)

### 4.3 Cộng điểm “sáng tạo”
- Nếu học sinh dùng cách mới nhưng đúng
- Nếu sơ suất nhỏ nhưng tư duy logic mạnh

### 4.4 Tối ưu công bằng
- Không để bài quá khó làm mất nhiều điểm
- Không để bài quá dễ được điểm quá cao

## 5. Tiêu chuẩn V10 Tâm
- Chấm như giáo viên có tâm, có lý, có tình.

