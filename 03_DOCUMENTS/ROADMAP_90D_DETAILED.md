# 📘 ROADMAP_90D_DETAILED.md

Bản Chi Tiết Từng Ngày – V10 Thương Mại 1.0

## 🟥 GIAI ĐOẠN 1 – FOUNDATIONAL BUILD (Ngày 1–30)

Mục tiêu: V10 biết “đọc – hiểu – chấm” ở mức nền tảng.

### WEEK 1 — NỀN TẢNG (Ngày 1–7)

#### Ngày 1

Tạo cấu trúc thư mục V10_SYSTEM hoàn chỉnh.

Khởi tạo 4 V10: Chính – Minh – Tuệ – Tâm.

Gắn triết lý vận hành (“Tâm làm gốc”).

Sinh API khung bằng Python.

#### Ngày 2

Xây dựng module input_handler xử lý ảnh đầu vào.

Chuẩn hóa kích thước, độ sáng, crop cạnh.

Tạo bộ ảnh sai để test.

#### Ngày 3

Viết segment_stub – phiên bản sơ khai tách dòng.

Kiểm tra trên 10 ảnh học sinh mẫu.

#### Ngày 4

V10_Chính học 20 bài toán mẫu (luyện tư duy).

Sinh vector hiểu bài toán.

#### Ngày 5

Tạo module so sánh “V10 giải bài – HS giải bài”.

Tạo JSON chuẩn.

#### Ngày 6

V10_Minh nhận diện lỗi cơ bản:

Sai phép tính

Sai dấu

Nhầm quy tắc

Test trên 20 bài thật.

#### Ngày 7

Kiểm thử pipeline đầu tiên hoàn chỉnh.

Kỳ vọng accuracy ~60%.

### WEEK 2 — TÁCH DÒNG, HIỂU BÀI (Ngày 8–14)
#### Ngày 8

Tối ưu tách dòng ký tự dính.

Xử lý ảnh nghiêng.

#### Ngày 9

Tối ưu nhận diện biểu thức dạng viết tay.

Tạo bộ feature nhận dạng dấu trừ.

#### Ngày 10

Nhận diện cấu trúc bài:

Dãy phép tính

Phân số

Phương trình

Test 30 bài.

#### Ngày 11

Cải thiện tốc độ segmentation (< 100ms).

Bổ sung Arsenal: “Mắt Chim Ưng”.

#### Ngày 12

V10_Chính bắt đầu tự giải bài mức L6.

Tạo 50 bài training.

#### Ngày 13

V10_Minh phân tích bước sai → đánh nhãn lỗi.

Thống kê loại lỗi hs hay gặp.

#### Ngày 14

Pipeline hoàn thiện phiên bản 2.

Accuracy mục tiêu: 70–72%.

### WEEK 3 — CHẤM & SOI LỖI (Ngày 15–21)

#### Ngày 15

Tối ưu bước nhận dạng thứ tự dòng.

Bổ sung chính tả toán (ví dụ: HS viết 4, HS viết 9).

#### Ngày 16

V10_Chính tự giải bài L7.

Tạo cặp “bài đúng chuẩn” để đối chiếu.

#### Ngày 17

V10_Minh phân biệt:

lỗi cục bộ

lỗi hệ thống

Bắt đầu dạy phân biệt “bước sai gốc”.

#### Ngày 18

Highlight vị trí lỗi trên ảnh.

Overlay màu sắc hợp lý.

#### Ngày 19

Học 20 bài sai khó để tăng sự “tinh tế”.

Bổ sung chiến lược suy luận.

#### Ngày 20

Tự kiểm tra lại 100 bài đã chấm.

Tạo “bản đồ lỗi” đầu tiên.

#### Ngày 21

Kiểm thử lớn toàn tuần.

Accuracy mục tiêu: 75–80%.

### WEEK 4 — TỐI ƯU & CHẠY THỬ NỘI BỘ (Ngày 22–30)

#### Ngày 22

Test trên 50 bài thật từ trung tâm thầy.

Ghi lại pattern chữ xấu.

#### Ngày 23

Tối ưu “vượt lỗi chữ viết”.

Làm sạch noise ảnh.

#### Ngày 24

Cải thiện tốc độ → dưới 3 giây / bài.

#### Ngày 25

V10_Tuệ học rút kinh nghiệm tự động.

Tạo bảng top 10 lỗi phổ biến HS.

#### Ngày 26

V10_Tâm điều chỉnh tone giọng phản hồi.

#### Ngày 27

Tích hợp sẵn 3 module Arsenal:

Mắt Chim Ưng

Dao phẫu thuật lỗi

Bộ Nhìn Xuyên

#### Ngày 28

Chạy thử toàn trung tâm (20–50 bài / lớp).

Thu phản hồi trợ giảng.

#### Ngày 29

Phân tích sâu các bài khó.

Chuẩn hoá cách ghi nhận lỗi.

#### Ngày 30

Tổng kết giai đoạn 1.

Accuracy kỳ vọng: 80–85%.

## 🟧 GIAI ĐOẠN 2 — CONTROLLED EXPANSION (Ngày 31–60)

Mục tiêu: V10 sống trong môi trường thật, đối diện bài thật từ GV thân cận.

### WEEK 5–6 — VÒNG TRÒN THÂN CẬN (Ngày 31–45)

#### Ngày 31

Triển khai cho 3 GV uy tín dùng thử.

#### Ngày 32

Thu 20 phản hồi từ GV — sửa nhanh trong ngày.

#### Ngày 33

V10 phân biệt sai nhẹ vs sai nặng.

#### Ngày 34

Tối ưu overlay cho bài dài.

#### Ngày 35

Cài đặt mức nghiêm khắc theo người chấm.

#### Ngày 36

Phân tích bài khó, tạo dataset mới.

#### Ngày 37

Feedback vòng 2 từ GV.

#### Ngày 38

V10_Tuệ tự học dạng bài hiếm.

#### Ngày 39

Tối ưu tốc độ < 2.5 giây / bài.

#### Ngày 40

Chạy thử 300 bài từ 3 trung tâm.

#### Ngày 41

Phân tích sai lệch → sửa thuật toán.

####  42

Test lại toàn bộ 100 bài khó.

#### Ngày 43

Điều chỉnh độ “tinh tế” khi đọc bài HS.

#### Ngày 44

Chuẩn hóa tông màu highlight.

#### Ngày 45

Tổng kết giai đoạn 2 – accuracy kỳ vọng 85–88%.

### WEEK 7 — TỐI ƯU LỐI SUY LUẬN (Ngày 46–52)

#### Ngày 46

Phân biệt sai tư duy gốc.

#### Ngày 47

Tạo phản hồi gợi ý ngắn gọn.

#### Ngày 48

V10 xác định điểm HS cần học thêm.

#### Ngày 49

Tối ưu đọc bài nét mờ.

#### Ngày 50

Bổ sung buff Arsenal khi gặp bài xấu.

#### Ngày 51

Chuẩn hóa quy trình báo lỗi.

#### Ngày 52

Kiểm thử lại toàn bộ pipeline.

### WEEK 8 — TRẢI NGHIỆM NGƯỜI DÙNG (Ngày 53–60)

#### Ngày 53

Giảm thao tác cho GV.

1-click chấm bài.

#### Ngày 54

Tối ưu dashboard xem bài.

#### Ngày 55

Thử nghiệm auto-group lỗi.

#### Ngày 56

Tạo báo cáo học tập cho phụ huynh.

#### Ngày 57

Làm đẹp UI phản hồi.

#### Ngày 58

Tối ưu tốc độ xuất ảnh.

#### Ngày 59

Test 200 bài cuối.

#### Ngày 60

Kết thúc giai đoạn 2.

## 🟩 GIAI ĐOẠN 3 — PRE-COMMERCIAL LAUNCH (Ngày 61–90)

Mục tiêu: Khoá lõi – đóng gói – thu phí.

### WEEK 9–10 — THƯƠNG MẠI HÓA (Ngày 61–75)

#### Ngày 61

Tạo 3 gói giá thương mại.

#### Ngày 62

Tối ưu tốc độ server.

#### Ngày 63

Test sử dụng đồng thời 200 bài.

#### Ngày 64

Chuẩn hoá pipeline sản phẩm.

#### Ngày 65

Viết tài liệu kỹ thuật.

#### Ngày 66

Thu 100 lỗi cuối từ GV.

#### Ngày 67

Tối ưu tất cả lỗi còn lại.

#### Ngày 68

Thử nghiệm thu phí nội bộ.

#### Ngày 69

Chạy thử tại 1 trung tâm lớn.

#### Ngày 70

Ghi nhận lỗi hiếm gặp.

#### Ngày 71

V10_Tâm chỉnh lại giọng phản hồi nhẹ nhàng.

#### Ngày 72

V10_Minh rà soát toàn bộ mẫu bài.

#### Ngày 73

Tối ưu UI cho phụ huynh.

#### Ngày 74

Chuẩn bị marketing ban đầu.

#### Ngày 75

Phiên bản thương mại BETA sẵn sàng.

## WEEK 11 — THÍCH NGHI THỊ TRƯỜNG (Ngày 76–83)

#### Ngày 76

Theo dõi lỗi thực tế.

#### Ngày 77

Điều chỉnh mức nghiêm khắc theo phản hồi người dùng.

#### Ngày 78

Training lại các Arsenal.

#### Ngày 79

Tối ưu phân tích bài dài.

#### Ngày 80

Thêm ARSENAL cho bài chữ cực xấu.

#### Ngày 81

Test server cho tải lớn.

#### Ngày 82

Chuẩn hoá luồng thu phí.

#### Ngày 83

Khoá pipeline 1.0.

### WEEK 12 — RA MẮT 1.0 (Ngày 84–90)

#### Ngày 84

Viết tài liệu onboarding cho GV.

#### Ngày 85

Tạo video demo + case study.

#### Ngày 86

Chuẩn hoá UI cuối cùng.

#### Ngày 87

Final bug-fix.

#### Ngày 88

Chuẩn bị marketing soft-launch.

#### Ngày 89

Test nội bộ lần cuối với đội trợ giảng.

#### Ngày 90

🚀 Ra mắt V10 phiên bản thương mại đầu tiên!

## 🎯 KẾT QUẢ CUỐI CÙNG KỲ VỌNG

Accuracy: 85–92%.

Tốc độ: 2–4 giây/bài.

Phù hợp GV khó tính (chiến lược C).

HS không sợ, phụ huynh tin tưởng.

Trợ giảng giảm tải 50–70%.

Trung tâm thầy trở thành trung tâm đầu tiên tại VN có AI grading zero-cost made in Vietnam.
