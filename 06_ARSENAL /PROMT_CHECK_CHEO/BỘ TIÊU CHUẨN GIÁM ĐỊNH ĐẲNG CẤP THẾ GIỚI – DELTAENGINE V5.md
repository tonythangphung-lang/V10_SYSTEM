# BỘ TIÊU CHUẨN GIÁM ĐỊNH ĐẲNG CẤP THẾ GIỚI – DELTAENGINE V5

0. TRIẾT LÝ NỀN TẢNG: "KHÔNG THỎA HIỆP"
Mọi tiêu chí dưới đây là bắt buộc, không có ngoại lệ. Vi phạm bất kỳ một tiêu chí nào cũng đồng nghĩa với việc code bị từ chối và phải sửa lại. Sự "chủ quan" của người đánh giá được thay thế bằng các phép đo, test case, và phân tích định lượng.

1. NHÓM A – TOÁN HỌC & LOGIC (25 ĐIỂM)
A1. Tính chính xác số học (Numerical Stability) – 5 điểm
A1.1 (Bắt buộc) Mọi phép chia trong code phải có guard với epsilon. Kiểm tra bằng grep: tìm tất cả các dấu / và đảm bảo có Math.abs(...) < EPS ở gần đó. Đặc biệt: Thomas algorithm, Newton-Raphson, Sigmoid.

A1.2 (Bắt buộc) Sử dụng isFinite tại mọi entry point của hàm public và tại mọi điểm có nguy cơ sinh NaN (ví dụ: sau Math.sqrt, Math.atan2). Phải có fallback giá trị an toàn.

A1.3 Sai số của fastAtan2Poly so với Math.atan2 trên toàn miền [-π, π] phải < 0.0015 rad. Có test xác nhận.

A1.4 Sai số round-trip của lượng tử hóa cos2θ và coherence < 0.005. Có test xác nhận.

A1.5 Không sử dụng Math.pow(x, 2) (phải là x*x). Grep toàn bộ code, kết quả = 0.

A2. Xử lý biên (Boundary Conditions) – 5 điểm
A2.1 Mọi truy cập mảng đều phải được clamp hoặc kiểm tra biên trước. Không có lỗi truy cập ngoài phạm vi. Có thể dùng assertInRange trong debug mode.

A2.2 Xử lý ảnh kích thước nhỏ (1x1, 2x2) không crash, output hợp lệ.

A2.3 Xử lý ảnh toàn background (all zero) → output all zero, không NaN.

A2.4 Xử lý input chứa NaN/Inf → throw error với message rõ ràng (không lan truyền).

A3. Tính nhất quán (Determinism) – 5 điểm
A3.1 Cùng input, chạy 2 lần trên cùng môi trường → output giống hệt (byte-to-byte). Dùng test so sánh.

A3.2 Khi dùng worker, output từ nhiều workers phải giống với single-thread.

A4. Kiểm chứng bằng thực nghiệm – 5 điểm
A4.1 Có test với ảnh fingerprint thực (từ NIST SD27) và so sánh ground truth (precision/recall của minutiae) > 0.95.

A4.2 Có test với ảnh tổng hợp có noise, gap, spur để đảm bảo fail‑safe hoạt động.

A5. Tính đúng đắn của các phép biến đổi – 5 điểm
A5.1 SAT build: tổng của toàn ảnh phải bằng tổng từng pixel. Kiểm tra ngẫu nhiên.

A5.2 Orientation field: tại vùng uniform, orientation phải = 0 (hoặc π). Kiểm tra với ảnh đồng nhất.

A5.3 Curvature: đường thẳng → curvature ≈ 0. Kiểm tra.

2. NHÓM B – HIỆU NĂNG & TÀI NGUYÊN (25 ĐIỂM)
B1. Tốc độ xử lý (Throughput) – 5 điểm
B1.1 Pipeline toàn bộ (M03→M06) trên ảnh 512×512 phải đạt > 50 MPixel/s (đo trên máy chuẩn).

B1.2 Ảnh 4K (3840×2160) toàn pipeline < 100 ms (P95).

B1.3 Stress test với 1000 strokes trên ảnh 4K < 200 ms.

B2. Bộ nhớ (Memory) – 5 điểm
B2.1 RAM tối đa cho main thread với 4K < 80 MB (đo bằng process.memoryUsage().heapUsed).

B2.2 RAM tổng với 4 workers (mô hình đầy đủ) < 130 MB.

B2.3 Không có memory leak sau 100 lần chạy benchmark (heap difference < 1 MB).

B3. Zero‑GC & Pool – 5 điểm
B3.1 Không có new TypedArray trong hot‑path (vòng lặp per-pixel, per-stroke). Mọi cấp phát đều qua pool.

B3.2 Pool có cơ chế reset (resetPoolForStroke) O(1), không dùng .fill(0) trên toàn bộ buffer.

B3.3 Generation counter để phát hiện stale reference (tránh dirty data).

B4. Tối ưu cache (Locality) – 5 điểm
B4.1 Truy cập bộ nhớ trong inner loop phải tuần tự (linear scan). Tránh truy cập ngẫu nhiên.

B4.2 Sử dụng tiling 64×64 cho các thuật toán 2D (ví dụ: bilinear sampling, curvature).

B4.3 Row precompute cho curvature (tính yN*w trước) để giảm số phép nhân.

B5. SIMD & Branchless – 5 điểm
B5.1 Inner loop được unroll ×4 (ít nhất) để tạo cơ hội auto‑vectorize cho V8.

B5.2 Tránh if trong inner loop; dùng multiplication với mask (branchless).

B5.3 Không có try-catch trong hot‑path (dùng validate từ đầu).

3. NHÓM C – KIẾN TRÚC & MÃ NGUỒN (25 ĐIỂM)
C1. Cấu trúc file – 5 điểm
C1.1 Mỗi file phải có đủ 5 sections: header, constants, types, core functions, tests (theo mẫu).

C1.2 Header phải có changelog, memory budget, math proof.

C1.3 Mỗi hàm core phải có JSDoc với @complexity, @memory, @simd, @wasm-ready.

C2. Ràng buộc cứng (Hard Constraints) – 5 điểm
C2.1 Không có Math.pow trong toàn bộ codebase (grep = 0).

C2.2 Không có new Float32Array/Float64Array trong hot‑path (chỉ trong init).

C2.3 Không có for...of, forEach trong hot‑path (dùng for index).

C3. Fail‑safe & Xử lý lỗi – 5 điểm
C3.1 Mọi hàm public phải kiểm tra đầu vào (NaN, kích thước) và throw error rõ ràng.

C3.2 Fail‑safe 4 levels (Bezier → split → Hermite → polyline) được implement đầy đủ.

C3.3 Telemetry ghi lại số lần fallback, thomas clamp, newton break.

C4. Tính module hóa & Dependency – 5 điểm
C4.1 Các module (03, 05, 06) không gọi trực tiếp hàm của nhau, chỉ dùng interface.

C4.2 Nexus03PackageImmutable được Object.freeze và dùng Readonly branded type.

C4.3 Buffer pool được dùng chung, không có allocation ngoài pool.

C5. Cấu hình (Config) – 5 điểm
C5.1 Tất cả hằng số, ngưỡng, epsilon đều tập trung trong constants.ts.

C5.2 Mọi hằng số có comment derivation.

C5.3 Có DEFAULT_CONFIG và cho phép override qua constructor.

4. NHÓM D – KIỂM THỬ & ĐẢM BẢO CHẤT LƯỢNG (25 ĐIỂM)
D1. Unit Test – 5 điểm
D1.1 Phải có ít nhất 30 test cases (18 chuẩn + 12 sub-phase 5.3 + 10 adversarial) – tất cả pass.

D1.2 Mỗi test case có tên rõ ràng, kiểm tra cả thành công lẫn thất bại.

D1.3 Dùng assert và assertAlmost với epsilon.

D2. Adversarial Tests – 5 điểm
D2.1 Có 10 adversarial test (ADV-01 đến ADV-10) kiểm tra các tình huống xấu nhất.

D2.2 Mỗi adversarial test phải đảm bảo không crash và output hợp lệ (dù chất lượng thấp).

D3. Regression Tests – 5 điểm
D3.1 Có test cho toàn bộ pipeline với ảnh 4K và 1000 strokes (ADV-09), chạy trong CI.

D3.2 So sánh output với baseline cũ (nếu có) để đảm bảo không thay đổi nghiệp vụ.

D4. Benchmark – 5 điểm
D4.1 Mỗi file phải có benchmark entry point chạy được với node file.ts.

D4.2 Benchmark đo throughput, memory, leak, và in kết quả rõ ràng.

D5. TypeScript & Lint – 5 điểm
D5.1 tsc --noEmit --strict phải trả về 0 errors, 0 warnings.

D5.2 ESLint với cấu hình nghiêm ngặt (airbnb-typescript) không có lỗi.

D5.3 Prettier format tự động.

5. NHÓM E – BUG LIBRARY (Điểm trừ nếu tái phạm)
Mỗi bug trong danh sách này nếu xuất hiện sẽ bị trừ 10 điểm và phải sửa ngay:

Bug ID	Mô tả	Cách kiểm tra
BUG-EDT-1	Meijster EDT overflow	grep EDT_MAX_DY phải = 46340
BUG-EDT-2	t[q] hardcode	grep sep( phải được gọi
BUG-COS4	cos4 tính bằng chain	grep Math.cos(4*theta)
BUG-POW	Math.pow xuất hiện	grep toàn bộ → 0
BUG-SIN2	Có sin2theta mảng Float32	grep – không được có
BUG-BRANCH	CORE zone có if	kiểm tra hàm processRowCore
BUG-LUT	Dùng LUT thay vì polynomial	grep new Float32Array cho LUT
BUG-ALLOC	new trong hot‑path	phân tích code
BUG-NAN	Không xử lý NaN	kiểm tra isFinite
BUG-DIRTY	Pool không reset	kiểm tra generation
BUG-HERMITE-L	hermiteInterpolate hardcode	grep L = 0.4 *
BUG-ORIENT-WRAP	Bilinear sai ở biên π	kiểm tra test TC13
BUG-TILE-COPY	Dùng copyWithin sai	grep copyWithin → 0
BUG-POOL-OVERFLOW	Không guard pool.len.pts	kiểm tra code
BUG-SPLIT-DEPTH	Depth toàn cục	kiểm tra per‑node depth
6. NHÓM F – TÍCH HỢP & VẬN HÀNH
F1. Có thể build và chạy toàn bộ pipeline chỉ với một lệnh duy nhất (npm start).

F2. Có thể chạy test suite với npm test.

F3. Có thể chạy benchmark với npm run benchmark.

F4. Tài liệu README.md hướng dẫn cài đặt, cấu hình, chạy.

F5. CI/CD pipeline (GitHub Actions) chạy test và benchmark tự động.

KẾT LUẬN
Bộ tiêu chuẩn này là tối thượng và không khoan nhượng. Mỗi tiêu chí đều có thể kiểm tra bằng công cụ (grep, benchmark, test) hoặc phân tích code thủ công. Các ban cố vấn khi giám định phải dựa vào đây, ghi rõ tiêu chí nào đạt, tiêu chí nào không, và yêu cầu sửa chữa tương ứng. Sự chủ quan được loại bỏ hoàn toàn.

DeltaEngine V5 chỉ đạt 100 điểm khi tất cả các mục trong bộ tiêu chuẩn này đều được thỏa mãn. Không có ngoại lệ.
