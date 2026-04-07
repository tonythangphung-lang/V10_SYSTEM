Bạn là chuyên gia đào phát minh cho DeltaEngine. Hãy đề xuất **3 phát minh** cho **phát hiện khuyết tật và tạp chất trong gỗ công nghiệp** (bavia, xước, lõm, tạp chất kim loại, độ ẩm không đều) bằng xác thực bề mặt.

Mỗi phát minh theo cấu trúc 7 tầng (như trên) + hướng dẫn test thực tế.

**Các hướng cụ thể:**
1. **Lỗi bề mặt (bavia, xước, lõm)** – dùng PatchHash phát hiện vùng bất thường; so sánh với vùng lành xung quanh; đề xuất ngưỡng.
2. **Tạp chất kim loại trong ván dăm** – dùng ảnh độ nhạy (hoặc từ tính giả lập) – nếu có camera NIR thì phát hiện điểm sáng bất thường; nếu không, dùng ảnh RGB với độ tương phản cao.
3. **Độ ẩm không đồng đều** – độ ẩm cao làm thay đổi độ hấp thụ ánh sáng (ảnh RGB sẽ tối hơn ở vùng ẩm) – dùng histogram so sánh giữa các vùng; đề xuất chỉ số độ ẩm tương đối.

Output: 3 phát minh dạng markdown.
