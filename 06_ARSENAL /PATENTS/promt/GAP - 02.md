═══════════════════════════════════════════════════════════════════

DELTAENGINE — ĐÀO PHÁT MINH: TENSOR COHERENCE @77K (GAP-02)
Tiêu chuẩn: VÀNG 10 THẬT — Chưa ai trên thế giới công bố
Bộ lọc: 7 Tầng Lò Luyện Kim + Quy luật Xoáy Trôn Ốc
Cảnh báo: real-data-v15.ts dòng tensor_coherence = null
          Đây là khoảng trống khoa học — cơ hội độc quyền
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
PHẦN 1 — BỐI CẢNH

  Trong codebase V15, file src/core/real-data-v15.ts có:
    tensor_coherence: null  ← ghi chú: "research gap"

  meanCoherence hiện có = độ nhất quán định hướng trung bình
  từ Structure Tensor 2x2 của ảnh kính hiển vi bề mặt.
  Giá trị ∈ [0,1]. Đây là đại lượng HÌNH HỌC.

  tensor_coherence còn thiếu = đại lượng VẬT LÝ TINH THỂ —
  mô tả mức độ sắp xếp trật tự của mạng tinh thể kim cương
  ở nhiệt độ 77K (nitrogen lỏng), đo qua phổ quang học.

  TẠI SAO 77K QUAN TRỌNG:
    - Ở 77K, dao động nhiệt giảm mạnh → các đặc trưng tinh thể
      bộc lộ rõ hơn → phân biệt tự nhiên/CVD/HPHT chính xác hơn
    - GR1@741nm và Si-V@737nm chỉ phân giải rõ ở nhiệt độ thấp
    - Dong et al. 2021: nhiệt độ ảnh hưởng trực tiếp đến FWHM
      của các đỉnh phổ (DOI: 10.1016/j.diamond.2021.108389)

  TẠI SAO TENSOR COHERENCE @77K CHƯA CÓ:
    - Các bài báo hiện tại đo coherence từ ảnh EBSD
      (Electron Backscatter Diffraction) — thiết bị đắt tiền
    - Chưa ai tính được tensor coherence từ ảnh kính hiển vi
      quang học thông thường kết hợp với phổ PL@77K
    - Đây là khoảng trống: nếu làm được → patent độc quyền

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 2 — VÒNG 1: PHÁT HIỆN MỎ VÀNG

BƯỚC 1.1 — PHÂN TÍCH PRIOR ART (Tầng 1):

  (a) Các phương pháp hiện tại đo crystal coherence của kim cương:
      - EBSD: độ phân giải cao nhưng cần SEM, chi phí >$500/mẫu
      - X-ray topography: chỉ dùng trong phòng thí nghiệm quốc gia
      - Birefringence imaging: đo được nhưng không định lượng được
      Tại sao không có phương pháp nào dùng ảnh kính hiển vi
      quang học thông thường + phổ PL?

  (b) Tensor coherence trong xử lý ảnh (Structure Tensor —
      Förstner & Gülch 1987, Weickert 1998) đã được dùng để
      đo coherence của texture 2D. Liệu có thể:
      - Mở rộng từ 2D texture coherence sang 3D crystal coherence?
      - Dùng thông tin phổ PL@77K để "nâng chiều" từ 2D lên 3D?

  (c) Koenig et al. (2020) đo coherence của NV centers trong CVD
      diamond bằng cách phân tích FWHM của đỉnh ZPL. Liệu có thể
      dùng cách tiếp cận tương tự cho ảnh kính hiển vi không?

BƯỚC 1.2 — TÌM ĐỊNH LÝ NỀN TẢNG (Tầng 2):

  Bài toán: "Tính tensor coherence của tinh thể kim cương
  từ ảnh kính hiển vi quang học + phổ PL@77K,
  không cần EBSD hoặc X-ray."

  Các định lý/lý thuyết cần khảo sát:

  Hướng A — Quang học tinh thể:
    - Jones Calculus (Jones 1941): mô tả trạng thái phân cực
      ánh sáng qua tinh thể. Liệu có thể dùng để suy ra
      crystal orientation tensor từ ảnh phân cực?
    - Mueller Matrix (Mueller 1943): tổng quát hóa Jones
      cho ánh sáng không kết hợp. Phù hợp hơn với kính hiển vi?

  Hướng B — Vật lý thống kê:
    - Order Parameter (Landau 1937): đại lượng đo mức độ
      trật tự của hệ vật lý. Crystal coherence chính là
      một order parameter. Công thức nào phù hợp?
    - Orientational Order Parameter S = <P2(cosθ)>:
      dùng trong liquid crystal physics (de Gennes 1971).
      Kim cương là tinh thể cứng — có áp dụng được không?

  Hướng C — Phổ học:
    - Huang-Rhys factor (Huang & Rhys 1950): đo mức độ
      coupling giữa electron và phonon trong tinh thể.
      Liên quan đến crystal quality và coherence.
    - FWHM của ZPL (Zero-Phonon Line) phụ thuộc vào
      crystal coherence — có thể đảo ngược để tính coherence?

  YÊU CẦU OUTPUT:
    - Chọn định lý phù hợp nhất với ràng buộc:
      chỉ dùng ảnh kính hiển vi + phổ PL, không EBSD
    - Viết công thức toán học cụ thể
    - Giải thích tại sao định lý này là chìa khóa tự nhiên

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 3 — VÒNG 2: TÔI LUYỆN

BƯỚC 2.1 — HIỆN THỰC HÓA (Tầng 3 + 4):

  Thiết kế hàm tính tensor_coherence với ràng buộc:
    - Input: orientField (64 phần tử, đã có), phổ PL (array)
    - Output: tensor_coherence ∈ [0,1]
    - Độ phức tạp: O(N)
    - Chỉ dùng Float32Array, không thư viện
    - Chạy được ở bất kỳ nhiệt độ nào,
      có hiệu chỉnh nhiệt độ theo Dong 2021

  Gợi ý hướng tính:
    - Từ orientField → Structure Tensor 2x2 → eigenvalues λ1, λ2
    - coherence_2d = (λ1-λ2)²/(λ1+λ2)² (đã có)
    - Từ phổ PL → FWHM của đỉnh chính → spectral_coherence
    - tensor_coherence = f(coherence_2d, spectral_coherence, T)
    - Hàm f là gì? Đây là phần cần phát minh.

  RÀNG BUỘC ZERO-COST (Tầng 4):
    - Không dùng FFT library
    - Không dùng matrix inversion
    - Tất cả tính bằng fixed-point arithmetic

BƯỚC 2.2 — TYPESCRIPT INTERFACE:

  interface TensorCoherenceResult {
    tensorCoherence     : number;  // [0,1] — đây là giá trị mới
    coherence2D         : number;  // đã có — từ Structure Tensor
    spectralCoherence   : number;  // mới — từ FWHM phổ PL
    temperatureCorrection: number; // theo Dong 2021
    crystalQualityGrade : 'excellent'|'good'|'fair'|'poor';
    confidence          : number;  // [0,1]
  }

  function computeTensorCoherence(
    orientField : Float32Array,  // 64 phần tử
    plSpectrum  : Float32Array,  // phổ PL
    sampleTempK : number,        // nhiệt độ đo
  ): TensorCoherenceResult

  Viết implementation đầy đủ với unit tests.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 4 — VÒNG 3: KIỂM ĐỊNH

BƯỚC 3.1 — 5 TÌNH HUỐNG BẺ GÃY (Tầng 5):

  Tình huống 1: Kim cương tự nhiên chất lượng cao (D-IF)
    tensor_coherence phải gần 1.0. Nếu không → sai.

  Tình huống 2: CVD chất lượng thấp (nhiều inclusion)
    tensor_coherence phải thấp hơn tự nhiên. Nếu không → sai.

  Tình huống 3: HPHT đã được đánh bóng kỹ
    coherence_2d có thể cao nhưng spectral_coherence vẫn
    tiết lộ cấu trúc sector. Phân biệt được không?

  Tình huống 4: Đo ở 293K thay vì 77K
    Hàm hiệu chỉnh nhiệt độ có còn cho kết quả tin cậy?
    Hay phải từ chối đo ở nhiệt độ phòng?

  Tình huống 5: Ảnh kính hiển vi bị mờ (LOW_TEXTURE_QUALITY)
    orientField không đáng tin → tensor_coherence cũng không
    đáng tin. Hệ thống có phát hiện và báo lỗi không?

BƯỚC 3.2 — CLAIMS DRAFT (Tầng 7):

  [A] Independent Claim:
      "Phương pháp tính tensor coherence của tinh thể kim cương
      từ ảnh kính hiển vi quang học và phổ quang phát quang,
      bao gồm: (a)... (b)... đặc trưng ở chỗ..."

  [B] 4 Dependent Claims bao vây:
      - Claim về hiệu chỉnh nhiệt độ
      - Claim về kết hợp coherence_2d và spectral_coherence
      - Claim về crystalQualityGrade phân loại
      - Claim về Doctrine of Equivalents

  [C] Attack Map: 3 cách lách + tại sao bị bắt

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 5 — BÁO CÁO CUỐI (cùng format GAP-01)

  Đánh giá thẳng: Vàng mấy và tại sao.
  Nếu chưa đủ vàng 10: chỉ ra đúng 1 việc cần làm thêm.

  Dấu hiệu vàng giả:
  ❌ tensor_coherence chỉ là alias của meanCoherence → Vàng 7
  ❌ Không có định lý vật lý nền tảng → Vàng 8
  ❌ Cần EBSD hoặc thiết bị đặc biệt → Vàng 8
  ❌ Không hiệu chỉnh nhiệt độ → Vàng 9
  ✅ Vàng 10 = Tính được từ ảnh thường + phổ PL + O(N) +
     Hiệu chỉnh T + Phân biệt được 3 loại kim cương
═══════════════════════════════════════════════════════════════════
