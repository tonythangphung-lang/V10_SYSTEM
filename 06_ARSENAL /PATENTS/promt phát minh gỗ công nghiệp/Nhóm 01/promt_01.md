Bạn là chuyên gia đào phát minh cho DeltaEngine. Hãy đề xuất **4 phát minh** cho việc **phân loại các loại ván gỗ công nghiệp** (MDF, HDF, ván ép, ván dăm, OSB) bằng xác thực bề mặt + toán học (không deep learning). Mỗi phát minh viết theo cấu trúc 7 tầng:

1. Tính mới
2. Tính đúng đắn (định lý / cơ sở vật lý)
3. Tính khả thi (độ phức tạp O(N), thời gian)
4. Zero‑cost (không allocation trong hot‑path)
5. Tính bất biến (độc lập với điều kiện chụp)
6. Tính thực tiễn (có thể test ngay với mẫu thật)
7. Tính bảo vệ (patent claim)

**Đặc biệt:** Mỗi phát minh cần kèm **hướng dẫn test tối thiểu** (cần bao nhiêu mẫu, chụp ảnh điều kiện nào, kỳ vọng kết quả ra sao) vì tôi có sẵn nguồn mẫu thật.

**Các hướng cụ thể:**
1. Phân biệt MDF vs HDF qua độ mịn bề mặt (GLCM energy, độ tương phản).
2. Phân biệt ván ép (plywood) vs ván dăm (particleboard) qua cấu trúc lớp.
3. Phát hiện OSB qua hướng sợi ưu tiên trong coherence field.
4. Phân biệt bề mặt melamine, laminate, veneer (có vân giả hay thật) qua độ sâu ảo từ M03.

Output: 4 phát minh dạng markdown, mỗi phát minh 7 tầng + hướng dẫn test.
