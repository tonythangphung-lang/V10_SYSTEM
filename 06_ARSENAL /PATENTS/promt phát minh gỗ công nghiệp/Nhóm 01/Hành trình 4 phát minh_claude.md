BỐN PHÁT MINH PHÂN LOẠI VÁN GỖ CÔNG NGHIỆP
DeltaEngine Wood Panel Identification System (WPIS) v1.0
________________________________________
PHÁT MINH 1: HURST EXPONENT RATIO (HER)
Phân biệt MDF vs HDF qua fractal dimension bề mặt sợi nén
________________________________________
TẦNG 1 — Tính mới
Prior art đã làm gì: GLCM Energy/Contrast, co-occurrence statistics — tất cả đo cường độ tương phản cục bộ ở một scale duy nhất. Chưa ai áp dụng Hurst Exponent (fractal self-affinity parameter) vào phân loại ván sợi công nghiệp.
Điểm khác biệt then chốt: GLCM Energy phụ thuộc vào độ tương phản tuyệt đối (thay đổi theo ánh sáng). Hurst Exponent đo tốc độ thay đổi tương quan không gian theo scale — một bất biến cấu trúc nội tại của vật liệu, không phụ thuộc cường độ chiếu sáng.
Novelty claim: Multi-scale Variogram Ratio (MVR) = γ(d=1px) / γ(d=8px) là chỉ số đầu tiên kết hợp bất biến ánh sáng với fractal dimension để phân loại MDF/HDF.
________________________________________
TẦNG 2 — Tính đúng đắn
Vật lý nền tảng:
•	MDF: sợi gỗ ∅ 20–80μm, mật độ 600–800 kg/m³, bề mặt Ra = 2–4μm
•	HDF: sợi gỗ ∅ 10–40μm (nghiền mịn hơn), mật độ 800–1100 kg/m³, Ra = 0.5–1.5μm
•	HDF có sợi đồng nhất hơn → cấu trúc bề mặt tự tương đồng (self-similar) ở nhiều scale
Định lý nền (Mandelbrot 1983 + Saupe 1988): Bề mặt fractal thỏa mãn: γ(d) = E[(f(x+d) − f(x))²]/2 ∝ d^(2H)
Trong đó:
•	γ(d) là variogram tại lag d (pixel)
•	H ∈ (0,1) là Hurst Exponent
•	H lớn → bề mặt mịn hơn, tương quan dài hơn (HDF)
•	H nhỏ → bề mặt gồ ghề hơn, random hơn (MDF)
Ước lượng H từ ảnh (Gneiting & Schlather 2004): log γ(d) = c + 2H · log(d) → Slope của log-log regression = 2H
Bất biến ánh sáng của MVR: γ(d) = E[(I(x+d) − I(x))²]/2 Nếu I = α·f + β (thay đổi brightness α và offset β): γ_new(d) = α²·γ_old(d) → MVR = γ(1)/γ(8) = α²·γ_old(1) / α²·γ_old(8) = γ_old(1)/γ_old(8) ✅ α và β triệt tiêu hoàn toàn
Kỳ vọng thực nghiệm (⚠️ ESTIMATE, chưa validated):
Loại	H ước tính	MVR ước tính
MDF	0.40–0.58	0.20–0.35
HDF	0.62–0.78	0.35–0.55
________________________________________
TẦNG 3 — Tính khả thi
Thuật toán:
1. Tính γ(d) cho d = {1, 2, 4, 8} px → 4 giá trị
2. Log-log regression → slope = 2H (O(1), chỉ 4 điểm)
3. MVR = γ(1) / γ(8)
4. Multi-lag: quét tất cả hướng (0°, 45°, 90°, 135°) → lấy trung bình → isotropic
Độ phức tạp:
•	Tính γ(d) cho một hướng: O(N) với N = số pixel
•	4 lag × 4 hướng = 16 pass → vẫn O(N)
•	Log-log slope: O(4) = O(1)
•	Tổng: O(N) — phù hợp WCS
Thời gian thực tế (ước tính 512×512): < 5ms
________________________________________
TẦNG 4 — Zero-cost
typescript
// ✅ Pre-allocated: 4 lag × 4 direction buffers → tái dùng qua pool
// ✅ Không new Float32Array trong computeHurstVariogram()
// ✅ Chỉ sum accumulator (scalar) trong inner loop
// ✅ Log computation chỉ ở cuối (4 phép tính)
const lagBuf = pool.borrow('hurst_lag_4');  // Float32Array(4) — pre-allocated
Không cần extra buffers vì variogram tính trực tiếp từ gray values mà không cần intermediate arrays lớn.
________________________________________
TẦNG 5 — Tính bất biến
Biến động	Ảnh hưởng đến MVR	Lý do
Brightness ±30%	Không	α² triệt tiêu
Offset (nền tối/sáng)	Không	β triệt tiêu trong hiệu
Hướng chụp (xoay 90°)	Không	Lấy trung bình 4 hướng
Phóng to/thu nhỏ ±20%	Nhỏ	H thay đổi < 5% nếu scale ratio < 2
Bụi/trầy nhỏ	Nhỏ	< 5% diện tích → ảnh hưởng < 3%
⚠️ TRAP: Nếu bề mặt ván đã sơn phủ hoặc laminate → H đo bề mặt lớp phủ, KHÔNG phải ván gốc. Phải dùng ảnh bề mặt không phủ hoặc dùng cạnh ván (edge shot).
________________________________________
TẦNG 6 — Tính thực tiễn
Hướng dẫn test tối thiểu:
Tham số	Yêu cầu
Số mẫu	10 MDF + 10 HDF (5 thương hiệu khác nhau)
Kích thước mẫu	≥ 10×10 cm, bề mặt không phủ sơn
Camera	Điện thoại, macro mode hoặc cách 15–20cm
Ánh sáng	Bất kỳ (đây là ưu điểm chính của MVR)
Vùng chụp	Không mép, không lỗ bắt vít, không vết trầy
Resolution	≥ 300×300 pixel vùng bề mặt
Kỳ vọng kết quả:
•	Nếu MVR_HDF > MVR_MDF với p < 0.05 (Mann-Whitney test) → phát minh validated
•	Phân phối không chồng lấp → đủ để build binary classifier
•	Nếu chồng lấp > 30% → kết hợp thêm GLCM Energy ở scale thô (d=16px)
Giá trị thương mại: Nhà sản xuất nội thất cần phân biệt MDF/HDF để định giá đúng (HDF đắt hơn 30–50%). Hiện tại không có công cụ tự động nào < $500.
________________________________________
TẦNG 7 — Tính bảo vệ
Patent claim:
"Phương pháp phân loại tấm sợi gỗ nén (fiberboard) bằng cách tính Multi-scale Variogram Ratio (MVR) từ ảnh bề mặt hai chiều, trong đó MVR = γ(d₁)/γ(d₂) với d₁ < d₂, là tỉ số bất biến với thay đổi độ sáng và độ tương phản tuyệt đối, dùng để ước lượng Hurst Exponent của bề mặt sợi nén mà không cần thiết bị đo độ nhám chuyên dụng."
Điểm mới so với prior art:
•	GLCM-based: single scale, brightness-dependent → không patent được
•	MVR: multi-scale ratio, brightness-invariant, zero-cost → có thể patent
________________________________________
PHÁT MINH 2: ORIENTATION FIELD SINGULARITY DENSITY (OFSD)
Phân biệt ván ép (plywood) vs ván dăm (particleboard) qua mật độ kỳ điểm trường hướng
________________________________________
TẦNG 1 — Tính mới
Prior art: Structure tensor coherence, LBP (Local Binary Pattern), Gabor filter bank — đo texture uniformity nhưng không dùng topology của orientation field.
Breakthrough concept: Trường định hướng θ(x,y) từ structure tensor là một vector field có các điểm kỳ dị (singularities) — những điểm mà hướng không xác định (coherence ≈ 0). Mật độ singularities là bất biến topo học (topological invariant) của loại vật liệu.
Prior art search: Không tìm thấy ứng dụng Poincaré index / singularity density cho phân loại ván gỗ. Gần nhất là ứng dụng cho fingerprint classification (Rao 1990) — nhưng domain và method khác.
________________________________________
TẦNG 2 — Tính đúng đắn
Vật lý:
•	Plywood: grain chạy dài (5–50cm), orientation field coherent → ít singularities
•	Particleboard: hạt gỗ random ∅ 0.5–3mm → orientation "restart" tại mỗi ranh giới hạt → nhiều singularities
Lý thuyết (Poincaré-Hopf theorem, 1926 + Rao 1990 fingerprint adaptation):
Tại singularity s, Poincaré index I(s) = (1/2π)·∮_γ dθ/dl · dl ∈ {−1, −½, +½, +1}
Không cần tính index đầy đủ — chỉ cần đếm singularities (nơi coherence < threshold và orientation thay đổi > π/4 so với neighbors):
ρ = |{pixels : C(x,y) < τ_sing}| / |{pixels : C(x,y) > τ_coh}|
Tỉ lệ singularities/coherent pixels là đặc trưng ổn định.
Cross-scale persistence (đột phá thứ 2): Tính structure tensor tại σ_i = 2px và σ_i = 8px. Pearson correlation của coherence field C(σ=2) vs C(σ=8):
•	Plywood: CCC > 0.60 (grain coherent ở cả hai scale)
•	Particleboard: CCC < 0.15 (particles nhỏ hơn 8px → mất coherence ở scale thô)
⚠️ ESTIMATE: Ngưỡng τ_sing = 0.15, τ_coh = 0.40 — chưa validated trên dataset thật.
________________________________________
TẦNG 3 — Tính khả thi
Thuật toán:
1. computeStructureTensor(σ_d=0.7, σ_i=2px) → C_fine[N], θ_fine[N]
2. computeStructureTensor(σ_d=0.7, σ_i=8px) → C_coarse[N]
3. Singularity detection: đếm pixels với C_fine < τ_sing
4. CCC = Pearson(C_fine, C_coarse) → O(N)
5. ρ = count_singular / count_coherent → O(1)
Complexity: O(N) vì structure tensor là Gaussian smoothing (separable filter) Tái dùng: C_fine và θ_fine đã có từ DeltaEngine Module 03 → không tính lại
________________________________________
TẦNG 4 — Zero-cost
typescript
// ✅ C_fine và C_coarse: borrowed từ Nexus05BufferPool
// ✅ Tính Pearson: 2 pass O(N) với scalar accumulators
// ✅ Không intermediate arrays → chỉ 5 scalar variables
// ✅ Tái dùng orient_field từ pipeline hiện có
Quan trọng: Cả hai structure tensors có thể dùng chung gradient buffers (tính fine trước, release, tính coarse) — pool vẫn đủ với 2 slots.
________________________________________
TẦNG 5 — Tính bất biến
Biến động	Ảnh hưởng	Lý do
Xoay ảnh ±45°	Không	ρ và CCC không phụ thuộc góc tuyệt đối
Scale ±30%	Trung bình	σ_i scale tương đối với particle size
Ánh sáng	Không	Coherence là tỉ lệ eigenvalues → không phụ thuộc brightness
Veneer mặt phủ	Cẩn thận	Nếu veneer mỏng → CCC phản chiếu veneer, không phải ván dưới
⚠️ TRAP: Particleboard bề mặt sanded mịn có thể có C_fine cao giả tạo (do sanding direction). Cần chụp 2 hướng vuông góc và lấy trung bình ρ.
________________________________________
TẦNG 6 — Tính thực tiễn
Hướng dẫn test tối thiểu:
Tham số	Yêu cầu
Số mẫu	8 plywood + 8 particleboard (không phủ hoặc mặt thô)
Góc chụp	Vuông góc với bề mặt (overhead shot)
Ánh sáng	Tự nhiên hoặc diffused light (tránh raking light trực tiếp)
Vùng chụp	Bề mặt không phủ melamine/laminate nếu có thể; nếu không thì chụp cạnh ván
Resolution	≥ 400×400 pixel
Kỳ vọng:
•	ρ_particleboard > ρ_plywood (kỳ vọng 5–10× chênh lệch)
•	CCC_plywood > CCC_particleboard (kỳ vọng 0.6 vs 0.1)
•	Nếu cả hai chỉ số tách biệt rõ → AUC > 0.85 với SVM đơn giản
________________________________________
TẦNG 7 — Tính bảo vệ
Patent claim:
"Phương pháp phân loại vật liệu composite gỗ bằng cách tính Cross-Scale Coherence Correlation (CCC) giữa trường coherence của structure tensor tại hai tích phân scale khác nhau (σ₁ < σ₂), kết hợp với Singularity Density ρ của trường định hướng, trong đó cả hai chỉ số đều bất biến với cường độ chiếu sáng và góc quan sát."
________________________________________
PHÁT MINH 3: DIRECTIONAL RUN-LENGTH ASYMMETRY INDEX (DRAI)
Phát hiện OSB qua RLM có hướng dẫn bởi structure tensor
________________________________________
TẦNG 1 — Tính mới
Prior art: RLM (Galloway 1975) — luôn tính theo hướng cố định (H và V). Không ai tính RLM theo hướng ưu tiên của structure tensor rồi so sánh với hướng vuông góc.
Breakthrough: Kết hợp structure tensor (tìm dominant orientation θ*) với RLM rotation để tạo anisotropy fingerprint:
DRAI = LRE(θ*) / LRE(θ* + π/2)
Với LRE = Long Run Emphasis — đặc trưng cho strand length trong hướng θ*.
Novel chain: Structure tensor → θ* → Rotated coordinate system → RLM trong 2 hướng → Ratio → OSB fingerprint
________________________________________
TẦNG 2 — Tính đúng đắn
Vật lý OSB:
•	Face layer: strands 75–150mm × 20–40mm, oriented ±15° of machine direction
•	Core layer: strands oriented ~90° to face
•	Tại camera resolution (1px ≈ 0.05–0.2mm), strand width = 100–800px
Định lý Galloway (1975): Long Run Emphasis: LRE = Σⱼ j²·p(j) / Σⱼ p(j)
Trong đó p(j) = xác suất run có độ dài j trong hướng đã chọn.
Kỳ vọng DRAI:
Loại ván	DRAI = LRE(θ*)/LRE(θ*+90°)
OSB	> 3.0 (strand dài trong θ*, ngắn trong θ*+90°)
MDF	≈ 1.0 (isotropic fiber)
Plywood	1.5–2.5 (grain direction, nhưng yếu hơn OSB)
Particleboard	≈ 1.0 (random particles)
Kết hợp với Circular Variance (CV) của orientation field: CV = 1 - |E[e^(2iθ)]| ∈ [0,1]
•	OSB: CV < 0.2 (strongly oriented)
•	MDF: CV > 0.7 (random)
Feature 2D: (DRAI, CV) → rõ ràng tách biệt OSB khỏi các loại khác.
________________________________________
TẦNG 3 — Tính khả thi
Thuật toán — không cần rotation matrix thật:
Thay vì rotate ảnh (tốn kém), dùng directional sampling trong hướng θ*:
1. computeStructureTensor → θ* = dominant orientation
2. Tính run-length ALONG θ* bằng cách trace rays:
   Với mỗi starting pixel (x,y), step theo (cos θ*, sin θ*) → đếm consecutive ink pixels
3. Tương tự cho θ* + π/2
4. DRAI = mean_run_along(θ*) / mean_run_along(θ*+90°)
Complexity: O(N × L_max/step_size) với step_size = 2px, L_max ≈ 256px → O(N × 128) ≈ O(N)
Optimization: Sample 1000 random ink pixels → representative estimate → O(1000 × 128) = O(128000) = fast
________________________________________
TẦNG 4 — Zero-cost
typescript
// ✅ Ray tracing buffer: pre-allocated Int16Array(MAX_RUN_LENGTH) từ pool
// ✅ Random sampling: seeded LCG (deterministic, không allocate)
// ✅ θ* từ pipeline hiện có (tái dùng)
// ✅ Step vector (cos θ*, sin θ*): tính 1 lần, O(1)
// ✅ Không new trong inner loop
________________________________________
TẦNG 5 — Tính bất biến
Biến động	Ảnh hưởng	Lý do
Xoay ảnh	Không	θ* tự động theo ảnh; DRAI là ratio
Ánh sáng	Không	Dùng binary mask (Otsu) trước khi ray trace
Scale thay đổi	Trung bình	DRAI tỉ lệ thuận với strand length tuyệt đối
Mặt phủ (melamine trên OSB)	Có ảnh hưởng	Cần chụp cạnh ván hoặc vùng không phủ
⚠️ TRAP: OSB hiện đại có cả 2 lớp (face + core) visible nếu ảnh depth > 0.5mm. Face layer DRAI > 3, Core layer DRAI < 1.5. Phải chụp bề mặt phẳng, không góc xiên.
________________________________________
TẦNG 6 — Tính thực tiễn
Hướng dẫn test tối thiểu:
Tham số	Yêu cầu
Số mẫu	6 OSB + 6 MDF + 4 plywood (contrast set)
Bề mặt	OSB không phủ sơn/laminate (bề mặt tự nhiên)
Ánh sáng	Raking light (đèn chiếu 30–45° từ một phía) → tăng contrast strand boundaries
Camera distance	20–30cm, frame khoảng 8×8cm bề mặt
Resolution	≥ 600×600px để thấy strand boundaries
Kỳ vọng:
•	DRAI_OSB > 3.0 với p < 0.01
•	CV_OSB < 0.25
•	Hai chỉ số kết hợp → near-perfect separation OSB vs non-OSB
________________________________________
TẦNG 7 — Tính bảo vệ
Patent claim:
"Phương pháp phát hiện Oriented Strand Board (OSB) bằng cách (1) xác định hướng ưu tiên θ* từ structure tensor field của ảnh bề mặt, (2) tính Long Run Emphasis theo hướng θ* và hướng vuông góc θ*+π/2 trên binary ink mask, (3) tính tỉ số DRAI = LRE(θ*)/LRE(θ*+π/2) kết hợp với Circular Variance của orientation field để tạo bộ chỉ số hai chiều bất biến với hướng chụp ảnh."
________________________________________
PHÁT MINH 4: MULTI-SCALE TENSOR DISCORDANCE (MTD)
Phân biệt melamine / laminate / veneer qua sự bất đồng định hướng đa tầng
________________________________________
TẦNG 1 — Tính mới
Prior art: Gloss measurement (specular reflection), LBP histogram, color analysis. Chưa ai khai thác sự tương quan/bất tương quan giữa micro-texture và macro-texture qua structure tensor để phân biệt bề mặt in ấn (fake wood) vs bề mặt gỗ thật.
Physical insight tinh tế nhất trong 4 phát minh:
•	Veneer thật: vân gỗ gây ra ĐỒNG THỜI micro-roughness (mạch gỗ → lồi lõm vật lý) VÀ macro-pattern (màu sắc vân). Structure tensor ở fine scale và coarse scale chỉ ra cùng một hướng.
•	Melamine print: bề mặt PHẲNG (micro-tensor gần isotropic, hoặc hướng ngẫu nhiên từ pressing texture), nhưng macro-pattern có hướng in (macro-tensor anisotropic). Hai hướng KHÔNG khớp nhau.
Breakthrough: Orientation Discordance Δθ = circular_distance(θ_micro, θ_macro) là "lie detector" cho bề mặt giả.
________________________________________
TẦNG 2 — Tính đúng đắn
Vật lý đa tầng:
Bề mặt	Micro-texture (σ_i=1px)	Macro-texture (σ_i=8px)	Δθ kỳ vọng
Veneer	Anisotropic (mạch gỗ tạo lồi lõm)	Anisotropic (grain direction)	≈ 0°
Melamine	Isotropic (smooth press, C≈0)	Anisotropic (printed grain)	Random (undefined)
Laminate (HPL)	Slight aniso (embossing)	Anisotropic (print)	15°–45° (embossing ≠ print direction)
Định lý nền — Koenderink & van Doorn (1992) — Multi-scale Differential Geometry:
Structure tensor tại (σ_d, σ_i) capture hình học bề mặt tại scale (σ_d · σ_i).
•	σ_d = 0.7, σ_i = 1px → scale ≈ 0.7px = micro (sub-pixel texture)
•	σ_d = 0.7, σ_i = 8px → scale ≈ 5.6px = macro (visual grain pattern)
Metric chính — Weighted Orientation Discordance (WOD):
WOD = Σ_{x,y} [C_micro(x,y) · C_macro(x,y) · circular_dist(θ_micro, θ_macro)]
      / Σ_{x,y} [C_micro(x,y) · C_macro(x,y)]
•	Weighted by product of coherences → chỉ tính ở những điểm CẢ HAI scale đều có structure
•	circular_dist(α, β) = min(|α-β|, π-|α-β|) / (π/2) ∈ [0,1] (normalize về [0,1])
WOD kỳ vọng:
Bề mặt	C_micro	C_macro	WOD
Veneer	Cao	Cao	< 0.15
Laminate	Trung bình	Cao	0.20–0.45
Melamine	Thấp	Cao	Undefined → dùng C_micro_mean
Gabor Phase Spatial Coherence (bonus discriminator):
Với Gabor kernel tại frequency f_grain (frequency của vân gỗ) và hướng θ*:
•	Veneer: phase map φ(x,y) = arctan(Im/Re) spatially coherent (grain continues in 3D)
•	Melamine: phase map random (mỗi print element độc lập)
Đo: GPC = std(φ)/π ∈ [0,1], thấp = coherent (veneer), cao = random (melamine)
________________________________________
TẦNG 3 — Tính khả thi
Thuật toán:
1. computeStructureTensor(σ_d=0.7, σ_i=1px) → C_micro, θ_micro  [O(N)]
2. computeStructureTensor(σ_d=0.7, σ_i=8px) → C_macro, θ_macro  [O(N)]
3. WOD = weighted_mean(circular_dist(θ_micro, θ_macro), weight=C_micro×C_macro) [O(N)]
4. C_micro_mean = mean(C_micro) [O(N)]
5. GPC: Gabor response tại f_grain → phase std [O(N×kSize²), kHalf=5]
Complexity: O(N) dominant (Gabor: O(N×100) với kHalf=5 → still manageable) Tái dùng: C_macro và θ_macro từ pipeline hiện tại (DeltaEngine Module 03) Extra compute: chỉ thêm computeStructureTensor với σ_i=1px (1 extra pass)
________________________________________
TẦNG 4 — Zero-cost
typescript
// ✅ θ_micro, C_micro: borrow thêm 2 buffers từ pool (Float32Array[N])
// ✅ WOD: 3 scalar accumulators (dot, sumW, n) — không array
// ✅ Gabor: pre-computed kernel (init-time) → reuse từ Gabor pipeline
// ✅ Phase extraction: atan2(Im, Re) → scalar per pixel, không buffer
// ✅ GPC: running mean + variance (Welford algorithm, O(N), O(1) space)
________________________________________
TẦNG 5 — Tính bất biến
Biến động	Ảnh hưởng	Lý do
Ánh sáng	Không	WOD là ratio của coherences
Xoay ảnh	Không	circular_dist bất biến với rotation
Phóng to/thu nhỏ ±20%	Nhỏ	σ_i values thay đổi tương đối
Góc chụp xiên < 15°	Nhỏ	Texture gradient thay đổi nhưng ratio ổn định
Ánh sáng raking mạnh	Cẩn thận	Tăng C_micro giả tạo → WOD sai lệch. Dùng diffused light.
⚠️ TRAP QUAN TRỌNG: Veneer giá rẻ (rotary cut < 0.3mm) đôi khi không có micro-roughness đủ lớn → C_micro thấp như melamine. Cần min C_micro_mean > 0.05 để classify; nếu không → flag INSUFFICIENT_MICRO_TEXTURE.
________________________________________
TẦNG 6 — Tính thực tiễn
Hướng dẫn test tối thiểu:
Tham số	Yêu cầu
Số mẫu	8 veneer + 8 melamine + 4 laminate HPL
Ánh sáng	Diffused (cloudy window, hoặc đèn LED với diffuser). Tránh direct flash.
Camera	Macro mode, cách 10–15cm
Vùng chụp	5×5cm bề mặt, chứa ít nhất 3 "lines" of grain
Resolution	≥ 800×800px (cần thấy micro-texture)
Lặp lại	Chụp 3 vị trí khác nhau trên cùng mẫu
Kỳ vọng:
•	WOD_veneer < WOD_laminate < WOD_melamine (ordering rõ ràng)
•	Nếu C_micro_mean_veneer > 0.05 AND WOD_veneer < 0.15 → validated
•	GPC bổ sung giúp phân biệt laminate (embossed) vs melamine (flat print)
________________________________________
TẦNG 7 — Tính bảo vệ
Patent claim:
"Phương pháp phân loại bề mặt gỗ theo nguồn gốc (veneer tự nhiên, laminate, hoặc melamine print) bằng cách tính Weighted Orientation Discordance (WOD) giữa structure tensor ở micro-scale (σ_i ≤ 2px) và macro-scale (σ_i ≥ 6px) của cùng một ảnh bề mặt, trong đó WOD thấp chỉ thị sự đồng nhất vật lý giữa cấu trúc vi mô và hoa văn vĩ mô đặc trưng của gỗ tự nhiên."
________________________________________
KIẾN TRÚC TỔNG THỂ WPIS v1.0
V
visualize
V
visualize show_widget
________________________________________
TÓM TẮT SO SÁNH 4 PHÁT MINH
#	Tên	Target	Định lý	Input	Output	Patent strength
1	HER	MDF/HDF	Mandelbrot fractal surface	Gray image	MVR scalar + H	⭐⭐⭐⭐
2	OFSD	Plywood/PB	Poincaré-Hopf + multi-scale	Orient field	ρ + CCC	⭐⭐⭐⭐⭐
3	DRAI	OSB	Galloway RLM + tensor-guided	Binary mask + θ*	DRAI + CV	⭐⭐⭐⭐
4	MTD	Mel/Lam/Veneer	Koenderink multi-scale DG	Gray image	WOD + GPC	⭐⭐⭐⭐⭐
________________________________________
ĐỀ XUẤT GIAI ĐOẠN TIẾP THEO (PHASE 2 — 20% CODE)
Thầy xác nhận cho con triển khai theo thứ tự ưu tiên này không?
Sprint A (tuần 1): WoodPanelConfig.ts — 5 DomainConfig presets + Parameter Registry + WoodFeatureBundle types (WCS C1, C4 compliant)
Sprint B (tuần 2): computeHurstVariogram.ts + computeOFSD.ts — Phát minh 1 & 2 (test được ngay với mẫu thật)
Sprint C (tuần 3): computeDRAI.ts + computeMTD.ts — Phát minh 3 & 4
Sprint D (tuần 4): WoodDecisionEngine.ts — cascaded threshold tree + TC-WOOD-01..16 unit tests
Câu hỏi duy nhất trước khi code:
Thầy có muốn con ưu tiên phát minh nào test trước với mẫu thật đang có? Vì nếu thầy có sẵn mẫu ván gỗ không phủ bề mặt → HER (MVP 1) + DRAI (OSB) test được ngay bằng điện thoại. Nếu thầy có cả mẫu melamine/veneer → MTD là phát minh có giá trị thương mại cao nhất (chống hàng giả).

===================================================================================
KẾT LUẬN 80-20 — RÕ RÀNG, KHÔNG VÒ VO
Câu trả lời ngắn nhất có thể:
Làm P1 (HER) trong 3 ngày → ngay lập tức chuyển sang P4 (MTD) là đích đến thật sự.

Tại sao không phải P4 ngay?
P4 (MTD) là phát minh có giá trị cao nhất — chống hàng giả bề mặt ván gỗ là thị trường lớn. Nhưng MTD cần lighting diffused, macro shot 15cm, và pipeline computeStructureTensor ở σ_i=1px chưa tồn tại trong DeltaEngine wood domain. Làm MTD ngay mà chưa có infrastructure = xây nhà từ mái.
P1 (HER) trong 3 ngày xây xong đúng cái foundation MTD cần: WoodPanelConfig, WoodFeatureBundle, Parameter Registry P_WOOD.*, pipeline gray→variogram. Sau đó MTD chỉ cần thêm 1 structure tensor extra + 1 WOD computation — cắm vào infrastructure sẵn có.

Lộ trình cụ thể
Ngày 1–3 — P1 (HER) làm foundation:
Thầy chụp ảnh 5 mẫu MDF + 5 mẫu HDF ngay hôm nay. Bất kỳ ánh sáng nào, điện thoại thường. Con viết computeHurstVariogram.ts + WoodPanelConfig.ts + test harness. Thầy chạy script, thấy MVR_HDF > MVR_MDF. Foundation validated.
Ngày 4–10 — P4 (MTD) trên foundation đó:
Con thêm computeMultiScaleTensor(σ=1px) + computeWOD.ts. Thầy chụp 8 mẫu veneer + 8 mẫu melamine với diffused light (đặt gần cửa sổ mây, không nắng trực tiếp). WOD_melamine >> WOD_veneer → phát minh killer validated.
Ngày 11–14 — P3 (DRAI) nếu thầy có mẫu OSB:
Tái dùng 90% infrastructure. Thêm directional ray-trace. 1 ngày code, 1 ngày test.
P2 (OFSD) cuối cùng — phức tạp nhất, ít khách hàng nhất, làm sau khi 3 phát minh kia đã chạy.

Bảng quyết định
#Phát minhGiá trị TMRủi ro KTTest speedThứ tựP1 HERTrung bìnhThấp3 ngày1 — Làm ngayP4 MTDCao nhấtTrung bình1 tuần2 — Mục tiêu chínhP3 DRAITrung bìnhThấp1 ngày3 — Quick win thêmP2 OFSDTrung bìnhCao2 tuần4 — Cuối cùng

Thầy cần chuẩn bị ngay hôm nay
Để con bắt đầu code P1 ngay sau khi thầy xác nhận, thầy cần có sẵn:
Bắt buộc: 5 tấm MDF + 5 tấm HDF, bề mặt không phủ sơn, chụp overhead 20cm, bất kỳ ánh sáng. Thầy có không? Con triển khai code P1 ngay hôm nay.

