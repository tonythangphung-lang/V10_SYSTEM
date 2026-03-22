═══════════════════════════════════════════════════════════════════

DELTAENGINE — ĐÀO PHÁT MINH: FLUX-FREE HPHT DETECTION (GAP-03)
Tiêu chuẩn: VÀNG 10 THẬT — GIA cũng chưa giải được hoàn toàn
Bộ lọc: 7 Tầng Lò Luyện Kim + Quy luật Xoáy Trôn Ốc
Cảnh báo: Đây là loại gian lận tinh vi nhất — sai là nguy hiểm
═══════════════════════════════════════════════════════════════════

PHẦN 0 — TỰ VẤN TRƯỚC KHI BẮT ĐẦU

  "GCSAD đã phát hiện HPHT qua góc 54.7° rồi — còn thiếu gì?"
  "Flux-free HPHT khác gì HPHT thông thường về mặt vật lý?"
  "Nếu không có kim loại bao thể, còn dấu hiệu vật lý nào?"
  "D'Haenens-Johansson 2022 đã làm gì và còn thiếu gì?"
  "Nếu phát hiện sai → kết tội nhầm viên đá tự nhiên → thảm họa."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 1 — BỐI CẢNH

  HPHT thông thường: dùng kim loại catalyst (Fe, Ni, Co)
    → để lại kim loại bao thể → dễ phát hiện bằng XRF
    → GCSAD phát hiện được qua góc sector 54.7°

  HPHT Flux-free (thế hệ mới, sau 2018):
    → KHÔNG dùng kim loại catalyst
    → KHÔNG có kim loại bao thể
    → Nitrogen distribution khác nhưng rất tinh vi
    → Sector zoning vẫn còn nhưng mờ hơn sau đánh bóng
    → GIA cần máy DiamondView UV đặc biệt để phát hiện
    → DeltaEngine V15 hiện CHƯA phát hiện được loại này

  BÀI BÁO NỀN:
    D'Haenens-Johansson et al. (2022), Gems & Gemology, GIA:
    "Large colorless HPHT-grown synthetic diamonds"
    → Mô tả đặc trưng quang học nhưng chưa có thuật toán
       tự động phát hiện từ ảnh kính hiển vi thông thường

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 2 — VÒNG 1: PHÁT HIỆN MỎ VÀNG

BƯỚC 1.1 — PHÂN TÍCH PRIOR ART (Tầng 1):

  (a) GIA DiamondView: chiếu UV 230nm → kích thích
      fluorescence theo sector pattern → chụp ảnh màu.
      Tại sao cần UV đặc biệt? Tại sao không thể dùng
      ánh sáng thường hoặc UV thông thường (365nm)?

  (b) Nitrogen aggregation states trong HPHT flux-free:
      - Chủ yếu là Type IIa (không có nitrogen) hoặc
        Type Ib (nitrogen phân tán đơn lẻ — single N)
      - Tự nhiên chủ yếu Type Ia (nitrogen tập hợp — A/B centers)
      - Phổ IR có thể phân biệt được không?
        Nếu có → đây là dấu hiệu vật lý để khai thác

  (c) Strain birefringence:
      HPHT flux-free có internal strain khác tự nhiên.
      Đo được bằng ảnh phân cực không? Tại sao các hệ thống
      hiện tại không dùng cách này?

BƯỚC 1.2 — TÌM ĐỊNH LÝ NỀN TẢNG (Tầng 2):

  Bài toán: "Phát hiện HPHT flux-free từ ảnh kính hiển vi
  quang học + phổ PL@77K, không cần DiamondView hay EBSD."

  Hướng A — Nitrogen aggregation kinetics:
    - Lý thuyết khuếch tán nitrogen (Kaiser & Bond 1959):
      tốc độ aggregation N→A→B centers phụ thuộc T và thời gian.
      HPHT flux-free ở T cao trong thời gian ngắn →
      nitrogen ở trạng thái khác tự nhiên (hàng tỷ năm ở T thấp)
    - Liệu có thể suy ra nitrogen state từ phổ PL không?

  Hướng B — Sector boundary sharpness:
    - HPHT flux-free vẫn có sector zoning nhưng biên giới
      mờ hơn sau đánh bóng. GCSAD đo góc histogram nhưng
      chưa đo "độ sắc nét" của biên giới sector.
    - BTW (Boundary Transition Width) từ PatchHash V3 có
      thể dùng để đo độ sắc nét này không?

  Hướng C — Photoluminescence pattern:
    - HPHT flux-free thường có 3H center (503nm) khác với
      H3 center (503nm) trong irradiated natural.
    - Phân biệt 3H vs H3 từ phổ PL có thể làm được không?
    - Lưu ý: HR-8 invariant phải được tuân thủ tuyệt đối

  YÊU CẦU OUTPUT:
    Với mỗi hướng: khả thi hay không? Lý do cụ thể.
    Chọn hướng tốt nhất và viết công thức.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 3 — VÒNG 2: TÔI LUYỆN

BƯỚC 2.1 — HIỆN THỰC HÓA (Tầng 3 + 4):

  Thiết kế hàm detectFluxFreeHPHT:
    Input: orientField, plSpectrum@77K, sectorAngleHistogram
    Output: FluxFreeHPHTResult
    Độ phức tạp: O(N)
    Không thư viện ngoài

  interface FluxFreeHPHTResult {
    isFluxFreeHPHT      : boolean;
    confidence          : number;   // [0,1]
    nitrogenState       : 'IIa'|'Ib'|'Ia'|'unknown';
    sectorBoundaryWidth : number;   // BTW từ PatchHash V3
    plPatternScore      : number;   // từ phổ PL
    evidence            : string[]; // danh sách bằng chứng
    warning             : string[]; // cảnh báo nếu không chắc
  }

BƯỚC 2.2 — TÍCH HỢP VÀO V15:

  Chỉ ra chính xác:
  - File nào cần sửa trong codebase V15
  - Dòng nào cần thêm
  - Invariant nào bị ảnh hưởng
  - Test cases nào cần thêm

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 4 — VÒNG 3: KIỂM ĐỊNH

BƯỚC 3.1 — 5 TÌNH HUỐNG BẺ GÃY (Tầng 5):

  Tình huống 1: HPHT flux-free Type IIa chất lượng cao
    Hệ thống phải phát hiện được. Nếu không → vàng giả.

  Tình huống 2: Tự nhiên Type IIa (rất hiếm, ~2% kim cương)
    Phải KHÔNG bị nhầm với HPHT flux-free.
    Đây là false positive nguy hiểm nhất.

  Tình huống 3: CVD chất lượng cao đã được annealed
    Nitrogen state sau annealing có giống HPHT flux-free không?
    Phải phân biệt được.

  Tình huống 4: HPHT flux-free đã được irradiated sau đó
    HR-8 invariant phải được duy trì.
    GR1@741nm vẫn = IRRADIATION, không phải HPHT.

  Tình huống 5: Ảnh đã qua đánh bóng kỹ
    Sector boundary bị làm mờ → BTW tăng giả tạo.
    Phân biệt được "đánh bóng làm mờ" vs "biên giới tự nhiên mờ"?

BƯỚC 3.2 — CLAIMS DRAFT (Tầng 7):

  Lưu ý đặc biệt: Claims phải bao gồm điều khoản rõ ràng
  rằng GR1@741nm KHÔNG BAO GIỜ là bằng chứng HPHT (HR-8).
  Nếu thiếu điều này → patent có thể bị challenge.

  [A] Independent Claim
  [B] 4 Dependent Claims
  [C] Attack Map đặc biệt chú ý:
      Cách lách nguy hiểm nhất: đối thủ claim rằng
      họ phát hiện "HPHT không có kim loại" mà không
      dùng nitrogen aggregation analysis.
      Claims của ta có bắt được không?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 5 — BÁO CÁO CUỐI

  Dấu hiệu vàng giả:
  ❌ Chỉ dùng GCSAD góc 54.7° → đã có rồi, không mới → Vàng 7
  ❌ Cần DiamondView UV → không khả thi trong V15 → Vàng 8
  ❌ Nhầm Type IIa tự nhiên với HPHT flux-free → Vàng 7
  ❌ Vi phạm HR-8 invariant → KHÔNG ĐƯỢC CHẤP NHẬN
  ✅ Vàng 10 = Phát hiện được từ ảnh thường + phổ PL +
     Không nhầm Type IIa tự nhiên + Tuân thủ HR-8
═══════════════════════════════════════════════════════════════════
