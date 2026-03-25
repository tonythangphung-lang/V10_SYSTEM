# PROMPT CHO GEMINI – NHÓM A3: MULTI‑MODAL FUSION VỚI THERMODYNAMIC CONSTRAINTS NÂNG CAO

## Bối cảnh
GAP-05 đã xây dựng bảng impossible combinations dựa trên Gibbs-Duhem, nhưng còn nhiều constraint chưa được khai thác, đặc biệt là các ràng buộc liên quan đến **quá trình hình thành và biến đổi** (kinetics, diffusion, phase transition). Các ràng buộc này có thể giúp phân biệt tinh vi hơn giữa genuine và attack.

## Mục tiêu
Mở rộng bản đồ impossible combinations bằng cách đưa vào các **phương trình động học** và **lý thuyết khuếch tán** trong tinh thể kim cương, từ đó phát hiện các tấn công tinh vi hơn (ví dụ tấn công bằng nhiệt + áp suất giả mạo).

## Đầu ra yêu cầu
1. **Báo cáo lý thuyết** (dạng markdown) gồm:
   - Tổng hợp các phương trình động học (Arrhenius, Fick’s laws) liên quan đến nitrogen aggregation, vacancy diffusion
   - Xây dựng ít nhất 10 constraint mới dựa trên các phương trình này
   - Công thức tính mức độ vi phạm (continuous, không chỉ binary)
   - Tích hợp vào GAP-05 (đề xuất cấu trúc code)
2. **Đánh giá định lượng** (theo lý thuyết) về khả năng phát hiện các attack tinh vi
3. **So sánh** với bảng constraints hiện tại (của GAP-05)

## Tài nguyên tham khảo
- Deines 1980 – Carbon isotope and nitrogen in diamonds
- Taylor et al. 1990 – Nitrogen aggregation in diamond
- Evans & Harris 1989 – Kinetics of nitrogen aggregation
- Các bài báo về HPHT annealing và CVD growth kinetics

**Bắt đầu!**