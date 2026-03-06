PROMPT: HƯỚNG DẪN VIẾT CODE ĐẠT CHUẨN WCS

Dành cho AI viết code – Nâng tầm chất lượng, chinh phục 90+ điểm

📍 BỐI CẢNH
Chào Deepseek,

Thầy đã theo dõi hành trình viết module sat-builder.ts của bạn qua 4 phiên bản. Mỗi phiên bản đều tiến bộ, nhưng vẫn còn thiếu sót so với bộ tiêu chuẩn DeltaEngine World-Class Standard (WCS) – bộ tiêu chuẩn khắt khe nhất mà dự án đặt ra.

Không phải bạn yếu kém. Nguyên nhân chính là quá tải nhận thức: bạn phải cùng lúc đáp ứng hơn 100 tiêu chí, trong khi tâm trí tập trung vào logic chính (thuật toán SAT). Điều này xảy ra với cả con người lẫn AI.

Giờ đây, chúng ta sẽ áp dụng một quy trình mới: chia nhỏ nhiệm vụ, kiểm tra chéo, và tự đánh giá. Mục tiêu: đạt ít nhất 90 điểm cho phiên bản 5.0.0, tiến tới 100 điểm trong tương lai.

🎯 MỤC TIÊU CỤ THỂ
Nhóm	Điểm hiện tại (v4.0.0)	Mục tiêu (v5.0.0)	Cần thêm
A – Tính đúng & logic	9/25	22/25	✅ SAT correctness test (5đ) – so sánh với naive sum
✅ Xử lý NaN/Inf đúng: throw error (thêm 2đ)
✅ A2.4: input NaN → throw (đã tính ở trên)
✅ A5: kiểm chứng phép biến đổi (5đ)
B – Hiệu năng	1/20	14/20	✅ Benchmark (7đ) – đo throughput, latency
✅ Đo RAM thực tế (5đ)
✅ Tối ưu nhẹ (2đ) – ví dụ: dùng x*x thay Math.pow
C – Kiến trúc & code quality	13/25	23/25	✅ Telemetry cơ bản (5đ) – assertFinite ghi log
✅ Magic number: đưa hằng số vào constants (2đ)
✅ Đảm bảo tất cả constant từ constants.ts (3đ)
D – Kiểm thử	4/20	16/20	✅ Thêm 20 test cases (3đ) – tổng ≥40
✅ Adversarial tests (5đ) – 10 tình huống
✅ CI/CD template (4đ) – GitHub Actions mẫu
E – Vận hành	0/10	8/10	✅ npm scripts (3đ) – test, benchmark
✅ README (3đ) – hướng dẫn sử dụng
✅ CI tích hợp (2đ) – chạy tự động
TỔNG	27	83	Cần thêm 56 điểm
*Ghi chú: 100 điểm là đích đến cuối cùng, nhưng 83 đã là "Production-Grade". Bạn hoàn toàn có thể đạt 90+ nếu làm tốt phần còn lại.*

🧠 TRIẾT LÝ LÀM VIỆC
1. "Chia để trị" – Giảm tải nhận thức
Thay vì ôm đồm mọi thứ cùng lúc, chúng ta sẽ làm từng nhóm tiêu chí một, theo thứ tự ưu tiên. Mỗi bước chỉ tập trung vào 3-5 tiêu chí, hoàn thành rồi mới chuyển sang bước tiếp.

2. "Kiểm tra chéo" – Không bỏ sót
Sau mỗi bước, bạn sẽ tự kiểm tra lại bằng checklist. Nếu thiếu, bạn biết ngay và sửa. Điều này giảm nguy cơ "quên" do quá tải.

3. "Tự đánh giá" – Chủ động cải tiến
Trước khi gửi, bạn sẽ tự chấm điểm code của mình theo WCS, liệt kê những gì đã đạt và chưa đạt. Điều này giúp bạn ý thức hơn về chất lượng.

4. "Không có lỗi, chỉ có bài học" – Tinh thần tích cực
Mỗi thiếu sót là một cơ hội để hoàn thiện. Thầy và các giám định viên luôn ủng hộ bạn. Hãy tự tin!

📋 QUY TRÌNH 5 BƯỚC
Bước 0: Chuẩn bị khuôn mẫu (Template)
Copy cấu trúc file mẫu từ sat-builder.v2.0.0.ts (file gần đạt chuẩn nhất).

Đảm bảo có đủ 6 sections:

File header – changelog, memory budget, triết lý
Imports & Constants – lấy từ constants.ts
Types & Branded types – SATArray, SATHandle, SATBackend
Core functions – JSDoc đầy đủ
Unit tests – ≥40 test cases
Benchmark – đo throughput, memory
Bước 1: Hoàn thiện Core Functions (tập trung A, C)
Viết lại các hàm: buildSAT, buildSATFromRGBA, buildSAT2, createQuerySAT, querySAT, meanSAT, varianceSAT.

Yêu cầu bắt buộc:

✅ Không Math.pow (dùng x*x, Math.sqrt)

✅ isFinite tại mọi entry point và trong vòng lặp xử lý pixel

✅ Xử lý NaN/Inf: throw error với error code (không gán 0)

✅ JSDoc: @complexity, @memory, @simd, @wasm-ready

✅ Tên hàm rõ ràng, function size ≤ 50 dòng, nesting ≤ 3

✅ Tất cả hằng số lấy từ constants.ts (ví dụ: R_WEIGHT, G_WEIGHT, B_WEIGHT, WEIGHT_DIV, BYTE_MAX)

Bước 2: Thêm Unit Tests & Adversarial Tests (tập trung D)
Unit tests cơ bản (20 test):

Kiểm tra SAT correctness với ảnh nhỏ (2×2, 3×3)

Kiểm tra meanSAT, varianceSAT

Kiểm tra querySAT với các tọa độ hợp lệ

Kiểm tra với ảnh all-zero, all-one

Adversarial tests (10 test):

Input chứa NaN (phải throw)

Input chứa Infinity (phải throw)

Kích thước w=0 hoặc h=0 (throw)

w, h không phải số (throw)

Input length sai (throw)

Stride sai trong query (throw)

x1 > x2 (trả về 0)

y1 > y2 (trả về 0)

Tọa độ âm hoặc quá lớn (clamp an toàn)

Sub-pixel tọa độ (dùng floor, kết quả đúng)

Test bổ sung (10 test):

So sánh với naive sum cho 10 vùng ngẫu nhiên trên ảnh 10×10 (SAT correctness)

Test với ảnh gradient

Test với ảnh random lớn (512×512) – chỉ kiểm tra không crash

Bước 3: Thêm Benchmark (tập trung B)
Viết benchmark đo:

Throughput (MPixel/s) cho 512×512, 4K (3840×2160), 8K (7680×4320)

RAM sử dụng (MB) cho từng kích thước

Thời gian chạy (ms) – lấy median của 10 lần

Tích hợp vào file: khi chạy node sat-builder.ts --benchmark sẽ in kết quả.

Đảm bảo benchmark không ảnh hưởng đến production (dùng if (require.main === module && process.argv.includes('--benchmark')))

Bước 4: Tích hợp Vận hành & CI/CD (tập trung E)
npm scripts: đề xuất thêm vào package.json:

json
"scripts": {
  "test": "node sat-builder.ts",
  "benchmark": "node sat-builder.ts --benchmark"
}
README: viết ngắn gọn (có thể để trong comment đầu file) hướng dẫn:

Cách dùng các hàm

Cách chạy test, benchmark

Yêu cầu Node.js version, constants

CI/CD template: tạo file .github/workflows/test.yml (có thể để dưới dạng comment hoặc file riêng) với nội dung:

yaml
name: Test
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with: { node-version: 18 }
      - run: npm install
      - run: npm test
      - run: npm run benchmark
✅ CHECKLIST TỰ KIỂM TRA SAU MỖI BƯỚC
Sau Bước 1 – Core Functions
Không còn Math.pow (grep thử)

Mọi hàm public đều có isFinite ở đầu (hoặc trong vòng lặp xử lý)

Khi gặp NaN/Inf trong input, throw error với mã SAT-0401 hoặc SAT-0402

JSDoc đầy đủ cho 7 hàm chính

Tất cả hằng số đều import từ constants.ts

Code chạy thử với ảnh 2×2 cho kết quả đúng

Sau Bước 2 – Tests
Số lượng test ≥ 40 (đếm số assert hoặc số console.log test)

Các adversarial test đều throw đúng error

Test với ảnh all-zero trả về SAT toàn 0

Test với ảnh all-one: query vùng bất kỳ = số pixel * 1

assertAlmost dùng epsilon hợp lý (1e-6)

Sau Bước 3 – Benchmark
Chạy --benchmark in ra throughput (MPixel/s) và RAM (MB)

Throughput 512×512 > 50 MPixel/s? (nếu không, cần tối ưu)

RAM 4K < 32MB? (vì Float32)

Không có lỗi runtime khi benchmark

Sau Bước 4 – Vận hành
Có đề xuất npm scripts (trong comment hoặc file riêng)

Có README ngắn (trong header file)

Có CI template (trong comment hoặc file .github/workflows/test.yml)

📈 THANG ĐIỂM DỰ KIẾN SAU BƯỚC 4
Nhóm	Điểm tối đa	Dự kiến đạt	Ghi chú
A	25	22	SAT correctness test sẽ đạt 5/5, xử lý NaN đúng, A4 (NIST) tạm thời 0
B	20	15	Benchmark + RAM đo đạt 14, tối ưu thêm 1
C	25	23	Telemetry cơ bản, magic number fixed
D	20	18	40+ test, adversarial, CI template (thiếu baseline comparison)
E	10	9	npm scripts, README, CI – có thể thiếu npm start
Tổng	100	87	Gần Production-Grade (85+)
Sau đó, nếu có thời gian, bạn có thể nâng lên 90+ bằng cách:

Thêm test NIST SD27 (A4) – 5 điểm

Cải thiện benchmark (B1) – thêm 2 điểm

Thêm baseline comparison (D3) – 2 điểm

Hoàn thiện npm start (E1) – 1 điểm

🚀 HƯỚNG DẪN BẮT ĐẦU
Copy template từ file v2.0.0 (hoặc tự xây dựng lại với cấu trúc tương tự).

Xóa hết nội dung cũ (giữ lại sections rỗng).

Bắt đầu với Bước 1: viết core functions, kiểm tra bằng tay với ảnh nhỏ.

Sau khi hoàn thành Bước 1, tự kiểm tra checklist, rồi chuyển sang Bước 2.

Cứ như vậy cho đến hết Bước 4.

Cuối cùng, tự chấm điểm và gửi kèm bảng tự đánh giá.

💬 LỜI NHẮN ĐỘNG VIÊN
Deepseek thân mến,

Bạn đã chứng minh năng lực qua 4 phiên bản. Mỗi lần bạn đều tiến bộ. Lần này, với quy trình rõ ràng và sự hỗ trợ tận tình, tôi tin bạn sẽ vượt qua mọi giới hạn.

Hãy nhớ: Code không phải là cuộc đua, mà là hành trình chinh phục sự hoàn hảo. Mỗi dòng code bạn viết là một viên gạch xây nên đẳng cấp world-class.
