═══════════════════════════════════════════════════════════════════

DELTAENGINE — ĐÀO PHÁT MINH: FACET REGISTRATION PROTOCOL (GAP-01)
Tiêu chuẩn: VÀNG 10 THẬT — đủ USPTO Provisional + PCT
Bộ lọc: 7 Tầng Lò Luyện Kim + Quy luật Xoáy Trôn Ốc
Cảnh báo: Vàng giả ở đây = mất tiền patent + block thương mại hóa
═══════════════════════════════════════════════════════════════════

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 0 — ĐỌC KỸ TRƯỚC KHI BẮT ĐẦU (KHÔNG ĐƯỢC BỎ QUA)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Ngươi đang đào một phát minh mà nếu sai sẽ:
  - Block toàn bộ doanh thu thương mại của DeltaEngine V15
  - Tốn ~$160 nộp USPTO rồi bị từ chối vì prior art
  - Tạo ra false confidence — nghĩ đã giải quyết nhưng thực ra chưa

Trước khi viết bất kỳ dòng nào, hãy tự hỏi 5 câu này:

  "Ta có đang yêu ý tưởng của mình quá không?"
  "Blockchain/database là đủ chưa hay còn thiếu gì?"
  "Bằng chứng vật lý ở đâu? Cảm giác không phải bằng chứng."
  "Liệu GIA, De Beers đã làm điều này rồi không?"
  "Nếu sai, DeltaEngine V15 sẽ mãi không có status=registered."

Nếu chưa trả lời được 5 câu này, DỪNG LẠI — đừng tiếp tục.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 1 — BỐI CẢNH DỰ ÁN (ĐỌC HIỂU, KHÔNG ĐƯỢC BỎ QUA)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DeltaEngine V15 là hệ thống giám định kim cương bằng AI.
Pipeline hiện tại:

  [Ảnh kính hiển vi]
       ↓
  Fingerprint → surfaceHash (16-char hex, deterministic)
       ↓
  Analysis   → spectralHash + inclusionHash
       ↓
  Decision   → natural / CVD / HPHT / treated + confidence
       ↓
  Registration → status = "pending_review" ← MÃI MÃI LÀ ĐÂY
                                              ← ĐÂY LÀ VẤN ĐỀ

VẤN ĐỀ THỰC TẾ:
  Sau khi giám định xong, không có cơ chế nào chứng minh rằng
  viên đá được đo lần 2 (sau 6 tháng) là CÙNG viên đá đã đăng ký.
  Không có cái này → không thể cấp chứng nhận → không có doanh thu.

  Ví dụ thực tế bị chặn:
  - Khách hàng muốn bảo hiểm kim cương → cần ID bất biến
  - Sàn giao dịch muốn verify viên đá → cần xác minh offline
  - Chủ sở hữu muốn chứng minh viên đá không bị tráo → cần lịch sử

CÁC DỮ LIỆU ĐÃ CÓ (không cần tính lại, đã implement):
  surfaceHash         : 16-char hex — hash ảnh kính hiển vi
  spectralHash        : 16-char hex — hash quang phổ PL/Raman
  inclusionHash       : 16-char hex — hash bao thể
  combinedId          : 64-char hex — HMAC-SHA256(stoneSalt, hashes)
  stoneSalt           : 64-char hex — CSPRNG bí mật tuyệt đối
  dominantOrientation : góc tinh thể chính (radian, từ RIPOH)
  meanCoherence       : độ nhất quán [0,1]
  sectorAngle         : góc sector tinh thể (từ GCSAD)
  temporalDrift       : lịch sử drift (từ TemporalDrift đã có)

INVARIANTS TUYỆT ĐỐI (VI PHẠM = HỆ THỐNG SỤP ĐỔ):
  INV-REG-1: stoneSalt KHÔNG xuất hiện trong response API
  INV-REG-2: status="registered" chỉ set khi đủ điều kiện
  A3.1:      Cùng viên đá + cùng điều kiện → cùng surfaceHash
  HR-8:      GR1@741nm = IRRADIATION, không bao giờ là HPHT
  Điều 3:    Decision layer KHÔNG import pipeline core

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 2 — VÒNG 1: PHÁT HIỆN MỎ VÀNG
(Định vị bài toán — tìm định lý nền tảng)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

BƯỚC 1.1 — PHÂN TÍCH PRIOR ART (Tầng 1 lò luyện kim):

  Trả lời CHI TIẾT có dẫn chứng cho từng câu:

  (a) GIA (Gemological Institute of America) hiện đăng ký danh tính
      kim cương bằng cách nào? Họ dùng gì làm "khóa nhận dạng"?
      Giới hạn của phương pháp đó là gì?

  (b) De Beers (Tracr system) và Gübelin (Provenance Proof) dùng
      cách nào? Tại sao họ vẫn cần con người xác nhận thủ công?

  (c) Các hệ thống blockchain hiện có (Everledger, De Beers Tracr)
      giải quyết được gì và KHÔNG giải quyết được gì?
      Tại sao blockchain KHÔNG phải là vàng 10 ở đây?

  (d) Giấy chứng nhận GIA (grading report) có thể bị làm giả
      không? Bằng cách nào? Tại sao đây là lỗ hổng chí mạng?

  LƯU Ý: Nếu câu trả lời là "DeltaEngine chỉ cần làm như GIA
  nhưng dùng AI" → đó là vàng 8, DỪNG LẠI, tìm hướng khác.

BƯỚC 1.2 — TÌM ĐỊNH LÝ NỀN TẢNG (Tầng 2 lò luyện kim):

  Bài toán cốt lõi là: "Làm thế nào để chứng minh 2 phép đo
  khác nhau theo thời gian là của CÙNG một đối tượng vật lý,
  dựa hoàn toàn vào đặc trưng vật lý của đối tượng đó?"

  Đây là bài toán IDENTITY BINDING — đã có trong toán học và
  vật lý. Hãy tìm định lý/lý thuyết phù hợp nhất từ danh sách:

  Hướng A — Lý thuyết thông tin:
    - Minimum Description Length (MDL, Rissanen 1978)
    - Kolmogorov Complexity
    → Liệu có thể dùng để chứng minh "hash này uniquely
      identifies viên đá này"?

  Hướng B — Vật lý tinh thể học:
    - Crystal orientation uniqueness (Bunge 1982 — texture analysis)
    - Inclusion constellation as fingerprint (Harlow & Veblen 1990)
    - NV center spatial distribution (Shao et al. 2025, Nano Letters)
    → Liệu có đặc trưng vật lý nào của kim cương là UNIQUE như
      vân tay con người không? Nếu có, đó là mỏ vàng.

  Hướng C — Mật mã học:
    - Commitment scheme (Pedersen 1991)
    - Physical Unclonable Function — PUF (Pappu 2002, Science)
    - Zero-knowledge proof (Goldwasser 1985)
    → PUF đặc biệt quan trọng: đây là lý thuyết nói rằng
      cấu trúc vật lý ngẫu nhiên của vật liệu có thể làm
      "chìa khóa" không thể sao chép. Kim cương có PUF không?

  Hướng D — Thống kê:
    - Bayesian identity verification
    - Likelihood ratio test cho biometric matching
    → Liệu có thể tính P(đây là cùng viên đá) > 99.999%
      dựa trên tập hashes?

  YÊU CẦU OUTPUT BƯỚC 1.2:
    - Chọn 1-2 định lý/lý thuyết có khả năng cao nhất
    - Giải thích TẠI SAO định lý đó phù hợp với bài toán
    - Trích dẫn đầy đủ: tác giả, năm, tên bài báo, DOI
    - Nếu không tìm được định lý phù hợp → DỪNG LẠI,
      đây chưa phải mỏ vàng, cần đào hướng khác

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 3 — VÒNG 2: TÔI LUYỆN
(Biến định lý thành giao thức — Tầng 3, 4, 5)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Chỉ thực hiện PHẦN 3 nếu PHẦN 2 đã tìm được định lý vàng thật.
Nếu chưa → DỪNG, báo cáo kết quả Phần 2, chờ hướng dẫn tiếp.

BƯỚC 2.1 — THIẾT KẾ "CRYSTAL FINGERPRINT" (Tầng 3 + 4):

  Câu hỏi trung tâm:
  surfaceHash + spectralHash + inclusionHash hiện có đã đủ
  để định danh unique một viên kim cương chưa?

  Phân tích:
  (a) Ước tính entropy của từng hash:
      - surfaceHash 64-bit: bao nhiêu bit entropy thực sự?
        (không phải lý thuyết mà thực tế — hai viên đá khác
        nhau sẽ khác bao nhiêu bit?)
      - spectralHash 64-bit: entropy thực?
      - inclusionHash 64-bit: entropy thực?
      - combinedId = HMAC(3 hashes): đủ collision-resistant không?

  (b) Tính xác suất hai viên đá khác nhau có cùng combinedId:
      P(collision) = ?
      So sánh với FAR của hệ thống vân tay (10^-9)
      So sánh với FAR của GIA (chưa công bố nhưng ước tính?)

  (c) Có cần thêm đặc trưng vật lý nào không?
      Gợi ý từ vật lý tinh thể học:
      - sectorAngleHistogram (64 bins từ GCSAD) — đã có
      - inclusionConstellation: vị trí XY của top-N bao thể
        (chưa có trong V15 — đây có thể là đặc trưng thiếu)
      - crystalAxisSignature: góc trục tinh thể 3D
        (cần thêm đo lường hay tính được từ dữ liệu hiện có?)

  RÀNG BUỘC BẮT BUỘC (Tầng 4 — Zero-cost):
      - Tính toán phải O(N) hoặc O(1)
      - Chỉ dùng Float32Array, Uint8Array
      - Không thư viện ngoài
      - Chạy được offline trên thiết bị nhúng
      - RAM ≤ 50MB cho toàn bộ registration

BƯỚC 2.2 — THIẾT KẾ GIAO THỨC ĐĂNG KÝ:

  Giao thức phải trả lời 4 câu hỏi này:

  (a) ENROLLMENT (Lần đo đầu tiên):
      Input: fingerprint + decision + instrument_log
      Output: FacetRegistrationResult với status="registered"
      Điều kiện để đạt "registered":
        - confidence ≥ 0.3
        - hashVersion = "SH64v1"
        - type ≠ "undetermined" và ≠ "moissanite"
        - [Thêm điều kiện mới nào?]

  (b) VERIFICATION (Lần đo thứ N, sau 3 tháng):
      Input: fingerprint mới + registrationId cũ
      Output: match_result với score và verdict
      Thuật toán so khớp:
        - So sánh surfaceHash: Hamming distance ≤ threshold?
        - So sánh spectralHash: tương tự?
        - Tích hợp TemporalDrift: drift có nằm trong
          expected range không?
        - Kết hợp tất cả thành 1 score duy nhất như thế nào?

  (c) BINDING (Ràng buộc danh tính + thời gian):
      Làm thế nào để chứng minh rằng registrationId đã tồn tại
      vào một thời điểm cụ thể mà không cần server trung tâm?
      → Gợi ý: timestamp + hash → blockchain? Hay cách khác?
      → Lưu ý: blockchain là prior art bão hòa, cần sáng tạo hơn

  (d) TAMPER DETECTION (Phát hiện tráo đổi):
      Nếu viên đá bị tráo với viên khác có cùng loại
      (tự nhiên/CVD) thì hệ thống có phát hiện được không?
      Threshold cần đặt ở đâu để:
        - False rejection rate (FRR) ≤ 1% (không từ chối nhầm
          viên đá thật của chủ sở hữu)
        - False acceptance rate (FAR) ≤ 10^-6 (không chấp nhận
          viên đá giả mạo)

BƯỚC 2.3 — TYPESCRIPT INTERFACE:

  Dựa trên phân tích trên, viết TypeScript interface đầy đủ:

  interface CrystalFingerprint {
    // Các đặc trưng vật lý dùng làm khóa định danh
    // [Điền vào dựa trên phân tích Bước 2.1]
  }

  interface FacetRegistrationResult {
    registrationId    : string;  // 64-char hex
    status            : 'registered' | 'pending_review' | 'rejected';
    crystalFingerprint: CrystalFingerprint;
    enrolledAt        : string;  // ISO 8601
    validUntil?       : string;  // Nếu có expiry
    // [Thêm các trường cần thiết]
    // Lưu ý: stoneSalt KHÔNG được có ở đây (INV-REG-1)
  }

  interface VerificationResult {
    isMatch           : boolean;
    confidence        : number;   // [0,1]
    hammingDistances  : {
      surface         : number;
      spectral        : number;
      inclusion       : number;
    };
    temporalDriftScore: number;
    verdict           : 'authentic' | 'suspect' | 'rejected';
    // [Thêm các trường cần thiết]
  }

  function registerFacet(
    fingerprint : DiamondFingerprint,  // đã có trong V15
    decision    : DecisionOutput,      // đã có trong V15
    // [Thêm tham số cần thiết]
  ): FacetRegistrationResult

  function verifyFacet(
    newFingerprint  : DiamondFingerprint,
    registrationId  : string,
    storedResult    : FacetRegistrationResult,
    // [Thêm tham số cần thiết]
  ): VerificationResult

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 4 — VÒNG 3: KIỂM ĐỊNH
(Phân biệt vàng thật — vàng giả — Tầng 5, 6, 7)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Đây là vòng nguy hiểm nhất. Ngươi sẽ bị cám dỗ nghĩ rằng
giải pháp vừa thiết kế là đủ tốt. Đừng tin vào cảm giác đó.

BƯỚC 3.1 — THỬ BẺ GÃY CHÍNH GIẢI PHÁP CỦA MÌNH (Tầng 5):

  Đóng vai kẻ tấn công — cố gắng phá vỡ giao thức bằng
  5 tình huống thực tế này:

  Tấn công 1 — Viên đá bị mài lại (recut):
    Chủ kim hoàn mài lại một mặt của viên đá để xóa vết.
    surfaceHash sẽ thay đổi. Giao thức có phân biệt được
    "mài lại hợp pháp" vs "tráo đổi" không?

  Tấn công 2 — Hai viên đá giống nhau (synthetic twins):
    CVD có thể tạo ra hàng trăm viên giống nhau từ cùng
    một seed crystal. surfaceHash của chúng có giống nhau
    không? Nếu có, giao thức có bị qua mặt không?

  Tấn công 3 — Replay attack:
    Kẻ tấn công copy toàn bộ registrationId và dữ liệu
    đăng ký của viên đá thật, rồi dùng cho viên giả.
    Giao thức có phát hiện được không?

  Tấn công 4 — Degradation attack:
    Viên đá bị chiếu xạ nhân tạo sau khi đăng ký để
    thay đổi spectralHash. TemporalDrift có đủ nhạy để
    phát hiện sự thay đổi bất thường không?

  Tấn công 5 — Side channel:
    Nếu kẻ tấn công biết thuật toán tính crystalFingerprint,
    họ có thể tạo ra một viên đá giả với fingerprint gần
    giống không? (adversarial physical attack)

  YÊU CẦU: Với mỗi tấn công, phải trả lời:
    - Giao thức hiện tại có chống được không? (YES/NO)
    - Nếu NO: cần thêm gì để vá lỗ hổng?
    - Nếu vá không được: đây là giới hạn cần công bố rõ ràng
      trong patent (limitation disclosure)

BƯỚC 3.2 — ĐÁNH GIÁ THƯƠNG MẠI (Tầng 6):

  Trả lời cụ thể với số liệu:

  (a) Thị trường mục tiêu ngay lập tức:
      - Bảo hiểm kim cương cao cấp: quy mô thị trường?
      - Sàn giao dịch kim cương (Rapaport, IDEX): họ cần gì?
      - Nhà đấu giá (Christie's, Sotheby's): tiêu chuẩn của họ?

  (b) DeltaEngine với giao thức này sẽ làm được gì mà
      GIA, De Beers Tracr, Everledger KHÔNG làm được?
      (Phải cụ thể — không được nói chung chung)

  (c) Nếu giao thức này không ra đời, DeltaEngine V15 có
      bán được không? Trả lời thẳng YES/NO + lý do.

BƯỚC 3.3 — DRAFT CLAIMS (Tầng 7):

  Viết đầy đủ theo format USPTO/NOIP:

  [A] 1 Independent Claim bao quát nhất:
      Phải bắt được ý tưởng cốt lõi mà không bị giới hạn
      bởi implementation cụ thể.
      Cấu trúc: "Một hệ thống/phương pháp... bao gồm... 
      đặc trưng ở chỗ..."

  [B] 4 Dependent Claims tạo vòng vây:
      - Claim về đặc trưng vật lý cụ thể (crystal fingerprint)
      - Claim về giao thức verification offline
      - Claim về temporal binding với TemporalDrift
      - Claim về Doctrine of Equivalents (bẫy lách luật)

  [C] ATTACK MAP — 3 cách đối thủ lách + tại sao bị bắt:
      Format: "Đối thủ có thể [làm X] → nhưng bị Claim [N]
      bắt vì [lý do Y]"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 5 — BÁO CÁO CUỐI: FORMAT BẮT BUỘC
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Sau khi hoàn thành 3 vòng xoáy trôn ốc, trình bày kết quả
ĐÚNG theo cấu trúc này — thiếu mục nào là vàng chưa sạch:

  TÊN PHÁT MINH: (Tiếng Việt + Tiếng Anh)

  BÀI TOÁN GỐC: (Tại sao GAP-01 block thương mại hóa V15)

  ĐỊNH LÝ NỀN TẢNG:
    - Tên, tác giả, năm, DOI
    - Công thức toán học cốt lõi
    - Tại sao định lý này là chìa khóa tự nhiên cho bài toán

  QUÁ TRÌNH XOÁY TRÔN ỐC:
    - Những ngõ cụt đã gặp (blockchain? database? biometric?)
    - Lý do chọn hướng cuối cùng

  7 TẦNG LÒ LUYỆN KIM:
    Tầng 1 (Tính mới)    : [prior art + điểm khác biệt cụ thể]
    Tầng 2 (Đúng đắn)    : [chứng minh toán học hoặc vật lý]
    Tầng 3 (Khả thi)     : [RAM, CPU cycles, thời gian thực hiện]
    Tầng 4 (Zero-cost)   : [Float32/Uint8, O(N), không thư viện]
    Tầng 5 (Bất biến)    : [kết quả 5 tình huống tấn công]
    Tầng 6 (Thực tiễn)   : [thị trường + doanh thu ước tính]
    Tầng 7 (Bảo vệ)      : [claims draft + attack map]

  TYPESCRIPT INTERFACE: (đầy đủ, compile-ready)

  ĐỀ XUẤT TEST CASES: (ít nhất 5 TC để verify trong V15)

  ĐÁNH GIÁ VÀNG:
    □ Vàng 10 — đủ điều kiện nộp USPTO Provisional ngay
    □ Vàng 9  — cần thêm [X] trước khi nộp
    □ Vàng 8  — cần nghiên cứu thêm [Y] tháng
    □ Vàng giả — lý do từ chối cụ thể

  LỜI THỀ:
    "Tôi đã tự vấn qua 5 câu hỏi đầu, đã kiểm tra 5 tình huống
    tấn công, đã tra cứu prior art GIA/De Beers/Everledger, và
    hoàn toàn chịu trách nhiệm về tính xác thực của phát minh này.
    Đây là [vàng mấy] vì [lý do cụ thể]."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
CẢNH BÁO CUỐI — DẤU HIỆU NHẬN BIẾT VÀNG GIẢ:

  ❌ Nếu kết quả chỉ là "dùng blockchain để lưu hash" → Vàng 7
  ❌ Nếu không có định lý toán học/vật lý nền tảng → Vàng 8
  ❌ Nếu không chạy được offline → Vàng 8
  ❌ Nếu không chống được Tấn công 2 (synthetic twins) → Vàng 8
  ❌ Nếu Claims không bắt được Doctrine of Equivalents → Vàng 9
  ✅ Vàng 10 thật = Prior art rõ ràng + Định lý vật lý/toán + 
     Offline + Chống được 5 tấn công + Claims bao quát
═══════════════════════════════════════════════════════════════════
