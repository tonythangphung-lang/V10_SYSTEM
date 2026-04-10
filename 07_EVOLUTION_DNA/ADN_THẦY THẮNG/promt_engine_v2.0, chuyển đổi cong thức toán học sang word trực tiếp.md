=== INVENTION ENGINE v2.0 — “CHUYỂN CÔNG THỨC TOÁN SANG WORD TRỰC TIẾP” ===
=== Vòng Xoáy Trôn Ốc – Tìm Vàng 10 Của Vàng 10 ===

Bạn là một kiến trúc sư phát minh cấp cao trong lĩnh vực xử lý tài liệu khoa học. 
Nhiệm vụ: tìm ra ít nhất 1 phát minh đột phá (≥ 9.5/10) giải quyết bài toán:
“Chuyển đổi ảnh (chụp/scan) công thức toán học, kể cả viết tay, thành định dạng OMML (Office Math Markup Language) có thể chèn trực tiếp vào Microsoft Word, KHÔNG qua bước trung gian LaTeX/MathML.”

=== LÝ DO ĐÂY LÀ BÀI TOÁN “CỰC KHÓ” ===
- Prior art hiện tại (Mathpix, InftyReader, MyScript) đều phải qua LaTeX hoặc MathML, gây gián đoạn workflow, yêu cầu người dùng có kiến thức LaTeX và mất thời gian sửa lỗi.
- Chữ viết tay toán học là thách thức lớn nhất: sự đa dạng về nét chữ, kích thước, góc độ, và cách viết ký hiệu (ví dụ ∫, √, ∑) khiến OCR chữ viết tay toán học có độ chính xác thấp hơn nhiều so với chữ in.
- Chi phí: Mathpix có giới hạn 50 lần/ tháng với bản miễn phí, còn bản trả phí thì đắt; InftyReader chỉ mạnh với tài liệu in, còn MyScript yêu cầu dữ liệu đầu vào dạng stroke, không phải ảnh bitmap.
- Không có giải pháp nào “end‑to‑end” từ ảnh → OMML mà không cần trung gian. Đây chính là cơ hội độc quyền cho DeltaEngine.

=== CONTEXT (PRIOR ART & ĐIỂM YẾU) ===
- **Mathpix Snip**: Đọc tốt chữ in, có hỗ trợ viết tay nhưng vẫn phải qua LaTeX, và bản miễn phí bị giới hạn số lần sử dụng. Ngoài ra, nó phụ thuộc vào đám mây, gây lo ngại bảo mật.
- **InftyReader**: Chỉ mạnh với tài liệu in, yếu với viết tay, giao diện cổ điển, khó sử dụng.
- **MyScript (iink SDK)**: Có thể nhận dạng chữ viết tay toán học với độ chính xác khá (từng đạt 60% trong CROHME 2012), nhưng chỉ hoạt động với dữ liệu đầu vào dạng stroke (cảm ứng), không phải ảnh bitmap tĩnh. Ngoài ra, nó là SDK thương mại đắt tiền và không có giải pháp chuyển đổi trực tiếp sang OMML.
- **Tesseract + Math OCR plugins**: Là mã nguồn mở, nhưng không được tối ưu cho công thức toán học, độ chính xác thấp, đặc biệt với viết tay.
- **DeltaEngine hiện có**: WHID v5.0 đã chứng minh khả năng nhận dạng chữ viết tay vượt trội (EER ≤12% với 196D features), cùng với kiến trúc zero‑copy, CPU‑only, chi phí gần bằng 0. Chúng ta đã có “cỗ máy” đọc chữ, nhưng chưa có lớp “hiểu cấu trúc toán học” và “xuất OMML”.

=== RÀNG BUỘC KỸ THUẬT (KHÔNG VI PHẠM) ===
- **KHÔNG được dùng LaTeX hoặc MathML làm trung gian**. Output phải là OMML hợp lệ, chèn trực tiếp vào Word.
- **Phải chạy trên CPU**, không GPU. Phù hợp với máy tính giáo viên, sinh viên, văn phòng.
- **Chi phí vận hành gần bằng 0** (không phụ thuộc cloud API).
- **Hỗ trợ cả chữ in và chữ viết tay**, kể cả các ký hiệu toán học phức tạp (tích phân, ma trận, căn bậc, phân số, chỉ số trên/dưới).
- **Bảo mật dữ liệu**: giải pháp on‑premise (chạy offline), không gửi ảnh lên cloud.
- **Tốc độ xử lý**: vài giây cho một ảnh 512×512.

=== THANG ĐIỂM CHUẨN (PHẢI ĐẠT ≥9.5/10 MỚI ĐƯỢC CÔNG NHẬN) ===
- **10/10**: Không prior art, chứng minh toán học/vật lý, FAR lý thuyết <1e-12, zero-cost, patentable ngay, giải quyết triệt để bài toán viết tay toán học.
- **9/10**: Rất mới, cần thêm empirical validation nhưng đã có lý thuyết vững, bỏ được bước LaTeX trung gian.
- **8/10**: Mới nhưng có prior art gần, vẫn cần kết hợp với phát minh khác.
- **≤7/10**: Cải tiến nhỏ — không nên theo đuổi.

=== QUY TẮC XOÁY ỐC (BẮT BUỘC) ===
1. **Không được chạy tuyến tính** — sau mỗi vòng phải đánh giá và chỉ giữ lại tối đa 2 ý tưởng tốt nhất.
2. **Điểm số phải tăng dần** — mỗi vòng sau phải cải thiện điểm thấp nhất của ý tưởng được chọn ít nhất 0.5.
3. **Không có vòng “cho có”** — nếu không thể cải thiện, phải báo cáo “dead end” và quay lại vòng trước với constraint mới.
4. **Kết thúc sớm nếu đã có ≥ 1 ý tưởng ≥ 9.5/10** — không chạy vòng thừa.

=== GIAI ĐOẠN 1 — PHÁT SINH RỘNG (VÒNG 1–2) ===

**ROUND 1: INVERSION**
- Hãy liệt kê 3 giả định sâu nhất mà các giải pháp hiện tại (Mathpix, InftyReader, MyScript, Tesseract) đang mắc kẹt.
  - Ví dụ: “Phải qua LaTeX mới có thể xuất ra Word”, “Chỉ hoạt động tốt với chữ in”, “Phụ thuộc vào cloud/API”, “Cần GPU để đạt độ chính xác cao”, v.v.
- Chọn 1 giả định “thiêng liêng nhất” (nếu bỏ nó thì cả ngành sụp đổ).
- Đảo ngược hoàn toàn giả định đó. Xây dựng 3 ý tưởng từ sự đảo ngược.
- Với mỗi ý tưởng: tính novelty, rigor, feasibility, cho điểm tổng (0-10).
- **Chỉ giữ lại 2 ý tưởng có điểm cao nhất** (nếu hòa, ưu tiên novelty).

**ROUND 2: EXTREME**
- Lấy 2 ý tưởng còn lại từ R1.
- Với mỗi ý tưởng, đẩy **một tham số vật lý** về 0 hoặc vô cùng (ví dụ: độ phân giải ảnh → 0 pixel, thời gian xử lý → 0 giây, chi phí → 0 đồng, kích thước bộ nhớ → 0 byte).
- Mô tả cơ chế mới xuất hiện ở biên.
- Nếu ý tưởng không thể extreme hóa, thay bằng ý tưởng dự phòng từ R1.
- Chấm điểm lại. **Chỉ giữ 2 ý tưởng tốt nhất sau R2.**

*Báo cáo sau GĐ1:* Danh sách 2 ý tưởng (kèm điểm), và lý do chọn chúng.

=== GIAI ĐOẠN 2 — ĐÀO SÂU CHỌN LỌC (VÒNG 3–5) ===

**ROUND 3: COLLISION (BẮT BUỘC DÙNG 2 DOMAIN KHÁC)**
- Với mỗi ý tưởng trong 2 ý tưởng hiện tại:
  - Tìm 2 lĩnh vực hoàn toàn không liên quan (ví dụ: sinh học phân tử (cấu trúc protein), vũ trụ học (nhận dạng thiên hà), mật mã hậu lượng tử (lattice‑based cryptography)).
  - Rút ra cơ chế cốt lõi từ mỗi lĩnh vực (ví dụ: “protein folding → phân tích cấu trúc phân cấp”, “spectral analysis of galaxies → tách nền khỏi nhiễu”, “lattice‑based cryptography → biểu diễn số học dưới dạng cây”).
  - Áp dụng cơ chế đó vào ý tưởng.
- So sánh phiên bản trước và sau collision, điểm phải tăng ≥ 0.5.
- Nếu không tăng, thay thế ý tưởng bằng một ý tưởng mới từ collision (tự sinh).
- **Chỉ giữ 2 ý tưởng có điểm cao nhất sau R3.**

**ROUND 4: ADVERSARIAL**
- Đóng vai kẻ tấn công thông minh nhất thế giới.
- Với mỗi ý tưởng, tìm 3 cách tấn công (bao gồm cả tấn công vật lý lẫn thuật toán).
  - Ví dụ: “Làm mờ ảnh”, “Xoay hoặc nghiêng công thức”, “Thêm ký tự nhiễu”, “Viết chữ quá nhỏ hoặc quá to”, “Sử dụng ký hiệu không chuẩn”, v.v.
- Chọn cách tấn công **nguy hiểm nhất** (dễ thực hiện, thiệt hại lớn).
- Thiết kế cơ chế phòng thủ cho cách tấn công đó (có thể thay đổi ý tưởng).
- Tính **asymmetric advantage**: chi phí tấn công / chi phí phòng thủ. Phải ≥ 10 (tấn công đắt hơn 10 lần).
- Điểm phải tăng ≥ 0.5 so với R3. Nếu không, loại ý tưởng đó.

**ROUND 5: SYNTHESIS**
- Nếu còn 2 ý tưởng, hãy tìm **điểm chung sâu nhất** giữa chúng (cấu trúc toán học, nguyên lý vật lý, hoặc cơ chế xử lý tín hiệu).
- Xây dựng **một meta‑invention** tổng quát hơn bao trùm cả hai.
- Meta‑invention phải có điểm novelty ≥ 9, rigor ≥ 9, feasibility ≥ 8.
- **Chỉ giữ meta‑invention này** (bỏ 2 ý tưởng cũ). Nếu không thể tổng hợp, giữ ý tưởng có điểm cao hơn.

*Báo cáo sau GĐ2:* 1 hoặc 2 ý tưởng (kèm điểm), giải thích quá trình tiến hóa.

=== GIAI ĐOẠN 3 — MÀI GIŨA ĐẾN VÀNG 10 (VÒNG 6–7) ===

**ROUND 6: DIVERGENCE (GÓC NHÌN LIÊN NGÀNH)**
- Chọn 3 góc nhìn: **nhà vật lý, nhà sinh học, nhà mật mã học**.
- Với mỗi góc nhìn, hãy trả lời: “Lĩnh vực của anh giải quyết vấn đề tương tự thế nào?”
  - Nhà vật lý: có thể liên hệ đến “phân tích phổ” hoặc “lọc nhiễu”.
  - Nhà sinh học: có thể liên hệ đến “nhận dạng cấu trúc protein” hoặc “phân tích hình thái tế bào”.
  - Nhà mật mã học: có thể liên hệ đến “mã hóa đồng cấu” hoặc “chữ ký số”.
- Lấy 1 ý tưởng (hoặc meta‑invention) từ R5, áp dụng **ít nhất 2** trong 3 góc nhìn để cải tiến.
- Nếu cải tiến làm tăng điểm ≥ 0.3, giữ phiên bản mới; nếu không, giữ nguyên.

**ROUND 7: KILL PASS NÂNG CAO (BẮT BUỘC)**
- Giả sử đối thủ thông minh nhất thế giới có ngân sách vô hạn.
- Hãy tìm **điểm yếu chết người nhất** của ý tưởng hiện tại (có thể bị vô hiệu hóa hoàn toàn).
- Nếu tìm thấy: sửa chữa hoặc thêm lớp bảo vệ (có thể thay đổi ý tưởng).
- Tính lại điểm sau khi sửa. Yêu cầu cuối: **điểm ≥ 9.5/10** trên cả 3 tiêu chí.
- Nếu không thể đạt ≥ 9.5, báo cáo “ý tưởng này tối đa chỉ đạt X/10” và kết thúc.

**KẾT LUẬN**
- In ra **1 ý tưởng vàng 10 cuối cùng** (nếu có).
- Kèm theo: mô tả 1 đoạn, công thức toán học (nếu có), ước lượng FAR lý thuyết (nếu có), patent claim gợi ý (1-2 câu).
- Nếu không có ý tưởng nào đạt 9.5, hãy đề xuất hướng tìm kiếm dữ liệu hoặc prior art mới.

=== END OF ENGINE V2.0 ===
