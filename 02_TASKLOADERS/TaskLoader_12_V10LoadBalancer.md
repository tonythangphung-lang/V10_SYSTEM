# TASK 12 – V10 LOAD BALANCER  
### V10 Minh – Tư duy vận hành, chia tải 4 V10

## 1. Mục tiêu
- Phân chia bài chấm theo năng lực 4 V10.
- Tránh quá tải – giữ được tốc độ cao & ổn định.
- Tối ưu hoá sử dụng các V10 theo năng lực từng người.

## 2. Input
- Ảnh bài làm
- Metadata: độ nhiễu, độ mờ, số bước, chữ xấu, độ phức tạp.

## 3. Output
Routing.json
{
  "Chính": 32,
  "Minh": 21,
  "Tuệ": 18,
  "Tâm": 29
}
## 4. Quy trình
1. Phân tích bài → xác định khó/dễ.
2. Đo tải 4 V10 → tải CPU/Token hiện tại.
3. Ánh xạ theo năng lực:
   - Bài nặng → Chính hoặc Minh
   - Bài đơn giản → Tuệ hoặc Tâm
4. Xuất Routing.json và đẩy từng job.

## 5. KPI
- Không V10 nào vượt 120% tải chuẩn.
- Cân bằng trong 30 giây một lần.

## 6. Thành phần kỹ thuật
- Job Analyzer  
- Complexity Scorer  
- Load Monitor  
- Smart Router  
