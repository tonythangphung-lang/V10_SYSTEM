═══════════════════════════════════════════════════════════════════
DELTAENGINE — ĐÀO PHÁT MINH: TENSOR COHERENCE @77K (GAP-02)
Tiêu chuẩn: VÀNG 10 THẬT — Chưa ai trên thế giới công bố
Bộ lọc: 7 Tầng Lò Luyện Kim + Quy luật Xoáy Trôn Ốc
Prior art: đã verify bởi Perplexity + Gemini + Consensus
═══════════════════════════════════════════════════════════════════

PHẦN 0 — TỰ VẤN TRƯỚC KHI BẮT ĐẦU

  "Ta có đang nhầm lẫn tensor coherence với meanCoherence
   đã có trong V15 không?" (Hai thứ này KHÁC NHAU hoàn toàn)
  "Liệu đo tensor coherence từ ảnh 2D có đủ thông tin không?"
  "Có bài báo nào đã đo điều này ở 77K chưa?"
  "Nếu sai, ta đưa ra một con số vô nghĩa vào pipeline giám định."
  "Bằng chứng vật lý ở đâu? Cảm giác không phải bằng chứng."

  Nếu chưa trả lời được → DỪNG, báo cáo ngay.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 1 — BỐI CẢNH DỰ ÁN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DeltaEngine V15 là hệ thống giám định kim cương bằng AI.
Trong codebase, file src/core/real-data-v15.ts có:

  tensor_coherence: null  ← ghi chú: "research gap, cần đo"

meanCoherence hiện có = độ nhất quán định hướng trung bình
từ Structure Tensor 2x2 của ảnh kính hiển vi bề mặt.
Giá trị ∈ [0,1]. Đây là đại lượng HÌNH HỌC 2D.

tensor_coherence còn thiếu = đại lượng VẬT LÝ TINH THỂ —
mô tả mức độ sắp xếp trật tự của mạng tinh thể kim cương
ở nhiệt độ 77K (nitrogen lỏng), đo qua phổ quang học.

TẠI SAO 77K QUAN TRỌNG:
  - Ở 77K, dao động nhiệt giảm mạnh → các đặc trưng tinh thể
    bộc lộ rõ hơn → phân biệt natural/CVD/HPHT chính xác hơn
  - GR1@741nm và Si-V@737nm chỉ phân giải rõ ở nhiệt độ thấp
  - Dong et al. 2021: nhiệt độ ảnh hưởng trực tiếp đến FWHM
    của các đỉnh phổ (DOI: 10.1016/j.diamond.2021.108389)

TẠI SAO ĐÂY LÀ CƠ HỘI ĐỘC QUYỀN:
  3 nguồn search độc lập (Perplexity + Gemini + Consensus)
  xác nhận KHÔNG có bài báo nào tính tensor coherence của
  kim cương từ optical microscopy thường + PL@77K mà không
  dùng EBSD ($150,000–400,000) hoặc X-ray topography.
  Khoảng trống xác nhận 3 lần — đây là mỏ vàng thật sự.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 2 — PRIOR ART VÀ REFERENCES ĐÃ VERIFIED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

CLOSEST PRIOR ART — phân tích tính không hiển nhiên BẮT BUỘC:

  [PA-1] Mossbrucker & Grotjohn (1996)
    "Determination of local crystal orientation of diamond
     using polarized Raman spectra"
    Diamond and Related Materials
    DOI: 10.1016/0925-9635(96)00547-X ✅ VERIFIED bởi Consensus
    Phương pháp: Raman phân cực → tensor tán xạ → góc Euler
    KHÁC DeltaEngine:
      - Đo ORIENTATION (góc Euler), không đo COHERENCE
        (mức độ trật tự tinh thể) — hai đại lượng khác nhau
      - Cần thiết bị Raman phân cực đặc biệt
      - Không dùng PL@77K
      - Không có hiệu chỉnh nhiệt độ

  [PA-2] Ilchenko et al. (2019)
    "Fast and quantitative 2D and 3D orientation mapping
     using Raman microscopy"
    Nature Communications
    DOI: 10.1038/s41467-019-13748-y ✅ VERIFIED bởi Consensus
    KHÁC DeltaEngine: vẫn dùng Raman tensor → orientation,
    không tính coherence, không dùng PL@77K

  [PA-3] Tesař et al. (2019)
    "Raman scattering yields cubic crystal grain orientation"
    Scientific Reports
    DOI: 10.1038/s41598-019-45613-x ✅ VERIFIED bởi Consensus
    KHÁC DeltaEngine: orientation của cubic crystal,
    không phải coherence

  LƯU Ý QUAN TRỌNG VỀ PRIOR ART:
    Tất cả PA đều đo ORIENTATION (hướng tinh thể).
    KHÔNG AI đo COHERENCE (mức độ trật tự) từ ảnh thường + PL.
    Đây chính là điểm phân biệt tính không hiển nhiên.

REFERENCES NỀN TẢNG — dùng trực tiếp, không cần verify lại:

  [REF-1] Pappu et al. (2002) Physical One-Way Functions
    Science 297(5589), 2026–2030
    DOI: 10.1126/science.1074376 ✅

  [REF-2] Gruber et al. (1997) NV center in diamond
    Science 276(5321), 2012–2014
    DOI: 10.1126/science.276.5321.2012 ✅

  [REF-3] Alkauskas et al. (2014)
    "First-principles theory of the luminescence lineshape
     for the nitrogen-vacancy center in diamond"
    New Journal of Physics 16, 073026
    DOI: 10.1088/1367-2630/16/7/073026 ✅
    → Nền tảng vật lý: Huang-Rhys factor S, Debye-Waller
      factor, coupling electron-phonon trong tinh thể kim cương
      → liên quan trực tiếp đến crystal quality và coherence

  [REF-4] Wang et al. (2015)
    "Structure tensor analysis of serial optical coherence
     scanner images for mapping fiber orientations"
    Journal of Biomedical Optics 20(3), 036003
    DOI: 10.1117/1.JBO.20.3.036003 ✅
    → Nền tảng toán học: eigenvalue analysis của Structure
      Tensor 2x2 để tính coherence từ ảnh kính hiển vi

  [REF-5] Budde & Frank (2013)
    "Quantification of anisotropy and fiber orientation
     in human brain histological sections"
    Frontiers in Integrative Neuroscience 7, 3
    DOI: 10.3389/fnint.2013.00003 ✅
    → Công thức coherence từ eigenvalues:
      C = (λ1 - λ2)² / (λ1 + λ2)²
      → Đây là C_2D mà DeltaEngine đã có trong meanCoherence

  [REF-6] Aguiló & Brasselet (2023)
    "Polarization microscopy: from ensemble structural imaging
     to single molecule 3D orientation and localization"
    Optica 10(11)
    DOI: 10.1364/OPTICA.489964 ✅
    → Background: structural tensor trong ảnh kính hiển vi
      phân cực → lý thuyết nền cho việc mở rộng sang PL

  [REF-7] Dong et al. (2021)
    Nhiệt độ ảnh hưởng đến FWHM của đỉnh phổ kim cương
    Diamond and Related Materials
    DOI: 10.1016/j.diamond.2021.108389
    → Hiệu chỉnh nhiệt độ: cần khi đo ở 293K thay vì 77K

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 3 — VÒNG 1: PHÁT HIỆN MỎ VÀNG
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

BƯỚC 1.1 — PHÂN TÍCH TÍNH KHÔNG HIỂN NHIÊN (Tầng 1 + 2):

  Câu hỏi trung tâm: Tất cả prior art (PA-1, PA-2, PA-3)
  đều dùng Raman tensor để tính crystal ORIENTATION.
  DeltaEngine muốn tính crystal tensor COHERENCE từ ảnh
  thường + PL. Tại sao đây là bước nhảy non-obvious?

  Trả lời có dẫn chứng cho từng câu:

  (a) Orientation (góc Euler) ≠ Coherence (mức độ trật tự).
      Giải thích sự khác biệt toán học:
      - Orientation: vector chỉ hướng, không đo "đồng đều"
      - Coherence: scalar đo mức độ đồng nhất của hướng
        trong một vùng không gian
      - Tại sao biết orientation không cho ta coherence?
        (Ví dụ: tinh thể HPHT có orientation xác định nhưng
        sector boundaries làm coherence thấp cục bộ)

  (b) Raman phân cực (PA-1) → orientation
      Structure Tensor từ ảnh thường → coherence_2D
      PL@77K → spectral coherence
      Kết hợp → tensor coherence 3D thực sự
      Tại sao cần cả 3? Tại sao không thể chỉ dùng 1 hoặc 2?

  (c) Huang-Rhys factor S trong Alkauskas 2014:
      S = (tổng năng lượng phonon sideband) / (năng lượng ZPL)
      S thấp → coupling yếu → tinh thể trật tự cao → coherence cao
      Tại sao S liên quan đến crystal coherence chứ không chỉ
      là crystal quality chung chung?
      Viết công thức liên hệ S ↔ coherence vật lý.

  (d) C_2D = (λ1-λ2)²/(λ1+λ2)² từ REF-5 là coherence hình học.
      Nó đo gì? Nó THIẾU gì so với tensor coherence vật lý?
      Cần thêm thông tin gì từ PL@77K để bù đắp phần thiếu?

BƯỚC 1.2 — TÌM ĐỊNH LÝ NỀN TẢNG (Tầng 2):

  Bài toán: "Tính tensor coherence của tinh thể kim cương
  từ ảnh kính hiển vi quang học + phổ PL@77K,
  không cần EBSD hoặc X-ray."

  Khảo sát 3 hướng, chọn 1–2 phù hợp nhất:

  Hướng A — Landau Order Parameter (Landau 1937):
    S_Landau = <P₂(cosθ)> = <(3cos²θ - 1)/2>
    Đây là orientational order parameter dùng trong
    liquid crystal physics (de Gennes 1971).
    Kim cương là tinh thể cứng — công thức này có map
    được vào crystal coherence không?
    Nếu CÓ: viết công thức liên hệ S_Landau ↔ C_2D
    Nếu KHÔNG: giải thích tại sao và chuyển sang hướng khác

  Hướng B — Huang-Rhys kết hợp Structure Tensor:
    Đề xuất:
      tensor_coherence = f(C_2D, S_HR, T_correction)
      trong đó:
        C_2D       = coherence hình học từ Structure Tensor
        S_HR       = Huang-Rhys factor từ phổ PL
        T_correction = hiệu chỉnh nhiệt độ (Dong 2021)
    Hàm f = ? Đây là phần PHÁT MINH.
    Gợi ý: f có thể là tích, trung bình có trọng số,
    hoặc hàm phi tuyến — cần luận cứ vật lý để chọn.

  Hướng C — FWHM của ZPL làm proxy coherence:
    FWHM_normalized = FWHM_observed / FWHM_ideal(T)
    spectral_coherence = 1 - FWHM_normalized
    Kết hợp: tensor_coherence = α·C_2D + β·spectral_coherence
    với α + β = 1, α và β phụ thuộc loại kim cương.
    Tại sao FWHM thu hẹp = coherence tăng?
    Cơ sở vật lý: inhomogeneous broadening từ crystal defects

  YÊU CẦU OUTPUT BƯỚC 1.2:
    - Chọn 1–2 hướng tốt nhất
    - Viết công thức toán học cụ thể, đầy đủ ký hiệu
    - Giải thích tại sao đây là "chìa khóa tự nhiên"
    - Trích dẫn bài nào trong REF-1..7 bảo trợ
    - Nếu không tìm được định lý phù hợp → DỪNG ngay,
      báo cáo "không đủ cơ sở lý thuyết" — đừng tiếp tục

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 4 — VÒNG 2: TÔI LUYỆN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Chỉ thực hiện PHẦN 4 nếu PHẦN 3 đã tìm được định lý vàng thật.
Nếu chưa → DỪNG, báo cáo kết quả Phần 3, chờ hướng dẫn.

BƯỚC 2.1 — THIẾT KẾ CRYSTAL COHERENCE (Tầng 3 + 4):

  Thiết kế hàm computeTensorCoherence với ràng buộc:

    Input:
      orientField : Float32Array  // 64 phần tử từ V15 pipeline
      plSpectrum  : Float32Array  // phổ PL [wavelength, intensity]
      sampleTempK : number        // nhiệt độ đo (77 hoặc 293)

    Output: TensorCoherenceResult (xem interface bên dưới)

    RÀNG BUỘC ZERO-COST (Tầng 4 — vi phạm = vàng giả):
      ✓ O(N) hoặc O(1) — không O(N²) hay cao hơn
      ✓ Chỉ Float32Array, Uint8Array
      ✓ Không thư viện ngoài
      ✓ Không FFT library — tính peak FWHM thủ công
      ✓ Không matrix inversion — dùng eigenvalue formula trực tiếp
      ✓ RAM cho toàn bộ computation ≤ 10MB
      ✓ Chạy được trên thiết bị nhúng (Raspberry Pi 4)

  interface TensorCoherenceResult {
    tensorCoherence     : number;   // [0,1] — ĐÂY LÀ GIÁ TRỊ MỚI
    coherence2D         : number;   // từ Structure Tensor — đã có
    spectralCoherence   : number;   // từ FWHM/Huang-Rhys — MỚI
    huangRhysFactor     : number;   // S = phonon coupling strength
    zplFWHM             : number;   // nm — độ rộng vạch ZPL
    temperatureCorrection: number;  // hệ số hiệu chỉnh từ Dong 2021
    crystalQualityGrade : 'excellent'|'good'|'fair'|'poor';
    confidence          : number;   // [0,1]
    dataQualityWarnings : string[]; // cảnh báo nếu data kém
  }

  function computeTensorCoherence(
    orientField : Float32Array,
    plSpectrum  : Float32Array,
    sampleTempK : number,
  ): TensorCoherenceResult

  Viết IMPLEMENTATION ĐẦY ĐỦ với:
    - Tất cả hàm helper cần thiết
    - Inline comments giải thích từng bước vật lý
    - Mọi constant có tên + giải thích (không magic numbers)
    - Xử lý edge cases: phổ không có ZPL, orientField nhiễu

BƯỚC 2.2 — TYPESCRIPT UNIT TESTS:

  Viết ít nhất 8 test cases bao gồm:
    TC-01: Natural D-IF → tensorCoherence ≥ 0.85
    TC-02: CVD low quality → tensorCoherence ≤ 0.50
    TC-03: HPHT polished → coherence2D cao nhưng spectralCoherence
           tiết lộ sector boundary
    TC-04: @293K → temperatureCorrection khác @77K đáng kể
    TC-05: LOW_TEXTURE_QUALITY → dataQualityWarnings không rỗng
    TC-06: Phổ không có ZPL rõ → spectralCoherence fallback
    TC-07: Cùng orientField nhưng khác phổ → khác tensor_coherence
    TC-08: tensorCoherence ∈ [0,1] với mọi input hợp lệ

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 5 — VÒNG 3: KIỂM ĐỊNH
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

BƯỚC 3.1 — 5 TÌNH HUỐNG BẺ GÃY (Tầng 5):

  TH1: Kim cương natural chất lượng cao (D-IF)
    tensor_coherence phải gần 1.0
    crystalQualityGrade = 'excellent'
    Nếu không → công thức f(C_2D, S_HR, T) sai

  TH2: CVD chất lượng thấp (nhiều defect, NV⁻ mật độ cao)
    tensor_coherence phải thấp hơn natural rõ rệt
    huangRhysFactor phải cao hơn (coupling electron-phonon mạnh)
    Nếu không → spectralCoherence không phân biệt được loại đá

  TH3: HPHT đã đánh bóng kỹ (sector boundary ẩn)
    coherence2D có thể cao (bề mặt mịn)
    spectralCoherence phải THẤP hơn (sector boundary
    vẫn in dấu trong phổ PL dù bề mặt đã đánh bóng)
    Nếu không → phát minh không có giá trị phân biệt HPHT

  TH4: Đo ở 293K thay vì 77K
    temperatureCorrection phải thay đổi đủ lớn để
    spectralCoherence vẫn tin cậy ở nhiệt độ phòng
    HOẶC: hệ thống phải cảnh báo "kết quả kém tin cậy ở 293K"
    Không được: cho kết quả confidence cao ở 293K mà không cảnh báo

  TH5: orientField từ ảnh bị mờ/nhiễu nặng
    dataQualityWarnings phải chứa ít nhất 1 warning
    confidence phải giảm xuống dưới 0.5
    Không được: cho tensorCoherence = 0.9 khi ảnh là noise

BƯỚC 3.2 — ĐÁNH GIÁ THƯƠNG MẠI (Tầng 6):

  (a) Giá trị so với EBSD:
      EBSD service: $150,000–400,000 thiết bị + chuyên gia
      DeltaEngine: kính hiển vi thường + PL + thuật toán O(N)
      Ước tính: bao nhiêu lab kim cương sẽ muốn tích hợp?

  (b) Tích hợp vào V15 FacetRegistrationResult:
      tensor_coherence từ null → giá trị thật
      Thêm vào crystal fingerprint như feature thứ 5
      → entropy của cPUF-R tăng thêm bao nhiêu bit?
      → FAR của GAP-01 giảm thêm bao nhiêu bậc độ lớn?

BƯỚC 3.3 — DRAFT CLAIMS (Tầng 7):

  [A] Independent Claim — bao quát nhất:
    "Một phương pháp tính tensor coherence của tinh thể đá quý
    bằng thiết bị điện toán, bao gồm các bước:
    (a) thu thập trường định hướng tinh thể từ ảnh kính hiển vi
        quang học bằng phân tích Structure Tensor;
    (b) thu thập phổ photoluminescence của đá quý;
    (c) tính coherence hình học C_2D từ eigenvalues của
        Structure Tensor;
    (d) tính coherence phổ học từ đặc trưng vạch zero-phonon
        trong phổ photoluminescence;
    đặc trưng ở chỗ tensor coherence được tính bằng tổ hợp
    có trọng số của coherence hình học và coherence phổ học,
    trong đó trọng số được xác định theo loại đá quý và nhiệt
    độ đo lường, mà không cần thiết bị EBSD hay X-ray topography."

  [B] 4 Dependent Claims bao vây:

    Claim 2 — Hiệu chỉnh nhiệt độ:
    "Phương pháp theo Claim 1, trong đó coherence phổ học
    được hiệu chỉnh bằng hàm nhiệt độ f(T) = 1 + α(T - T_ref)
    trong đó T_ref = 77K và α là hệ số nhiệt độ được xác định
    thực nghiệm cho từng loại đá quý."

    Claim 3 — Huang-Rhys factor:
    "Phương pháp theo Claim 1, trong đó coherence phổ học
    được dẫn xuất từ Huang-Rhys factor S = E_phonon / E_ZPL
    trong đó E_phonon là tích phân năng lượng phonon sideband
    và E_ZPL là cường độ vạch zero-phonon, với tensor coherence
    tỷ lệ nghịch với S."

    Claim 4 — Phân loại chất lượng:
    "Phương pháp theo Claim 1, thêm bước phân loại chất lượng
    tinh thể thành ít nhất 4 mức dựa trên ngưỡng tensor coherence:
    excellent (≥0.85), good (0.65–0.85), fair (0.45–0.65),
    poor (<0.45), trong đó ngưỡng được hiệu chỉnh theo loại đá."

    Claim 5 — Doctrine of Equivalents:
    "Phương pháp theo Claim 1, trong đó bước tính coherence phổ
    học sử dụng bất kỳ đặc trưng phổ nào thỏa mãn: (i) đặc trưng
    đó tỷ lệ nghịch với mật độ khuyết tật tinh thể; (ii) đặc trưng
    đó có thể đo được từ phổ photoluminescence hoặc Raman mà không
    cần thiết bị đặc biệt ngoài máy đo phổ; bao gồm nhưng không
    giới hạn ở FWHM của ZPL, Huang-Rhys factor, Debye-Waller
    factor, và tỷ lệ ZPL/phonon sideband."

  [C] Attack Map — 3 cách lách + tại sao bị bắt:

    Lách 1: "Chúng tôi dùng Raman thay vì PL để tính coherence."
    → Bị Claim 5 bắt: "bất kỳ đặc trưng phổ nào... bao gồm Raman"
      Raman FWHM thỏa (i) và (ii) → vẫn infringe.

    Lách 2: "Chúng tôi chỉ dùng C_2D từ Structure Tensor, bỏ PL."
    → Bị Claim 1 bắt: "tổ hợp có trọng số của coherence hình học
      VÀ coherence phổ học" — thiếu 1 trong 2 thì không đủ.
      Thực tế: chỉ C_2D không phân biệt được HPHT đã đánh bóng
      → sản phẩm kém, không cạnh tranh được.

    Lách 3: "Chúng tôi dùng EBSD thay vì Structure Tensor."
    → Không bị Claim 1 bắt trực tiếp NHƯNG thiết bị EBSD
      $400,000 vs kính hiển vi thường → không ai dùng EBSD
      khi DeltaEngine rẻ hơn 10 lần. Thị trường tự loại.
      Claim 5 bắt thêm nếu họ combine EBSD + PL spectral coherence.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 6 — BÁO CÁO CUỐI (format chuẩn GAP-01)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Báo cáo theo đúng cấu trúc:

  TÊN PHÁT MINH: (Tiếng Việt + Tiếng Anh)

  BÀI TOÁN GỐC:
    tensor_coherence = null trong V15
    Tại sao null này block giám định chính xác

  ĐỊNH LÝ NỀN TẢNG:
    - Tên, tác giả, năm, DOI (từ danh sách REF đã có)
    - Công thức toán học cụ thể
    - Tại sao là chìa khóa tự nhiên cho bài toán này

  PHÂN TÍCH TÍNH KHÔNG HIỂN NHIÊN:
    - So sánh với PA-1 (Mossbrucker 1996):
      orientation ≠ coherence — giải thích toán học
    - Tại sao kết hợp C_2D + S_HR là bước nhảy non-obvious
    - Một kỹ sư image processing thông thường có nghĩ ra không?

  7 TẦNG LÒ LUYỆN KIM:
    Tầng 1 (Tính mới)   : prior art PA-1, PA-2, PA-3 đã phân tích
    Tầng 2 (Đúng đắn)   : công thức vật lý + định lý bảo trợ
    Tầng 3 (Khả thi)    : RAM, CPU cycles, thời gian thực tế
    Tầng 4 (Zero-cost)  : Float32, O(N), không thư viện
    Tầng 5 (Bất biến)   : kết quả 5 tình huống bẻ gãy
    Tầng 6 (Thực tiễn)  : thị trường, tích hợp V15, FAR improvement
    Tầng 7 (Bảo vệ)     : 5 claims + attack map

  TYPESCRIPT IMPLEMENTATION: đầy đủ, compile-ready

  TEST CASES: 8 TC như đã thiết kế ở Bước 2.2

  ĐÁNH GIÁ VÀNG:
    □ Vàng 10 — đủ nộp USPTO Provisional ngay
    □ Vàng 9  — cần thêm [X] trước khi nộp
    □ Vàng 8  — cần nghiên cứu thêm [Y]
    □ Vàng giả — lý do từ chối cụ thể

  LỜI THỀ:
    "Tôi đã tự vấn qua 5 câu hỏi đầu, đã kiểm tra 5 tình huống
    bẻ gãy, đã phân tích 3 prior art (PA-1, PA-2, PA-3), và
    hoàn toàn chịu trách nhiệm về tính xác thực của phát minh này.
    Đây là Vàng [X] vì [lý do cụ thể]."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
DẤU HIỆU NHẬN BIẾT VÀNG GIẢ — DỪNG NGAY NẾU:

  ❌ tensor_coherence chỉ là alias của meanCoherence → Vàng 7
  ❌ Không có định lý vật lý nào bảo trợ → Vàng 8
  ❌ Cần EBSD hoặc thiết bị đặc biệt → Vàng 8
  ❌ Không hiệu chỉnh nhiệt độ → Vàng 9
  ❌ Không phân biệt được HPHT đã đánh bóng → Vàng 8
  ❌ Claims không bao vây được Raman alternative → Vàng 9
  ✅ Vàng 10 = Tính được từ ảnh thường + phổ PL + O(N) +
     Hiệu chỉnh T + Phân biệt natural/CVD/HPHT đã đánh bóng +
     Non-obvious vs PA-1,2,3 + 5 claims bao vây
═══════════════════════════════════════════════════════════════════
