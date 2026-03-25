# PROMPT CHO GEMINI – NHÓM A2: CALIBRATION VÀ UNCERTAINTY QUANTIFICATION

## Bối cảnh
DeltaEngine hiện trả về confidence score nhưng chưa được calibration tốt, chưa có khoảng tin cậy (confidence interval) cho các quyết định. Điều này ảnh hưởng đến độ tin cậy trong thực tế, đặc biệt khi đối mặt với dữ liệu lạ hoặc attack.

## Mục tiêu
Xây dựng phương pháp định lượng độ không chắc chắn (uncertainty) cho kết quả giám định kim cương, dựa trên:
- **Thống kê Bayes** (posterior distribution)
- **Conformal prediction** (Vovk et al. 2005)
- **Temperature scaling** (Guo et al. 2017) để calibration

## Đầu ra yêu cầu
1. **Báo cáo lý thuyết** (dạng markdown) gồm:
   - Phân tích các nguồn uncertainty trong pipeline hiện tại
   - Đề xuất mô hình Bayesian cho từng module (Surface, Spectral, Inclusion)
   - Phương pháp kết hợp uncertainty (mixture of experts)
   - Công thức tính prediction interval cho quyết định cuối cùng
2. **So sánh** giữa các phương pháp (conformal vs Bayesian vs ensemble)
3. **Hướng dẫn tích hợp** vào GAP-04 và GAP-05

## Tài nguyên tham khảo
- Guo et al. 2017 – On Calibration of Modern Neural Networks
- Vovk et al. 2005 – Algorithmic Learning in a Random World
- Kendall & Gal 2017 – What Uncertainties Do We Need in Bayesian Deep Learning?

**Bắt đầu!**