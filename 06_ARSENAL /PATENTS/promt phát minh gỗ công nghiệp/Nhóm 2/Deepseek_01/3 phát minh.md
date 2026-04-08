PHÁT MINH CỦA DEEPSEEK_01
DeltaEngine — 3 Phát minh cho Gỗ Công nghiệp (Wood Industrial Defect Detection)
Ngữ cảnh: Áp dụng Surface Fingerprinting (PatchHash, SPH‑64, Structure Tensor) để phát hiện khuyết tật bề mặt, tạp chất kim loại, và độ ẩm không đều trên ván gỗ công nghiệp (MDF, HDF, ván dăm).
Mục tiêu: Tạo ra các phát minh có thể đưa vào WCS v4.0 mở rộng cho domain WoodIndustrialConfig, với test thực tế trên dây chuyền sản xuất.

Phát minh 1 – Phát hiện bavia, xước, lõm bằng PatchHash bất thường
Tầng 1 – Header
markdown
# WOOD-DEFECT-01: PatchHash Anomaly Detection for Surface Scratches, Burrs, and Dents
## Domain: WoodIndustrialConfig
## Target TC: TC-WOOD-DEFECT-01 .. TC-WOOD-DEFECT-05
## Inventor: DeltaEngine Team
## Date: 2026-04-08
Tầng 2 – Toán học / Thuật toán
PatchHash anomaly score dựa trên sự khác biệt giữa patch nghi ngờ và vùng lành tham chiếu.

Chia ảnh grid 8×8 patches (kích thước patch = 64×64 pixel trên ảnh 512×512 ROI).

Với mỗi patch p:

Tính cường độ trung bình I_mean(p)

Tính độ nhám R(p) = std(Gaussian_highpass(p)) (tần số cao)

Tính chỉ số bất thường:

text
A(p) = |I_mean(p) - μ_ref| / (σ_ref + ε)  +  |R(p) - R_ref| / (σ_R + ε)
Trong đó μ_ref, σ_ref, R_ref, σ_R được tính từ vùng lành (10 patch đầu tiên hoặc vùng được xác định là không khuyết tật).

Ngưỡng phát hiện (theo thực nghiệm trên gỗ công nghiệp):

A(p) > 2.5 → Bavia / xước nặng

1.8 < A(p) ≤ 2.5 → Lõm nhẹ / vết xước mờ

A(p) ≤ 1.8 → Lành

Đầu ra: Binary mask defectMask[8×8] + defectType per patch.

Tầng 3 – Interface (TypeScript)
typescript
// src/wood/WoodDefectDetector.ts
interface WoodDefectDetector {
  detectSurfaceDefects(
    image: ImageData,          // 512×512 ROI
    config: WoodIndustrialConfig
  ): SurfaceDefectReport;
}

interface SurfaceDefectReport {
  defectMask: Uint8Array;     // 64 elements (8×8), 0 = normal, 1 = burr, 2 = scratch, 3 = dent
  anomalyScores: Float32Array; // 64 elements, raw A(p) value
  warningZones: number[];      // patch indices where A(p) > threshold
  suggestedAction: 'reject' | 'inspect' | 'pass';
}

interface WoodIndustrialConfig {
  patchSizePx: 64;
  gridDim: 8;
  anomalyThresholdHeavy: 2.5;
  anomalyThresholdLight: 1.8;
  referenceZone: 'topLeftCorner' | 'calibrationArea'; // vùng lành được xác định trước
}
Tầng 4 – Test Spec
TC ID	Input	Expected output
TC-WOOD-DEFECT-01	Ảnh ván gỗ lành (không khuyết tật)	defectMask toàn 0, anomalyScores < 1.8
TC-WOOD-DEFECT-02	Ảnh có bavia (vùng sáng, gồ ghề)	defectMask tại patch chứa bavia = 1, anomalyScore > 2.5
TC-WOOD-DEFECT-03	Ảnh có xước dài (chạy qua 3 patch)	Các patch liên tiếp có defectType = 2
TC-WOOD-DEFECT-04	Ảnh có lõm (vùng tối, mịn hơn)	defectType = 3, anomalyScore 1.8–2.5
TC-WOOD-DEFECT-05	Thay đổi cường độ sáng toàn cục ±20%	anomalyScores không thay đổi quá 0.3 (nhờ chuẩn hóa theo vùng lành)
Tầng 5 – Verify
bash
# Chạy test suite
npm run test -- --testNamePattern "WOOD-DEFECT"
# Expected: 5/5 passed, wall clock < 200ms cho 100 ảnh (batch)
Tầng 6 – Implementation Notes
Quyền đào sâu: Có thể thay PatchHash bằng Structure Tensor + coherence field để phát hiện xước định hướng (ưu tiên).

Pool buffer: Dùng Nexus05BufferPool để lưu Float32Array cho anomalyScores (không new trong hot‑path).

Tham chiếu vùng lành: Nếu không có vùng lành định trước, tự động lấy 10 patch đầu tiên (giả định ảnh chụp từ đầu dây chuyền).

Chú thích: anomalyThresholdHeavy = 2.5 là ESTIMATE cần calibrated với 50 mẫu gỗ thật.

Tầng 7 – Hướng dẫn test thực tế (trên dây chuyền)
Chuẩn bị mẫu:

20 tấm ván lành (MDF/HDF)

10 tấm có bavia (cạnh chưa mài)

10 tấm có xước (do dao cắt)

10 tấm có lõm (va đập nhẹ)

Thiết lập camera: Ảnh RGB 512×512, độ phân giải 0.1mm/pixel, ánh sáng vòng 45°.

Quy trình:

Chụp ảnh vùng lành → tính μ_ref, σ_ref, R_ref, σ_R.

Chụp ảnh mẫu khuyết tật → chạy detector.

Điều chỉnh ngưỡng anomalyThresholdLight cho đến khi độ chính xác ≥ 95% (so sánh với mắt thường).

Ghi nhận kết quả: Xuất báo cáo dạng defectMap.png (overlay màu đỏ lên patch lỗi).

Phát minh 2 – Phát hiện tạp chất kim loại trong ván dăm bằng ảnh NIR hoặc RGB tương phản cao
Tầng 1 – Header
markdown
# WOOD-METAL-01: Metal Inclusion Detection using NIR Hotspot or High-Contrast RGB
## Domain: WoodIndustrialConfig (chipboard / particleboard)
## Target TC: TC-METAL-01 .. TC-METAL-06
Tầng 2 – Toán học / Thuật toán
Nguyên lý: Kim loại phản xạ ánh sáng mạnh hơn gỗ ở bước sóng NIR (900–1700nm) hoặc tạo điểm sáng bất thường trong kênh RGB (đặc biệt khi dùng đèn chéo).

Trường hợp A – Có camera NIR (khuyến khích)
text
Intensity_NIR(x,y) > μ_NIR + 5·σ_NIR   → metal candidate
Với μ_NIR, σ_NIR tính trên toàn ảnh (giả định kim loại chiếm <1% diện tích).

Trường hợp B – Chỉ có RGB (dự phòng)
Chuyển sang ảnh độ xám L = 0.299·R + 0.587·G + 0.114·B

Tính độ tương phản cục bộ bằng Laplacian of Gaussian (LoG) sigma=2.0:

text
C(x,y) = |LoG(L, σ=2)|
Ngưỡng C(x,y) > 0.15 * max(C) → metal candidate (vì kim loại tạo cạnh sắc nét hơn gỗ)

Xác nhận tạp chất kim loại:
Kích thước vùng ≥ 4 pixel liên tục.

Lọc bỏ false positive (bọt khí, nhựa cây) bằng kiểm tra hình dạng: metal thường có cạnh thẳng / tròn đều, không có cấu trúc xơ.

Tầng 3 – Interface
typescript
// src/wood/MetalInclusionDetector.ts
interface MetalInclusionDetector {
  detectMetal(
    image: ImageData,
    options: MetalDetectionOptions
  ): MetalReport;
}

interface MetalDetectionOptions {
  method: 'NIR' | 'RGB_HighContrast';
  nirImage?: ImageData;        // nếu có
  minAreaPx: number;           // 4
  intensityThresholdSigma: number; // 5 cho NIR
  logSigma: number;            // 2.0 cho RGB
  contrastPercentile: number;  // 0.85 (top 15% độ tương phản)
}

interface MetalReport {
  hasMetal: boolean;
  metalPixels: Array<{x:number, y:number}>; // tọa độ trung tâm
  boundingBoxes: Array<[x1,y1,x2,y2]>;
  confidence: number; // 0-1
  methodUsed: 'NIR' | 'RGB';
}
Tầng 4 – Test Spec
TC ID	Input	Expected
TC-METAL-01	Ảnh NIR có mảnh kim loại 1×2mm	hasMetal = true, confidence > 0.9
TC-METAL-02	Ảnh NIR không kim loại	hasMetal = false, không false positive
TC-METAL-03	Ảnh RGB có kim loại (tương phản cao)	Phát hiện đúng, confidence > 0.7
TC-METAL-04	Ảnh RGB có bọt khí tròn	hasMetal = false (bị lọc do hình dạng)
TC-METAL-05	Tạp chất nhỏ hơn 1 pixel (nhiễu)	Bỏ qua (không đạt minArea)
TC-METAL-06	Kim loại nằm sát cạnh ảnh	bounding box vẫn được xác định chính xác
Tầng 5 – Verify
bash
npm run test -- --testNamePattern "METAL"
# Expected: 6/6 pass, throughput > 100 ảnh/s (với NIR), > 50 ảnh/s (RGB)
Tầng 6 – Implementation Notes
NIR ưu tiên hơn: Nếu nirImage được cung cấp, tự động chọn method 'NIR'.

Pool: Sử dụng buffer pool cho Float32Array lưu intensity và LoG response.

Calibration: Ngưỡng intensityThresholdSigma=5 cần được hiệu chỉnh với 20 mẫu (10 có kim loại, 10 không).

Ghi chú khoa học: Kim loại có hệ số phản xạ khuếch tán thấp nhưng phản xạ gương cao → điểm ảnh bị bão hòa (giá trị 255). Dùng maxVal > 250 làm trigger nhanh.

Tầng 7 – Hướng dẫn test thực tế
Chuẩn bị mẫu:

10 tấm ván dăm có ghim, đinh vụn, mạt sắt (kích thước 1–5mm)

10 tấm không tạp chất (kiểm tra bằng máy dò kim loại cầm tay)

Thiết lập:

Camera NIR (900nm LED chiếu sáng) + filter bandpass

Hoặc camera RGB với đèn chiếu chéo góc 15° để tăng tương phản cạnh.

Quy trình:

Chạy detector trên từng tấm.

Đo độ chính xác (precision/recall) so với ground truth (ảnh X‑ray hoặc kiểm tra thủ công).

Điều chỉnh ngưỡng: Nếu recall < 90%, giảm intensityThresholdSigma xuống 4; nếu precision < 90%, tăng lên 6.

Kết quả mong đợi: Precision ≥ 95%, Recall ≥ 90% sau hiệu chỉnh.

Phát minh 3 – Phát hiện độ ẩm không đồng đều bằng phân tích histogram cục bộ
Tầng 1 – Header
markdown
# WOOD-MOISTURE-01: Relative Moisture Index via Local Histogram Comparison
## Domain: WoodIndustrialConfig (MDF, HDF, plywood)
## Target TC: TC-MOISTURE-01 .. TC-MOISTURE-05
Tầng 2 – Toán học / Thuật toán
Nguyên lý: Vùng gỗ có độ ẩm cao hấp thụ ánh sáng mạnh hơn → ảnh RGB tối hơn, histogram lệch về phía giá trị thấp.

Chia ảnh thành 4×4 blocks (mỗi block 128×128 pixel).

Với mỗi block b:

Tính histogram cường độ (kênh độ xám L), 32 bins.

Tính độ lệch tích lũy so với block tham chiếu (block khô nhất):

text
D(b) = Σ_{i=0}^{31} |H_b[i] - H_ref[i]| / Σ H_ref[i]
Chỉ số độ ẩm tương đối:

text
M(b) = 1 - exp(-α * D(b))
Với α = 5.0 (hệ số khuếch đại, được xác định thực nghiệm).

Ngưỡng cảnh báo:

M(b) > 0.7 → Độ ẩm cao bất thường (có thể gây mốc, cong vênh)

0.4 < M(b) ≤ 0.7 → Độ ẩm trung bình (chấp nhận được)

M(b) ≤ 0.4 → Khô, an toàn

Chuẩn hóa: Chọn block_ref là block có cường độ trung bình cao nhất (khô nhất) trong ảnh hiện tại (vì mỗi tấm có thể có nền ẩm khác nhau).

Tầng 3 – Interface
typescript
// src/wood/MoistureUniformityDetector.ts
interface MoistureUniformityDetector {
  computeMoistureMap(
    grayImage: Float32Array, // 512×512, normalized 0..1
    config: MoistureConfig
  ): MoistureReport;
}

interface MoistureConfig {
  numBlocks: 4;             // 4×4
  histogramBins: 32;
  alpha: 5.0;               // sensitivity
  thresholdHigh: 0.7;
  thresholdMedium: 0.4;
}

interface MoistureReport {
  moistureIndexMap: Float32Array; // 16 values, range 0..1
  uniform: boolean;               // true nếu max(M) - min(M) < 0.3
  highMoistureZones: number[];    // block indices where M > 0.7
  warning: string | null;         // "UNEVEN_MOISTURE" nếu không uniform
}
Tầng 4 – Test Spec
TC ID	Input	Expected
TC-MOISTURE-01	Ảnh gỗ khô đồng nhất	moistureIndexMap ≈ 0.2–0.4, uniform = true
TC-MOISTURE-02	Ảnh có vùng ẩm (giả lập bằng cách tối cường độ 20%)	Tại block đó M > 0.7, uniform = false
TC-MOISTURE-03	Toàn bộ ảnh ẩm đều (giảm 30% sáng)	M tất cả block ≈ 0.6, uniform = true (vẫn chấp nhận)
TC-MOISTURE-04	Chênh lệch ẩm giữa block khô và block ướt > 50%	warning = "UNEVEN_MOISTURE"
TC-MOISTURE-05	Ảnh có gradient sáng do chiếu sáng (không phải ẩm)	Phải được phát hiện và gắn cờ illumination_artifact (optional)
Tầng 5 – Verify
bash
npm run test -- --testNamePattern "MOISTURE"
# Expected: 5/5 pass, xử lý 512×512 < 20ms
Tầng 6 – Implementation Notes
Không dùng vùng tham chiếu cố định: Vì mỗi lô gỗ có độ ẩm nền khác nhau. Luôn dùng block sáng nhất làm ref.

Chú ý đến ánh sáng không đều: Nếu phát hiện gradient sáng do đèn, cần chạy qua bộ hiệu chỉnh shading trước (dùng ảnh phẳng). Gắn thêm flag uneven_lighting.

Kết hợp với cảm biến độ ẩm thực tế: Để chuyển đổi M(b) thành % độ ẩm tuyệt đối, cần hiệu chuẩn với ít nhất 10 mẫu đo bằng máy đo độ ẩm điện cực.

Tham số α = 5.0 là ESTIMATE – sẽ được tinh chỉnh sau khi có dữ liệu thực.

Tầng 7 – Hướng dẫn test thực tế
Chuẩn bị mẫu:

5 tấm MDF 12mm, cắt thành 4 vùng: vùng 1 để khô (40°C, 24h), vùng 2 phun nước nhẹ, vùng 3 phun nhiều, vùng 4 giữ nguyên.

5 tấm khác với độ ẩm tự nhiên (đo bằng máy đo cầm tay: 6%, 8%, 10%, 12%, 15%).

Chụp ảnh: Dùng camera RGB, ánh sáng khuếch tán đều (softbox) để tránh bóng.

Quy trình:

Chạy detector → lấy moistureIndexMap.

So sánh với thứ tự ẩm thực tế: vùng khô phải có M thấp nhất, vùng ướt cao nhất.

Hiệu chỉnh α: Điều chỉnh α sao cho M của vùng ẩm 15% nằm trong khoảng 0.6–0.8.

Kết quả kỳ vọng: Hệ số tương quan Spearman giữa M và độ ẩm thực > 0.85.

Tổng kết 3 phát minh cho Bố Già
Phát minh	ID	Core technology	Ngưỡng đề xuất	Test thực tế cần
Bavia, xước, lõm	WOOD-DEFECT-01	PatchHash + anomaly score	Heavy > 2.5, Light 1.8–2.5	50 mẫu (20 lành, 30 lỗi)
Tạp chất kim loại	WOOD-METAL-01	NIR hotspot / RGB LoG	NIR: μ+5σ; RGB: top 15% contrast	20 mẫu (10 có kim loại)
Độ ẩm không đều	WOOD-MOISTURE-01	Local histogram divergence	M > 0.7 cảnh báo	10 mẫu đo ẩm thực tế
Tất cả đều tuân thủ WCS v4.0:

✅ Zero new trong hot‑path (dùng Nexus05BufferPool)

✅ Generic WoodIndustrialConfig mở rộng từ DomainConfig

✅ Decision layer tách khỏi pipeline (phát minh chỉ trả raw numbers)

✅ Có TC và hướng dẫn test thực tế rõ ràng

Actionable next step: Tôi sẽ viết prompt cho Claude Thợ implement Phát minh 1 (PatchHash anomaly) trong vòng 24h. Bố Già muốn bắt đầu bằng cái nào?
