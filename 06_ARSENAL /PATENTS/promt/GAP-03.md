═══════════════════════════════════════════════════════════
DELTAENGINE — ĐÀO PHÁT MINH: FLUX-FREE HPHT DETECTION
(GAP-03)
Tiêu chuẩn: VÀNG 10 THẬT
Prior art: đã verify bởi Perplexity + Consensus +
           Google Scholar (3 nguồn độc lập)
═══════════════════════════════════════════════════════════

PHẦN 0 — TỰ VẤN TRƯỚC KHI BẮT ĐẦU

  "Flux-free HPHT khác flux-based HPHT ở điểm nào
   trong phổ quang học?"
  "Nếu không có metal inclusions, còn dấu hiệu
   vật lý nào để phát hiện?"
  "Nitrogen aggregation có đủ là spectral fingerprint
   duy nhất không?"
  "Bài Kazuchits 2016 đã làm gì — DeltaEngine
   khác ở chỗ nào?"
  "Nếu sai, pipeline giám định sẽ cho kết quả
   false negative trên HPHT-treated stone."

  Nếu chưa trả lời được → DỪNG, báo cáo ngay.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 1 — BỐI CẢNH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DeltaEngine V15 giám định kim cương bằng AI.
Bài toán hiện tại: phát hiện kim cương tự nhiên
đã được xử lý HPHT flux-free (không dùng kim loại
xúc tác) để loại bỏ màu nâu hoặc cải thiện màu.

TẠI SAO KHÓ:
  - Flux-based HPHT: để lại metal inclusions →
    dễ phát hiện bằng kính hiển vi
  - Flux-free HPHT (>1600°C, high pressure,
    không metal): KHÔNG để lại metal inclusions
  - GIA hiện không có phương pháp quang học thuần
    để phát hiện flux-free treatment
  - Dấu hiệu còn lại chỉ ở phổ:
    nitrogen aggregation state, NV center ratio,
    strain field pattern

TẠI SAO ĐÂY LÀ CƠ HỘI:
  3 nguồn search độc lập xác nhận:
  KHÔNG có ML/AI nào published 2018-2024 phân loại
  HPHT-treated vs untreated từ phổ quang học.
  Kazuchits 2016 chỉ dùng FTIR đơn modal —
  không kết hợp multi-modal + ML.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 2 — PRIOR ART ĐÃ VERIFIED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

CLOSEST PRIOR ART:

  [PA-CLOSEST] Kazuchits et al. (2016)
    "Aggregation of nitrogen in synthetic diamonds
     annealed at high temperature without
     stabilizing pressure"
    Diamond and Related Materials
    DOI: 10.1016/j.diamond.2016.03.002
    Phương pháp: FTIR đo nitrogen aggregation
    KHÁC DeltaEngine: single-modal FTIR, không ML,
    không PL@77K, không Raman, không pipeline tự động

  [PA-1] Eaton-Magaña & Shigley (2009)
    "Observations on HPHT-treated Diamonds"
    Gems & Gemology 45(1)
    DOI: 10.5741/GEMS.45.1.28
    KHÁC: không phân biệt flux vs flux-free,
    không tự động, không ML

  [PA-2] Hainschwang et al. (2005)
    "Characterization of HPHT-treated yellow-green
     to green natural type Ia diamonds"
    Canadian Mineralogist 43(6)
    DOI: 10.2113/gscanmin.43.6.2163
    KHÁC: chỉ Type Ia, không flux-free specific

  [PA-3] Fisher & Spits (2000)
    "GE POL HPHT-treated natural type IIa"
    Gems & Gemology 36(1)
    DOI: 10.5741/GEMS.36.1.42
    KHÁC: GE POL là flux-based, metal inclusions có

REFERENCES NỀN TẢNG:

  [REF-1] Chrenko et al. (1977) Nature
    DOI: 10.1038/270141a0
    Ea = 2.6 eV nitrogen aggregation kinetics

  [REF-2] Taylor et al. (1996)
    Geochimica et Cosmochimica Acta
    DOI: 10.1016/s0016-7037(96)00302-x
    Ea sector-dependent: 6.0 eV cube / 4.4 eV oct

  [REF-3] Breeding & Shigley (2011)
    Applied Spectroscopy
    DOI: 10.1366/000370211797415462
    Type classification framework

  [REF-4] Dong et al. (2021)
    Diamond and Related Materials
    DOI: 10.1016/j.diamond.2021.108389
    Temperature effects on PL spectra

  [REF-5] Gruber et al. (1997) Science
    DOI: 10.1126/science.276.5321.2012
    NV center baseline

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 3 — VÒNG 1: PHÁT HIỆN MỎ VÀNG
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

BƯỚC 1.1 — PHÂN TÍCH TÍNH KHÔNG HIỂN NHIÊN:

  (a) Kazuchits 2016 đã dùng FTIR đo nitrogen
      aggregation sau flux-free annealing.
      DeltaEngine muốn làm gì khác?
      Tại sao kết hợp PL@77K + FTIR + Raman
      là bước nhảy non-obvious so với single-modal?

  (b) Flux-free HPHT để lại dấu hiệu vật lý gì
      trong phổ mà flux-based KHÔNG có?
      (Gợi ý: không có metal-related defects,
      nhưng có gì thay đổi trong NV center ratio,
      H3 center 503nm, nitrogen aggregation state?)

  (c) Nitrogen aggregation kinetics (REF-1, REF-2):
      Sau HPHT flux-free ở 1600-1800°C, tỷ lệ
      A-center/B-center thay đổi theo Arrhenius:
      k = k₀·exp(-Ea/kT)
      Làm thế nào để đo tỷ lệ này từ FTIR spectrum
      và dùng nó làm treatment signature?

  (d) Brown color removal mechanism:
      Vacancy clusters bị anneal → GR1@741nm giảm
      Nhưng NV center cũng thay đổi sau treatment
      CTD từ GAP-02 (S_HR × ln(NV⁻/NV⁰)) có thể
      phát hiện flux-free HPHT không?
      Tại sao CTD của viên đã treated khác untreated?

BƯỚC 1.2 — TÌM SPECTRAL FINGERPRINT ĐỘC QUYỀN:

  Bài toán: xác định TỐI THIỂU 3 spectral feature
  có thể phân biệt flux-free HPHT treated vs
  untreated natural diamond, CHỈ từ thiết bị có
  trong DeltaEngine (PL spectrometer + optical
  microscope). Không dùng FTIR chuyên dụng.

  Khảo sát 3 hướng:

  Hướng A — NV center population shift:
    Flux-free HPHT anneal tại >1600°C:
    - Vacancy migration → NV center tăng?
    - NV⁻/NV⁰ ratio thay đổi thế nào?
    - H3 center (N-V-N, 503nm) tăng hay giảm?
    Viết công thức dự đoán hướng thay đổi.

  Hướng B — Strain field relaxation:
    HPHT annealing làm relaxe strain trong tinh thể
    - Raman peak shift (1332 cm⁻¹) về phía nào?
    - FWHM của Raman peak thay đổi thế nào?
    - Liên hệ với GAP-02 coherence2D?

  Hướng C — Nitrogen aggregation ratio:
    A-center/B-center ratio từ FTIR absorption:
    - Natural untreated: A dominant (platelets)
    - After HPHT: B-center tăng (N4V complex)
    - Công thức tính ratio từ FTIR absorption
      tại 1282 cm⁻¹ (A) và 1175 cm⁻¹ (B)?

  YÊU CẦU OUTPUT:
    - Chọn hướng nào khả thi với thiết bị PL
      thông thường (không FTIR chuyên dụng)?
    - Nếu cần FTIR → đó là limitation, nêu rõ
    - Viết feature vector đề xuất:
      f = [ΔNV_ratio, ΔH3_intensity, Raman_shift,
           CTD_change, nitrogen_agg_ratio]
    - Hướng nào có thể phát hiện mà GIA chưa làm?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 4 — VÒNG 2: TÔI LUYỆN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Chỉ thực hiện nếu Phần 3 tìm được ít nhất
2 spectral features khả thi mà không cần FTIR.
Nếu kết luận cần FTIR cho tất cả features →
DỪNG, báo cáo "GAP-03 cần thiết bị bổ sung",
đề xuất hướng điều chỉnh scope.

BƯỚC 2.1 — THIẾT KẾ DETECTOR FUNCTION:

  interface HPHTDetectionResult {
    isHPHTTreated      : boolean;
    confidence         : number;        // [0,1]
    treatmentScore     : number;        // [0,1] cao=treated
    spectralFeatures   : {
      nvRatioShift     : number;        // ΔNV⁻/NV⁰
      h3Intensity      : number;        // H3@503nm
      ramanShift       : number;        // cm⁻¹ shift từ 1332
      ctdValue         : number;        // từ GAP-02
      gradeChange      : string;        // 'brown_removed' | 'unchanged'
    };
    limitationFlags    : string[];
    requiresFTIR       : boolean;       // true nếu cần xác nhận FTIR
  }

  function detectHPHTTreatment(
    plSpectrum   : Float32Array,  // PL @77K
    ramanSpectrum: Float32Array,  // Raman spectrum
    orientField  : Float32Array,  // từ V15 pipeline
    sampleTempK  : number,
  ): HPHTDetectionResult

  RÀNG BUỘC:
    - O(N), không thư viện ngoài
    - Gọi computeTensorCoherence() từ GAP-02
      để lấy ctdValue và nvChargeRatio
    - requiresFTIR = true nếu nitrogen aggregation
      ratio không tính được từ PL/Raman

BƯỚC 2.2 — INTEGRATION VỚI GAP-02:
  CTD từ GAP-02 đã tính S_HR × ln(NV⁻/NV⁰)
  Sau HPHT flux-free treatment, CTD thay đổi
  theo hướng nào? Viết công thức dự đoán.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 5 — VÒNG 3: KIỂM ĐỊNH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

BƯỚC 3.1 — 5 TÌNH HUỐNG BẺ GÃY:

  TH1: Natural D-IF untreated
    isHPHTTreated = false, confidence cao
    requiresFTIR = false

  TH2: Natural brown đã treated (color removed)
    isHPHTTreated = true
    Dấu hiệu: GR1@741nm giảm, H3@503nm tăng,
    NV ratio thay đổi
    requiresFTIR = false hoặc = true?

  TH3: Natural brown CHƯA treated
    isHPHTTreated = false
    GR1@741nm cao (brown = vacancy-related)
    Hệ thống có nhầm với TH2 không?

  TH4: CVD synthetic (không treated)
    isHPHTTreated = false (không phải treatment)
    Nhưng NV ratio của CVD cao → false positive?

  TH5: HPHT synthetic (not annealed, just grown)
    isHPHTTreated = false (HPHT grown ≠ HPHT treated)
    Làm thế nào phân biệt HPHT growth vs HPHT treatment?

BƯỚC 3.2 — CLAIMS DRAFT:

  [A] Independent Claim:
    Phương pháp phát hiện xử lý nhiệt flux-free HPHT
    trong đá quý tự nhiên bằng phân tích đa phương thức
    phổ quang học, bao gồm:
    (a) phổ PL @77K → NV center population change
    (b) phổ Raman → strain relaxation signature
    (c) Crystal Type Discriminant từ GAP-02
        kết hợp làm treatment score
    Đặc trưng: không cần FTIR chuyên dụng,
    không cần metal inclusion detection,
    phát hiện được flux-free treatment mà
    phương pháp hiện tại (GIA) không phát hiện được.

  [B] 3 Dependent Claims bao vây:
    - Claim về NV center population shift threshold
    - Claim về integration với GAP-02 CTD
    - Claim về Doctrine of Equivalents
      (bất kỳ spectral feature nào thỏa
      monotonic relationship với treatment temperature)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 6 — BÁO CÁO CUỐI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  TÊN PHÁT MINH: VI + EN

  BÀI TOÁN GỐC:
    GIA không phát hiện được flux-free HPHT treatment
    vì không có metal inclusions. Pipeline V15 hiện
    tại bỏ sót loại treatment này.

  SPECTRAL FINGERPRINT TÌM ĐƯỢC:
    - Features nào khả thi từ PL + Raman?
    - Features nào cần FTIR → limitation?

  7 TẦNG LÒ LUYỆN KIM:
    Tầng 1 (Mới)      : so với Kazuchits 2016
    Tầng 2 (Đúng)     : cơ sở vật lý nitrogen kinetics
    Tầng 3 (Khả thi)  : O(N), không FTIR nếu có thể
    Tầng 4 (Zero-cost): Float32, embedded-ready
    Tầng 5 (Bất biến) : 5 tình huống bẻ gãy
    Tầng 6 (Thực tiễn): GIA gap, thị trường bảo hiểm
    Tầng 7 (Bảo vệ)   : claims + attack map

  TYPESCRIPT IMPLEMENTATION: đầy đủ

  ĐÁNH GIÁ VÀNG:
    Nếu cần FTIR cho tất cả features:
    → Vàng 8 tối đa, nêu rõ limitation
    Nếu PL + Raman đủ cho ≥2 features:
    → Tiếp tục đào vàng 10

  DẤU HIỆU VÀNG GIẢ:
    ❌ Chỉ detect được flux-based (có metal) → Vàng 6
    ❌ Không phân biệt HPHT growth vs treatment → Vàng 7
    ❌ False positive trên CVD → Vàng 7
    ❌ Cần FTIR cho mọi thứ → Vàng 8
    ✅ Vàng 10 = Phát hiện flux-free từ PL+Raman +
       Tích hợp CTD từ GAP-02 + Phân biệt 4 loại +
       Non-obvious vs Kazuchits 2016
═══════════════════════════════════════════════════════════
