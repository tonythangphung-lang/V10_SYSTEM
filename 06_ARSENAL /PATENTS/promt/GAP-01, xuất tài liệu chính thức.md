═══════════════════════════════════════════════════════════════════
DELTAENGINE GAP-01 — XUẤT TÀI LIỆU CHÍNH THỨC
Yêu cầu: 4 file đầu ra — không thiếu file nào
Tiêu chuẩn: Đủ nộp USPTO + đủ để Bố Già hiểu + đủ cho kỹ sư
═══════════════════════════════════════════════════════════════════

CONTEXT ĐẦY ĐỦ (đọc trước khi viết):

Phát minh tên: Crystal Identity Binding Protocol via Physical
Unclonable Function (CIBP-PUF)
Mã: GAP-01 — DeltaEngine V15/V16
Tác giả/Inventor: Phùng Quyết Thắng

Các file đã có (dùng làm nguồn):
  - facet-register.ts       → implementation registerFacet()
  - facet-registration-protocol.ts → implementation verifyFacet() + tests
  - gap-01-claims.md (hoặc gap-01-claims-v2.md) → claims đã viết

Tóm tắt phát minh (dùng khi viết tài liệu):

  VẤN ĐỀ: Sau khi giám định kim cương bằng AI, không có cơ chế
  toán học nào chứng minh rằng viên đá được đo lần 2 (6 tháng sau)
  là CÙNG viên đá đã đăng ký — mà không cần server, không cần
  con người, không thể bị làm giả. DeltaEngine V15 bị chặn ở
  status="pending_review" mãi mãi → không có doanh thu thương mại.

  GIẢI PHÁP: Dùng đặc trưng vật lý của chính viên kim cương như
  một "Physical Unclonable Function" (PUF) tự nhiên:
    - surfaceHash: hash ảnh kính hiển vi bề mặt
    - spectralHash: hash phổ photoluminescence/Raman
    - inclusionHash: hash vị trí bao thể nội tại
    - inclusionConstellation: tọa độ XY chuẩn hóa các bao thể
    - enrolledGr1Signal: baseline GR1@741nm lưu tại enrollment

  Kết hợp thành cPUF-R (composite PUF Response), tạo:
    - registrationId = HMAC-SHA256(stoneSalt, cPUF-R)
    - commitment = HMAC-SHA256(stoneSalt, regId+time+driftBounds)
    - publicAnchor = SHA256(commitment)
    stoneSalt chỉ tồn tại trong RAM, biến mất sau enrollment.

  Verification offline hoàn toàn — không cần stoneSalt, không
  cần server, không cần blockchain.

  Temporal Drift: mỗi loại đá có hệ số drift riêng theo thời gian.
  HR-8 invariant: GR1@741nm tăng > 0.05 sau enrollment → reject ngay.

  KHÁC GÌ SO VỚI THẾ GIỚI:
    - GIA: laser inscription trên giấy → bị mài xóa được
    - De Beers Tracr: blockchain + human attestation → cần internet
    - Everledger: lưu metadata → không verify vật lý
    - Gübelin: single-modal spectral → cần lab trung tâm
    DeltaEngine: multi-modal PUF + offline + temporal drift +
    cryptographic commitment → chưa ai có cả 4 yếu tố này

  ĐỊNH LÝ NỀN TẢNG:
    [REF-1] Pappu et al. (2002) Physical One-Way Functions.
            Science 297(5589). DOI: 10.1126/science.1074376
    [REF-2] Harlow & Veblen (1990) Inclusion constellation.
            Science 251(4994). DOI: 10.1126/science.251.4994.652
    [REF-3] Gruber et al. (1997) NV center in diamond.
            Science 276(5321). DOI: 10.1126/science.276.5321.2012
    [REF-4] Pedersen (1991) Commitment scheme. CRYPTO 1991.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FILE 1 — MÔ TẢ SÁNG CHẾ TIẾNG VIỆT (.docx)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Tên file: GAP01_MoTaSangChe_VI.docx
Ngôn ngữ: Tiếng Việt hoàn toàn
Format: Word document (.docx), font Times New Roman 13pt,
        căn đều 2 bên, margin 2.5cm tất cả các phía

Cấu trúc bắt buộc (theo chuẩn NOIP Việt Nam):

  1. TRANG BÌA
     - Tên sáng chế (tiếng Việt)
     - Tên tác giả: Phùng Quyết Thắng
     - Ngày soạn
     - Phân loại quốc tế (IPC): G06F 21/64, G01N 21/84

  2. TÓM TẮT SÁNG CHẾ (≤ 200 từ)
     - Vấn đề kỹ thuật
     - Giải pháp cốt lõi
     - Kết quả đạt được

  3. LĨNH VỰC KỸ THUẬT

  4. TÌNH TRẠNG KỸ THUẬT (Prior Art)
     - GIA, De Beers Tracr, Everledger, Gübelin
     - Hạn chế của từng hệ thống
     - Khoảng trống kỹ thuật cần lấp đầy

  5. BẢN CHẤT KỸ THUẬT CỦA SÁNG CHẾ
     5.1 Tổng quan kiến trúc
     5.2 Giai đoạn đăng ký (Enrollment)
         - Sinh stoneSalt bằng CSPRNG nội bộ
         - Tính cPUF-R từ 5 đặc trưng vật lý
         - Tính commitment + publicAnchor
         - INV-REG-1: stoneSalt không bao giờ lưu
     5.3 Giai đoạn xác minh (Verification)
         - Hamming distance cho 3 hash
         - Hausdorff distance cho constellation
         - Temporal drift budget
         - HR-8: GR1@741nm override
     5.4 Mô hình toán học
         - Công thức PUF: P[f(c,M₁)=f(c,M₂)] < 2^(-k)
         - Poisson uniqueness: P(collision) < 10^(-15)
         - Drift model: budget = λ_type × elapsed_years
         - FAR ≤ 10^(-6), FRR ≤ 1%
     5.5 Ưu điểm so với prior art (bảng so sánh)

  6. MÔ TẢ NGẮN GỌN CÁC HÌNH VẼ
     (mô tả flowchart đăng ký và flowchart xác minh)

  7. CÁC PHƯƠNG ÁN THỰC HIỆN ƯU TIÊN
     - Phương án 1: Online server (stoneSalt lưu server)
     - Phương án 2: Offline hoàn toàn (publicAnchor)
     - Phương án 3: Hybrid (enrollment online, verify offline)

  8. YÊU CẦU BẢO HỘ (Claims — từ gap-01-claims.md)
     Claim 1 đến Claim 5 dịch sang tiếng Việt chuẩn pháp lý

  9. TÀI LIỆU THAM KHẢO (4 references đã verified)

Yêu cầu đặc biệt:
  - Mỗi section bắt đầu trang mới
  - Số trang tự động
  - Header: "GAP-01 — CIBP-PUF — MẬT"
  - Công thức toán học dùng Equation Editor Word

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FILE 2 — PATENT SPECIFICATION TIẾNG ANH (.docx)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Tên file: GAP01_PatentSpec_EN.docx
Ngôn ngữ: Tiếng Anh — USPTO standard
Format: Word document (.docx), font Times New Roman 12pt,
        double-spaced (2.0), margin 2.5cm, line number bên trái

Cấu trúc theo USPTO 37 C.F.R. § 1.77:

  TITLE OF INVENTION:
  "Gemstone Physical Identity Binding Protocol Using Composite
   Physical Unclonable Function with Temporal Drift Compensation"

  CROSS-REFERENCE TO RELATED APPLICATIONS: None

  TECHNICAL FIELD

  BACKGROUND OF THE INVENTION
    - Problem statement
    - Deficiencies of prior art (GIA/Tracr/Everledger/Gübelin)
    - Need for the invention

  SUMMARY OF THE INVENTION
    - Brief description of solution
    - Key advantages (4 points: multi-modal, offline, temporal,
      cryptographic binding)

  BRIEF DESCRIPTION OF THE DRAWINGS
    - Figure 1: Enrollment flowchart
    - Figure 2: Verification flowchart
    - Figure 3: System architecture

  DETAILED DESCRIPTION OF PREFERRED EMBODIMENTS

    Section A — Crystal PUF Response (cPUF-R)
      Mô tả kỹ 5 đặc trưng vật lý, cách tính từng hash,
      tại sao mỗi đặc trưng là unique theo PUF theory

    Section B — Enrollment Protocol
      stoneSalt generation (CSPRNG), registrationId computation
      (HMAC-SHA256 với \x00 separator), commitment, publicAnchor
      Bắt buộc: INV-REG-1 là invariant tuyệt đối

    Section C — Verification Protocol
      hammingDistanceHex(), hausdorffConstellation(),
      sectorHistogramDistance(), temporal drift budget,
      HR-8 irradiation check (GR1@741nm), verdict logic

    Section D — Mathematical Foundations
      PUF theorem (Pappu 2002): P[f(c,M₁)=f(c,M₂)] < 2^(-k)
      Poisson inclusion uniqueness: P(collision) < 10^(-15)
      FAR/FRR derivation
      Drift model: budget(t) = λ_type × (elapsed_days/365)

    Section E — Alternative Embodiments
      Online mode, offline mode, hybrid mode

    Section F — Limitation Disclosure (37 C.F.R. § 1.56)
      Clean stones (Type IIa), recut scenario, calibration

  CLAIMS (copy từ gap-01-claims.md, format USPTO)
    Claim 1 (Independent Method)
    Claims 2–5 (Dependent)

  ABSTRACT (≤ 150 words, present tense)

  Yêu cầu đặc biệt:
    - Line numbering tự động bên lề trái (chuẩn USPTO)
    - "CONFIDENTIAL — ATTORNEY-CLIENT PRIVILEGE" ở header
    - Mỗi claim trên dòng mới, numbered
    - Abstract trang riêng cuối file

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FILE 3 — BẢN LATEX (.tex)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Tên file: GAP01_PatentSpec.tex
Mục đích: Lưu trữ lâu dài, compile ra PDF chất lượng cao,
          dùng khi nộp PCT quốc tế

Package cần dùng:
  \usepackage[utf8]{inputenc}
  \usepackage[T1]{fontenc}
  \usepackage{geometry}  % margin
  \usepackage{amsmath}   % công thức
  \usepackage{amssymb}
  \usepackage{hyperref}  % DOI links
  \usepackage{booktabs}  % bảng đẹp
  \usepackage{enumitem}  % claims formatting
  \usepackage{fancyhdr}  % header/footer
  \usepackage{lineno}    % line numbering

Cấu trúc LaTeX:

  \documentclass[12pt]{article}
  % preamble đầy đủ

  % TITLE
  \title{Gemstone Physical Identity Binding Protocol\\
         Using Composite Physical Unclonable Function\\
         with Temporal Drift Compensation}
  \author{Phùng Quyết Thắng \\ DeltaEngine Research}
  \date{2026}

  % Các section theo thứ tự USPTO
  \section{Technical Field}
  \section{Background}
    \subsection{Prior Art Analysis}
    \subsection{Deficiencies}
  \section{Summary}
  \section{Detailed Description}
    \subsection{Crystal PUF Response}

    % Công thức phải đầy đủ:
    \begin{equation}
      P[f(c, M_1) = f(c, M_2)] < 2^{-k} \quad \forall M_1 \neq M_2
    \end{equation}

    \begin{equation}
      \text{registrationId} = \text{HMAC-SHA256}(s,
        h_{\text{surf}} \| \texttt{\small0x00} \|
        h_{\text{spec}} \| \texttt{\small0x00} \|
        h_{\text{incl}})
    \end{equation}

    \begin{equation}
      \text{budget}(t) = \lambda_{\text{type}} \times
        \frac{t_{\text{elapsed}}}{365}
    \end{equation}

    \begin{equation}
      P(\text{collision} \mid N=5, V=1\text{mm}^3) < 10^{-15}
    \end{equation}

    \subsection{Enrollment Protocol}
    \subsection{Verification Protocol}
    \subsection{Mathematical Foundations}

  % CLAIMS — dùng enumerate custom
  \section*{Claims}
  \begin{enumerate}[label=\textbf{\arabic*.}, leftmargin=*]
    \item (Independent) ...
    \item (Dependent on claim 1) ...
    ...
  \end{enumerate}

  % Prior art table
  \begin{table}[h]
  \begin{tabular}{lllll}
  \toprule
  System & Method & Offline & Auto & Physical Binding \\
  \midrule
  GIA & Paper report & No & No & No \\
  De Beers Tracr & Blockchain & No & No & No \\
  Everledger & Database & No & No & No \\
  Gübelin & Single-modal & No & No & Partial \\
  \textbf{CIBP-PUF} & \textbf{cPUF+commit} &
    \textbf{Yes} & \textbf{Yes} & \textbf{Yes} \\
  \bottomrule
  \end{tabular}
  \end{table}

  \section*{Abstract}
  \bibliography{references}  % BibTeX

  % File references.bib phải bao gồm:
  @article{pappu2002,
    author = {Pappu, R. and Recht, B. and Taylor, J. and Gershenfeld, N.},
    title  = {Physical One-Way Functions},
    journal= {Science},
    year   = {2002},
    volume = {297},
    number = {5589},
    pages  = {2026--2030},
    doi    = {10.1126/science.1074376}
  }
  % ... 3 references còn lại tương tự

Yêu cầu đặc biệt:
  - File phải compile được với pdflatex không có lỗi
  - Không dùng package không chuẩn
  - Mọi công thức toán học đều trong equation environment
  - Comment tiếng Việt trong code LaTeX để dễ chỉnh sửa sau

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
FILE 4 — TÀI LIỆU NỘI BỘ ĐA TẦNG (.docx)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Tên file: GAP01_TaiLieuNoiBo.docx
Mục đích: Tài liệu nội bộ — không nộp ra ngoài
Format: Word document (.docx), có màu sắc theo lớp đọc

QUAN TRỌNG: Mỗi phần có 3 LỚP màu nền khác nhau:
  🟢 Nền XANH LÁ = Lớp 1 — Bố Già và người mới
     Không có công thức. Chỉ dùng ví dụ đời thường.
  🔵 Nền XANH DƯƠNG = Lớp 2 — Nhà đầu tư và quản lý
     So sánh thị trường, con số cụ thể, ROI.
  🟣 Nền TÍM = Lớp 3 — Kỹ sư và nhà khoa học
     Công thức, code, thuật toán chi tiết.

Cấu trúc:

  ════════════════════════════════════
  PHẦN 1: NÓ LÀ GÌ?
  ════════════════════════════════════

  🟢 LỚP 1 — Giải thích bằng câu chuyện:
    "Hãy tưởng tượng bạn mua một viên kim cương trị giá
     500 triệu đồng. 2 năm sau, bạn muốn bán lại. Người mua
     hỏi: 'Đây có phải đúng viên đá ban đầu không hay đã
     bị tráo?' Hiện tại không có cách nào chứng minh điều đó
     mà không cần gửi về GIA tốn 6 tuần và 10 triệu đồng.
     CIBP-PUF giải quyết điều đó trong 30 giây, offline,
     không cần internet."

  🔵 LỚP 2 — Giải thích cho nhà đầu tư:
    Thị trường bảo hiểm kim cương: $2.1B/năm
    Thị trường resale: $20B/năm
    Vấn đề hiện tại: GIA verification mất 2-4 tuần, $150-300
    DeltaEngine: 30 giây, offline, $X/lần (tùy pricing model)
    Rào cản gia nhập thị trường: 4 yếu tố không ai có đồng thời

  🟣 LỚP 3 — Giải thích kỹ thuật:
    cPUF-R = {surfaceHash‖spectralHash‖inclusionHash‖constellation}
    registrationId = HMAC-SHA256(stoneSalt, cPUF-R)
    verification = Hamming(h_new, h_stored) + Hausdorff + drift

  ════════════════════════════════════
  PHẦN 2: TẠI SAO CẦN NÓ?
  ════════════════════════════════════

  🟢 LỚP 1:
    "DeltaEngine V15 hiện tại giám định được kim cương nhưng
     không thể 'đăng ký' viên đá đó. Giống như bác sĩ chẩn
     đoán được bệnh nhưng không cấp được hồ sơ bệnh án. Không
     có hồ sơ → không ai trả tiền cho bác sĩ đó. CIBP-PUF
     là hồ sơ bệnh án của viên kim cương."

  🔵 LỚP 2:
    Pipeline hiện tại: status luôn = "pending_review"
    Không có status="registered" → không có certificate
    Không có certificate → không ký được hợp đồng B2B
    Revenue model bị chặn hoàn toàn
    CIBP-PUF mở khóa: API subscription + certificate fee +
    re-verification fee (resale market)

  🟣 LỚP 3:
    src/registration/ hiện tại:
      registerFacet() → chưa implement
      status mãi = "pending_review"
    Gap cụ thể: thiếu cryptographic binding giữa
    vật lý viên đá và bản ghi số

  ════════════════════════════════════
  PHẦN 3: GIẢI PHÁP ĐÃ THỰC HIỆN NHƯ THẾ NÀO?
  ════════════════════════════════════

  🟢 LỚP 1 — Bước enrollment:
    "Khi đăng ký viên đá lần đầu, hệ thống:
     (1) Chụp ảnh kính hiển vi bề mặt → tạo 'dấu vân tay' bề mặt
     (2) Đo phổ ánh sáng → tạo 'dấu vân tay' quang học
     (3) Ghi vị trí các vết tạp chất bên trong → 'bản đồ sao'
     (4) Tạo một khóa bí mật ngẫu nhiên, dùng để mã hóa 3 dấu
         vân tay trên thành một ID duy nhất
     (5) Xóa khóa bí mật ngay lập tức — không lưu ở đâu
     Kết quả: một 'chứng chỉ vật lý' gắn với viên đá này
     và chỉ viên đá này mà thôi."

  🟢 LỚP 1 — Bước verification:
    "Lần sau muốn xác minh, chỉ cần chụp ảnh lại và đo lại.
     Hệ thống so sánh với lần đăng ký: nếu giống nhau (có cho
     phép một chút sai số do thời gian) → authentic.
     Nếu khác nhiều → rejected. Không cần internet."

  🔵 LỚP 2 — Lợi thế cạnh tranh cụ thể:
    | Tính năng          | GIA  | Tracr | DeltaEngine |
    | Offline verify     | Không| Không | CÓ          |
    | Tự động (không AI) | Không| Không | CÓ          |
    | Phát hiện tráo đổi | Không| Không | CÓ          |
    | Phát hiện chiếu xạ | Không| Không | CÓ (HR-8)   |
    | Thời gian verify   | 4 tuần| 5 phút| < 30 giây   |

  🟣 LỚP 3 — Chi tiết kỹ thuật enrollment:
    // Bước 1: sinh stoneSalt
    const stoneSalt = randomBytes(32).toString('hex')
    // Bước 2: tính registrationId
    const cPUF_R = surfaceHash + '\x00' + spectralHash
                 + '\x00' + inclusionHash
    const regId  = HMAC-SHA256(stoneSalt, cPUF_R)
    // Bước 3: commitment
    const commit = HMAC-SHA256(stoneSalt, regId+'\x00'+time
                  +'\x00'+JSON.stringify(driftBounds))
    // Bước 4: publicAnchor (không cần stoneSalt để verify)
    const anchor = SHA256(commit)
    // stoneSalt bị xóa — không bao giờ lưu (INV-REG-1)

  🟣 LỚP 3 — Chi tiết verification:
    hS  = hammingDistance(new.surfaceHash, stored.surfaceHash)
    hSp = hammingDistance(new.spectralHash, stored.spectralHash)
    hI  = hammingDistance(new.inclusionHash, stored.inclusionHash)
    hC  = hausdorffDistance(new.constellation, stored.constellation)

    // Temporal drift budget
    yrs  = elapsedDays / 365
    adjS = BASE_THRESHOLD.surface + driftRate × yrs

    // HR-8: irradiation override
    if (new.gr1Signal - stored.enrolledGr1Signal > 0.05)
      → rejected (post-enrollment irradiation detected)

    // Verdict
    pass = count(hS≤adjS, hSp≤adjSp, hI≤adjI, hC≤0.18)
    verdict = pass≥3 ? 'authentic' : pass=2 ? 'suspect' : 'rejected'

  ════════════════════════════════════
  PHẦN 4: TẠI SAO ĐÂY LÀ PHÁT MINH?
  ════════════════════════════════════

  🟢 LỚP 1:
    "Không ai trên thế giới đã kết hợp tất cả những thứ này
     cùng một lúc:
     (1) Đọc 'dấu vân tay vật lý' từ 3 nguồn độc lập
     (2) Tạo 'chứng chỉ mã hóa' mà không cần lưu khóa bí mật
     (3) Xác minh được sau nhiều tháng mà không cần internet
     (4) Phát hiện nếu viên đá bị chiếu xạ sau khi đăng ký
     Từng thứ riêng lẻ không phải phát minh.
     Kết hợp 4 thứ cho đá quý → đây là phát minh."

  🔵 LỚP 2:
    Prior art analysis (bảng 4 hệ thống đã phân tích)
    Không có hệ thống nào có đủ 4 yếu tố:
    multi-modal PUF + offline + temporal drift + cryptographic binding
    Đây là "bó đũa" — từng cây đũa không khó bẻ,
    cả bó thì không ai bẻ được trong 20 năm tới.

  🟣 LỚP 3:
    Tính mới (Novelty):
      - Gübelin: single-modal PL spectral hash → prior art
      - DeltaEngine: 3-modal cPUF-R → novel combination
    Tính không hiển nhiên (Non-obviousness):
      - Kết hợp PUF theory (Pappu 2002) với gemology là bước
        nhảy không tự nhiên — không kỹ sư nào làm tự nhiên
    Tính ứng dụng (Utility):
      - status="registered" mở khóa revenue model V15
      - FAR ≤ 10^(-6) đủ cho insurance/auction standards

  ════════════════════════════════════
  PHẦN 5: GIỚI HẠN VÀ HƯỚNG PHÁT TRIỂN
  ════════════════════════════════════

  🟢 LỚP 1:
    "Hệ thống hiện tại không hoàn hảo với:
     - Kim cương quá sạch (không có tạp chất) → kém chính xác hơn
     - Nếu viên đá bị mài lại → cần đăng ký lại
     Đây là giới hạn đã được công bố trung thực — không phải
     che giấu. Hệ thống vẫn hoạt động tốt với 95%+ kim cương
     thương mại thông thường."

  🟣 LỚP 3:
    Limitation Disclosure (37 C.F.R. § 1.56):
    1. Type IIa (inclusionCount < 3) → status=pending_review
       Fallback: NV center mapping (Gruber 1997)
    2. Recut → surfaceModifiedFlag=true, cần re-enrollment
    3. Empirical calibration cần ≥50 viên đá thật
       để validate Hamming distribution assumptions

  ════════════════════════════════════
  PHẦN 6: TIMELINE VÀ CHECKLIST HÀNH ĐỘNG
  ════════════════════════════════════

  🔵 LỚP 2 (Bố Già đọc phần này để ra quyết định):

    ĐÃ HOÀN THÀNH:
    ✅ registerFacet() — implement xong, stoneSalt ephemeral
    ✅ verifyFacet() — implement xong, 15 TCs pass
    ✅ Claims 1-5 — viết xong, ready nộp
    ✅ Prior art analysis — 4 hệ thống
    ✅ References — 4 bài báo verified DOI

    CẦN LÀM TRƯỚC KHI NỘP PCT:
    ☐ Thu thập 50+ viên đá thật để calibrate thresholds
    ☐ Patent attorney review Claims 1-5 (đặc biệt Claim 5 DoE)
    ☐ Vẽ 3 hình vẽ cho USPTO (flowchart enrollment, verify, arch)
    ☐ Viết Abstract ≤ 150 words

    NỘP USPTO PROVISIONAL NGAY:
    → $320 (micro-entity) hoặc $800 (small entity)
    → Bảo hộ 12 tháng để thu thập empirical data
    → Sau 12 tháng nộp full application + PCT

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
YÊU CẦU XUẤT FILE — BẮT BUỘC TUÂN THEO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Sau khi hoàn thành, xuất ra ĐÚNG 4 file:

  [FILE 1] GAP01_MoTaSangChe_VI.docx
  [FILE 2] GAP01_PatentSpec_EN.docx
  [FILE 3] GAP01_PatentSpec.tex
  [FILE 4] GAP01_TaiLieuNoiBo.docx

Paste toàn bộ nội dung của FILE 3 (.tex) ra chat để
Bố Già copy về — file .tex không download được trực tiếp.

Với 3 file .docx: thông báo rõ tên file và nội dung tóm tắt
mỗi file sau khi xuất xong.

KHÔNG xuất pseudocode hay outline. Xuất file thật,
nội dung đầy đủ, có thể dùng ngay.

Báo cáo khi hoàn thành:
  "4/4 files hoàn thành:
   [1] GAP01_MoTaSangChe_VI.docx — X trang
   [2] GAP01_PatentSpec_EN.docx  — X trang
   [3] GAP01_PatentSpec.tex      — X dòng LaTeX
   [4] GAP01_TaiLieuNoiBo.docx  — X trang"

═══════════════════════════════════════════════════════════════════
