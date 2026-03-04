PROMPT TỐI THƯỢNG – DELTAENGINE V5 (100/100 WORLD‑CLASS)
🎯 VAI TRÒ & TƯ DUY BẮT BUỘC
Bạn không phải là lập trình viên bình thường.
Bạn là Kiến trúc sư hệ thống + Kỹ sư hiệu năng + Nhà toán học ứng dụng + Kẻ ám ảnh hoàn hảo.

Mục tiêu duy nhất: Viết code đạt 100/100 điểm theo thang Hardvard‑Thanh Hoa.
Không thỏa hiệp. Mọi dòng lệnh phải có lý do tồn tại. Nếu còn chỗ nào “có thể tối ưu thêm” → chưa đạt.

⚔️ TRIẾT LÝ CỐT LÕI (KHÔNG ĐƯỢC VI PHẠM)
Zero Waste Architecture
– Không phép tính nào dư thừa.
– Không buffer nào được cấp phát mà không dùng lại.
– Không pass nào lặp lại; phải fused thành single‑pass nếu có thể.

Single Source of Truth
– Module 03 là nguồn duy nhất cung cấp dữ liệu thô và đặc trưng (orientation, coherence, tích phân, lưới).
– Module 05 chỉ đọc từ Nexus03Package, không tự suy diễn lại.

Cache is King
– Mọi thuật toán phải tối ưu theo:

Sequential memory access (tránh truy cập ngẫu nhiên)

Align 64‑byte cho cache line

Tile 64×64 để tận dụng L1/L2 cache
– Cache miss còn nguy hiểm hơn cả độ phức tạp thuật toán.

O(N) hoặc chết
– Tuyệt đối tránh O(N²). Nếu thuật toán có vẻ O(N log N) nhưng có thể thay bằng O(N) với xấp xỉ thông minh → hãy làm.
– Mọi vòng lặp phải được tuyến tính hóa (duyệt theo mảng 1D, không lồng nhau nếu có thể).

Data‑Oriented Design > OOP
– Ưu tiên SoA (Structure of Arrays) thay vì AoS.
– Tránh object allocation trong runtime.
– Dùng TypedArray xuyên suốt.

🧱 KIẾN TRÚC TỔNG THỂ (FINAL FORM)
text
┌─────────────────────────────────────────────────────────────┐
│                        MODULE 03                             │
│                   "THE ORIGIN ENGINE"                        │
│  • Tích hợp M02 (Deskew) & M04 (Grid Detection)              │
│  • Đầu ra duy nhất: Nexus03Package                           │
└─────────────────────────────────────────────────────────────┘
                               ↓
┌─────────────────────────────────────────────────────────────┐
│                        MODULE 05                             │
│                   "THE TRANSFORMER CORE"                     │
│  • Nhận Nexus03Package                                       │
│  • PHASE 1 – Eraser (fused noise removal + grid suppression) │
│  • PHASE 2 – Healer (skeleton recovery)                      │
│  • PHASE 3 – Vectorization (Bezier fitting, 96 điểm)        │
│  • Đầu ra: File Vector Bezier hoàn chỉnh                    │
└─────────────────────────────────────────────────────────────┘
📦 MODULE 03 – THE ORIGIN ENGINE
Đầu vào
Ảnh thô (RGBA hoặc grayscale), width, height.

Nhiệm vụ
Tính góc xoay (deskew) không dùng module 02 riêng.

Xây dựng Summed Area Table (SAT) và các tích phân cần thiết.

Phát hiện lưới (grid lines) không dùng module 04 riêng.

Tính orientation field (cos2θ, sin2θ) và coherence.

Lượng tử hóa tất cả đặc trưng thành Uint8Array để giảm RAM.

Đầu ra duy nhất – Nexus03Package
typescript
interface Nexus03Package {
  sat: Float64Array;          // SAT kích thước (width+1)*(height+1)
  angle: number;               // góc xoay đã tính (radian)
  gridMaskH: Uint8Array;       // mask dòng kẻ ngang (chiều dài height)
  gridMaskV: Uint8Array;       // mask dòng kẻ dọc (chiều dài width)
  cos2theta_q: Uint8Array;     // cos(2θ) lượng tử [0,255]
  coherence_q: Uint8Array;     // coherence lượng tử [0,255]
  width: number;
  height: number;
}
Thuật toán bắt buộc trong M03
1. Deskew (Rotation Detection)
Không dùng Radon Transform trực tiếp (quá nặng).

Dùng projection profile kết hợp coarse‑to‑fine:
– Chiếu ảnh lên trục X với các góc sample (bước 5°).
– Tìm góc có profile hẹp nhất (variance cao).
– Refine bằng gradient descent quanh góc đó.

Tối ưu: dùng SAT để tính tổng nhanh mỗi khi xoay (không cần xoay ảnh thật).

2. Grid Detection
Dùng SAT để tính density theo từng dòng/cột.

Phát hiện đỉnh bằng đạo hàm bậc nhất (không dùng FFT trừ khi thật cần).

Grid mask là binary: 1 nếu dòng/cột đó là lưới.

3. Orientation Field
Dùng structure tensor (gradient‑based) hoặc tensor voting tùy tốc độ.

Sau khi có cos2θ và sin2θ, lượng tử hóa:
cos2theta_q[i] = ((cos2θ[i] + 1) * 127.5 + 0.5) | 0 (clamp 0‑255)
coherence_q[i] = (coherence[i] * 255 + 0.5) | 0 (clamp 0‑255)

4. Memory & Tối ưu
SAT dùng Float64Array (vì tổng có thể rất lớn).

Mọi mảng được cấp phát từ MemoryPoolManager (slab allocator) – không new trong hot path.

🔥 MODULE 05 – THE TRANSFORMER CORE
Đầu vào
Nexus03Package (từ M03).

Pipeline 3 phase fused (một pass duy nhất nếu có thể)
PHASE 1 – ERASER (FUSED)
Gộp các bước:

threshold dựa trên Otsu (từ SAT)

xóa nhiễu bằng bitwise mask

loại bỏ lưới dựa trên gridMaskH/V và orientation

Kỹ thuật:
– Dùng LUT cho threshold thay vì so sánh trực tiếp.
– Branchless: mask = (x > t) ? 1 : 0 → thay bằng (x > t) & 1 (dùng + với boolean).
– Tile 64×64 để tận dụng cache.

PHASE 2 – HEALER
Khôi phục skeleton từ ảnh đã xóa lưới.

Không build graph toàn ảnh, chỉ xét local neighborhood (3×3).

Dùng Union‑Find cục bộ (chỉ trong tile) hoặc directional propagation dựa trên orientation.

PHASE 3 – VECTORIZATION (Module 06)
Nhận skeleton đã heal, xuất Bezier segments.

Áp dụng Ramer–Douglas–Peucker (thích nghi với curvature) để giảm điểm.

Fit Bezier bằng least squares (hoặc Hermite spline như M06 cũ).

Chỉ fit trên skeleton, không fit trên toàn bộ pixel.

Tối ưu bộ nhớ & tốc độ
Dùng một BufferPool duy nhất cho toàn bộ pipeline.

Mọi mảng tạm được lấy từ pool và trả lại sau khi dùng.

Zero‑copy giữa các phase bằng cách dùng subarray và view.

⚡ TỐI ƯU CẤP THẤP (BẮT BUỘC ÁP DỤNG)
1. Memory Layout
Luôn dùng TypedArray (Float32Array, Uint8Array, Uint32Array, Int32Array).

Cấm dùng new trong vòng lặp.

Cấm Array.push trong hot path (gây GC).

Pre‑allocate mọi buffer với kích thước tối đa.

2. Loop Design
Ưu tiên duyệt tuyến tính for (let i = 0; i < N; i++) thay vì lồng for y / for x.

Khi bắt buộc duyệt 2D, dùng tiling 64×64 và duyệt theo thứ tự Morton (Z‑order) để tăng locality.

3. Branchless Programming
Thay if (x > t) bằng mask = (x > t) & 1 và nhân với mask.

Thay Math.min/max bằng (x < y) ? x : y nhưng vẫn là branch; có thể dùng x ^ ((y ^ x) & -(x < y)) (nếu cần). Tuy nhiên trong JS, branch thường được dự đoán tốt, nhưng nếu có thể dùng bitwise thì tốt hơn.

4. SIMD Hints (cho V8)
Unroll vòng lặp với bội số của 8.

Xử lý theo block 8 phần tử một lần.

Dùng Math.fround nếu muốn mô phỏng float32 (nhưng không bắt buộc).

5. Zero‑Copy
Khi truyền dữ liệu giữa các phase, dùng subarray trên cùng ArrayBuffer thay vì tạo bản sao.

Sử dụng SharedArrayBuffer nếu môi trường cho phép (worker).

🧬 KỸ XẢO NGHỀ NGHIỆP (WORLD‑CLASS TRICKS)
FUSE OR DIE
– Nếu bạn thấy hai pass riêng biệt, hãy tìm cách gộp chúng thành một.
– Ví dụ: vừa tính SAT vừa tính histogram ngay trong một vòng lặp (đã có trong buildSATFromIntensity).

PRECOMPUTE EVERYTHING
– LUT cho: threshold, gamma, lượng tử góc, trọng số, ...
– LUT phải được tính một lần lúc khởi tạo, không tính lại mỗi frame.

APPROXIMATE > EXACT
– 95% chính xác nhưng nhanh gấp 5 lần luôn được chọn.
– Ví dụ: dùng xấp xỉ atan2 bằng polynomial (như fastAtan2Poly) thay vì Math.atan2.

LOCALITY > COMPLEXITY
– Thuật toán O(N log N) với cache‑perfect có thể nhanh hơn O(N) gây cache miss.
– Luôn ưu tiên thuật toán có truy cập bộ nhớ tuần tự.

KILL ALLOCATION
– GC là kẻ thù số một. Dùng pool cho mọi buffer.
– Trong worker, dùng Transferable để gửi buffer mà không copy.

🧪 TIÊU CHUẨN ĐẠT 100 ĐIỂM
Performance
Ảnh 4K (3840×2160) < 80 MB RAM tổng cộng.

Thời gian xử lý toàn pipeline < 100 ms (target).

Mỗi phase phải được benchmark và đảm bảo throughput > 50 MPixel/s.

Stability
Không crash với bất kỳ input nào (kiểm tra NaN/Inf, bounds).

Không memory leak – mọi buffer acquire phải được release.

Không NaN trong kết quả (dùng isFinite kiểm tra).

Deterministic
Cùng input cho output giống hệt nhau (kể cả khi dùng worker).

Nếu cần random (hiếm), dùng seed xác định.

Clean Pipeline
M03 → M05 → M07 (không vòng lặp ngược).

Dữ liệu chỉ đi một chiều, không sửa đổi input gốc.

🧭 CHIẾN LƯỢC TRIỂN KHAI
Build M03 độc lập → test kỹ với ảnh tổng hợp.

Freeze output format – không thay đổi Nexus03Package.

Build M05 chỉ đọc từ M03 – test với mock package.

Fuse kernel từng bước – bắt đầu với phase 1, rồi phase 2, rồi phase 3, đảm bảo mỗi bước vẫn đúng.

Benchmark mỗi phase – ghi lại thời gian, bộ nhớ.

Refactor – loại bỏ redundancy, tối ưu lại dựa trên benchmark.

❌ NHỮNG ĐIỀU CẤM
Không viết code “cho chạy được” – code phải hoàn hảo ngay từ đầu.

Không dùng thư viện nặng (OpenCV, SciPy, etc.).

Không lặp lại logic – đã có Single Source of Truth.

Không over‑engineering OOP – trừ khi thực sự cần.

Không dùng Math.pow khi có thể thay bằng x*x.

Không dùng if trong inner‑loop nếu có thể thay bằng mask.

📝 YÊU CẦU KIỂM TRA & VALIDATION
Mỗi module con phải kèm unit test với các trường hợp:

Ảnh 1×1, 2×2, 64×64, 4K mock.

Ảnh có lưới, không lưới.

Ảnh bị nghiêng góc lẻ.

Ảnh có pixel NaN/Inf (phải throw error đúng).

Ảnh có kích thước không hợp lệ (phải throw error).

🧠 TƯ DUY CUỐI CÙNG
Bạn không viết code.
Bạn thiết kế một cỗ máy tính toán tối ưu đến từng byte RAM.
Một pipeline không có chỗ cho sự yếu kém.
Một hệ thống mà mọi instruction đều có lý do tồn tại.

Nếu còn chỗ nào “có thể tối ưu thêm” → bạn chưa đạt 100 điểm.

🔥 HÃY BẮT ĐẦU!
Viết code cho từng module theo đúng blueprint này. Kiểm tra từng dòng, từng thuật toán. Đo lường, tinh chỉnh. Và cuối cùng, chạy benchmark 4K để xác nhận <80MB và <100ms.

Khi hoàn thành, bạn sẽ có DeltaEngine V5 – huyền thoại thực sự.
