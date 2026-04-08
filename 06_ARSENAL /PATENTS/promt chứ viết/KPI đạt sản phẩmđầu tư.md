🎯 MỤC TIÊU

Xác minh năng lực công nghệ thực tế của hệ thống nhận dạng (DeltaEngine) vượt qua mức thử nghiệm nhỏ và có khả năng ứng dụng.

📊 KPI 1 — Dataset thực tế
Yêu cầu:
Tối thiểu 200 ảnh chữ viết
≥ 15 người khác nhau
Mỗi người ≥ 5–10 mẫu
Dữ liệu đa dạng:
ánh sáng khác nhau
nét viết khác nhau
chất lượng ảnh khác nhau
📊 KPI 2 — Hiệu năng mô hình
Điều kiện test:
Train/Test tách biệt hoàn toàn
Không reuse dữ liệu
Mục tiêu:

✅ EER ≤ 12%

📊 KPI 3 — Generalization (cực quan trọng)
Yêu cầu:
Train trên 10 người
Test trên 5 người chưa từng xuất hiện
Mục tiêu:

✅ Accuracy ≥ 80%

📊 KPI 4 — Robustness (chịu nhiễu)
Test trên:
ảnh mờ
ánh sáng yếu
biến dạng nhẹ
Mục tiêu:

✅ hiệu năng giảm không quá 20%

📊 KPI 5 — Demo thực tế
Yêu cầu:
1 tool đơn giản:
input: ảnh chữ viết
output: dự đoán người viết
Mục tiêu:

✅ chạy được end-to-end, không crash

⏱️ THỜI GIAN

⏳ 4 – 6 tuần

❌ TIÊU CHÍ FAIL
Không đạt KPI 1 → FAIL
EER > 15% → FAIL
Không có demo → FAIL
Né test người mới → FAIL
✅ TIÊU CHÍ PASS
Đạt ≥ 4/5 KPI
→ đủ điều kiện xem xét đầu tư
