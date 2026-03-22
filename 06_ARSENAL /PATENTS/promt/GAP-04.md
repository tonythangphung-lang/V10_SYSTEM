═══════════════════════════════════════════════════════════════════

DELTAENGINE — ĐÀO PHÁT MINH: ADVERSARIAL ATTACK RESISTANCE (GAP-04)
Tiêu chuẩn: VÀNG 9→10 — Vòng vây bảo vệ toàn bộ V15
Bộ lọc: 7 Tầng Lò Luyện Kim + Quy luật Xoáy Trôn Ốc
Cảnh báo: Không có cái này → đối thủ chỉ cần chụp ảnh
          ở góc đặc biệt để qua mặt GCSAD và PatchHash
═══════════════════════════════════════════════════════════════════

PHẦN 0 — TỰ VẤN TRƯỚC KHI BẮT ĐẦU

  "Adversarial attack trong giám định kim cương là gì cụ thể?"
  "Ai sẽ cố tình tấn công hệ thống này và bằng cách nào?"
  "Có thể defend hoàn toàn không hay chỉ raise the bar?"
  "Nếu defense không đủ tốt, false sense of security nguy hiểm hơn
   không có defense."
  "Bằng chứng ở đâu rằng loại tấn công này xảy ra trong thực tế?"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 1 — BỐI CẢNH

  Kẻ tấn công thực tế trong ngành kim cương:
    - Người bán muốn qua mặt hệ thống giám định tự động
    - Kẻ làm giả chuyên nghiệp với thiết bị tốt
    - Người có viên đá tốt muốn tránh bị phát hiện đã xử lý

  Các cách tấn công cụ thể vào V15:
    Attack 1 — Rotation attack:
      Xoay viên đá đến góc mà GCSAD cho kết quả ambiguous.
      GCSAD đo histogram góc — nếu xoay đến góc trung gian
      giữa 54.7° và 12° thì kết quả sẽ thế nào?

    Attack 2 — Lighting manipulation:
      Chiếu sáng từ góc đặc biệt để làm nổi hoặc ẩn
      các đặc trưng surface texture. meanCoherence có thể
      bị thay đổi giả tạo không?

    Attack 3 — Polish attack:
      Đánh bóng kỹ bề mặt để xóa dấu hiệu CVD striation.
      CSSD (Striation Signature Detector) có còn hoạt động?

    Attack 4 — Thermal treatment:
      Nung viên đá ở nhiệt độ vừa đủ để thay đổi một số
      đặc trưng quang phổ nhưng không phá vỡ cấu trúc.

    Attack 5 — Image injection:
      Gửi ảnh đã được chỉnh sửa (adversarial image) thay vì
      ảnh thật. Hệ thống có detect được không?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 2 — VÒNG 1: PHÁT HIỆN MỎ VÀNG

BƯỚC 1.1 — PHÂN TÍCH PRIOR ART (Tầng 1):

  (a) Adversarial robustness trong computer vision:
      Goodfellow et al. 2014 (FGSM), Madry et al. 2018 (PGD).
      Tại sao các defense trong image classification KHÔNG
      áp dụng trực tiếp được vào giám định kim cương?
      (Gợi ý: domain khác nhau, physical constraint khác nhau)

  (b) Physical adversarial attacks:
      Eykholt et al. 2018 — dán sticker lên biển báo giao thông.
      Trong giám định kim cương, "physical adversarial attack"
      là gì? Có bị ràng buộc vật lý không?
      (Ví dụ: không thể thay đổi crystal structure mà vẫn
       giữ nguyên hình dạng viên đá)

  (c) Consistency-based detection:
      Nếu ảnh bị chỉnh sửa hoặc viên đá bị chụp ở điều kiện
      bất thường → các hash sẽ KHÔNG nhất quán với nhau.
      Liệu cross-modal consistency check là đủ?

BƯỚC 1.2 — TÌM ĐỊNH LÝ NỀN TẢNG (Tầng 2):

  Bài toán: "Phát hiện ảnh đầu vào hoặc điều kiện đo
  bị cố ý tạo ra để đánh lừa hệ thống giám định."

  Hướng A — Statistical anomaly detection:
    - Mahalanobis distance (Mahalanobis 1936):
      đo khoảng cách từ một điểm đến phân phối chuẩn.
      Nếu input quá xa phân phối training data → suspicious.
    - Extreme Value Theory (Gumbel 1958):
      mô hình hóa xác suất của các giá trị cực trị.
      Phù hợp cho phát hiện outlier trong giám định.

  Hướng B — Physical consistency constraints:
    - Các đặc trưng vật lý của kim cương KHÔNG độc lập.
    - Ví dụ: nếu surfaceHash nói CVD nhưng sectorAngle
      nói HPHT → impossible combination → attack detected.
    - Cần map đầy đủ các "impossible combinations" dựa trên
      vật lý tinh thể học.

  Hướng C — Input validation:
    - Statistical properties của ảnh kính hiển vi thật
      khác với ảnh synthetic hoặc bị chỉnh sửa.
    - PRNU (Photo Response Non-Uniformity — Lukas 2006):
      dấu vân tay của sensor máy ảnh.
    - Natural image statistics (Simoncelli 2001):
      ảnh tự nhiên tuân theo power-law spectral distribution.

  YÊU CẦU OUTPUT:
    Chọn 1-2 hướng. Viết công thức detection.
    Chỉ ra false positive rate chấp nhận được là bao nhiêu?
    (Nếu detect nhầm viên đá thật là tấn công → không dùng được)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 3 — VÒNG 2: TÔI LUYỆN

BƯỚC 2.1 — HIỆN THỰC HÓA (Tầng 3 + 4):

  interface AdversarialDetectionResult {
    isAdversarial       : boolean;
    confidence          : number;    // [0,1]
    attackType          : 'rotation'|'lighting'|'polish'|
                          'thermal'|'image_injection'|'unknown';
    physicalConsistency : number;    // [0,1] — các hash nhất quán?
    statisticalAnomaly  : number;    // [0,1] — Mahalanobis score
    recommendation      : 'accept'|'flag_for_review'|'reject';
    evidence            : string[];
  }

  function detectAdversarialInput(
    fingerprint : DiamondFingerprint,
    imageStats  : ImageStatistics,   // cần định nghĩa
    // Thêm tham số cần thiết
  ): AdversarialDetectionResult

  YÊU CẦU QUAN TRỌNG:
    False Positive Rate ≤ 0.1%
    (Tức là cứ 1000 viên đá thật, tối đa 1 viên bị nhầm
     là tấn công — ngưỡng này có hợp lý không?)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 4 — VÒNG 3: KIỂM ĐỊNH

BƯỚC 3.1 — 5 TÌNH HUỐNG BẺ GÃY (Tầng 5):

  Tình huống 1: Viên đá thật chụp ở điều kiện ánh sáng tốt
    Không được bị flag là adversarial.

  Tình huống 2: Viên đá thật chụp ở điều kiện ánh sáng xấu
    Không được bị flag là adversarial — chỉ LOW_TEXTURE_QUALITY.

  Tình huống 3: CVD bị xoay đến góc 33° (giữa 12° và 54.7°)
    Phải detect được là rotation attack.

  Tình huống 4: Ảnh CVD được Photoshop thêm vân tự nhiên
    Phải detect được là image injection.

  Tình huống 5: Kẻ tấn công biết thuật toán detection
    và cố ý tạo input nằm trong distribution thật.
    Đây là white-box attack — có defense không?

BƯỚC 3.2 — CLAIMS DRAFT (Tầng 7):

  [A] Independent Claim:
      Tập trung vào physical consistency constraint —
      đây là điểm mới nhất, prior art ít nhất.

  [B] Dependent Claims bao vây cả:
      - Statistical anomaly detection
      - Cross-modal consistency
      - Image authenticity verification

  [C] Attack Map:
      Đặc biệt chú ý: đối thủ có thể claim rằng họ
      chỉ detect "ảnh bất thường" mà không dùng
      physical consistency. Claims của ta có bắt được không?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 5 — BÁO CÁO CUỐI

  Dấu hiệu vàng giả:
  ❌ Chỉ dùng threshold đơn giản → prior art → Vàng 7
  ❌ False positive > 1% → không dùng được → Vàng 8
  ❌ Không detect được white-box attack → cần công bố limitation
  ✅ Vàng 10 = Physical consistency + Statistical anomaly +
     FPR ≤ 0.1% + Detect được 4/5 attack types
═══════════════════════════════════════════════════════════════════
