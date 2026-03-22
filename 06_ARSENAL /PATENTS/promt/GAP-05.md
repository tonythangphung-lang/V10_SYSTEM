═══════════════════════════════════════════════════════════════════

DELTAENGINE — ĐÀO PHÁT MINH: CROSS-MODAL CONSISTENCY (GAP-05)
Tiêu chuẩn: VÀNG 9→10 — Vòng vây cho 3 hash của V15
Bộ lọc: 7 Tầng Lò Luyện Kim + Quy luật Xoáy Trôn Ốc
Cảnh báo: Hiện tại 3 hash (surface/spectral/inclusion) độc lập
          Không có cơ chế kiểm tra chúng có nhất quán không
═══════════════════════════════════════════════════════════════════

PHẦN 0 — TỰ VẤN TRƯỚC KHI BẮT ĐẦU

  "surfaceHash nói 'tự nhiên', spectralHash nói 'CVD' →
   hệ thống hiện tại xử lý thế nào?"
  "MODAL_CONFLICT đã có trong V15 rồi — còn thiếu gì?"
  "Liệu cross-modal consistency có thể là phát minh riêng
   hay chỉ là feature improvement?"
  "Nếu chỉ là cải tiến nhỏ → vàng 7, không đáng nộp patent."
  "Điểm mới thực sự phải là: MAP VẬT LÝ của các combination
   nào là IMPOSSIBLE."

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 1 — BỐI CẢNH

  V15 hiện có MODAL_CONFLICT detection nhưng:
    - Chỉ trigger human_review chung chung
    - Không có lý do cụ thể tại sao conflict xảy ra
    - Không có bản đồ "combination nào là impossible"
    - Không phân biệt được: conflict do lỗi đo lường
      hay conflict vì bị tấn công hay conflict vì viên đá thật sự lạ

  Ví dụ các combination cần mapping:

  IMPOSSIBLE combinations (vật lý không cho phép):
    - surfaceHash: HPHT sector + spectralHash: GR1@741nm
      → Impossible vì HR-8: GR1 = irradiation không phải HPHT
    - surfaceHash: CVD striation + spectralHash: HPHT metallic
      → Impossible vì hai phương pháp chế tạo khác nhau
    - sectorAngle: 54.7° + type: CVD
      → Impossible vì 54.7° là dấu hiệu HPHT

  POSSIBLE nhưng rare combinations:
    - type: natural + spectralHash: GR1 → natural irradiated
    - type: CVD + spectralHash: GR1 → CVD irradiated
    - Cần phân biệt rare-but-real với impossible

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 2 — VÒNG 1: PHÁT HIỆN MỎ VÀNG

BƯỚC 1.1 — PHÂN TÍCH PRIOR ART (Tầng 1):

  (a) Multimodal fusion trong gemology:
      Các phòng lab lớn (GIA, Gübelin) có kết hợp
      nhiều phép đo không? Họ xử lý mâu thuẫn thế nào?
      Tại sao chưa có hệ thống tự động nào làm điều này?

  (b) Constraint satisfaction trong AI:
      CSP (Constraint Satisfaction Problem) đã được nghiên cứu
      từ thập kỷ 1970. Áp dụng vào physical constraints của
      kim cương — đây có phải là prior art không?

  (c) Knowledge graph + logical reasoning:
      Dùng knowledge graph để encode physical constraints
      rồi dùng inference engine để detect violations.
      Tại sao cách này không phù hợp với V15?
      (Gợi ý: quá chậm, cần thư viện nặng)

BƯỚC 1.2 — TÌM ĐỊNH LÝ NỀN TẢNG (Tầng 2):

  Bài toán: "Thiết kế bản đồ physical constraints của
  kim cương dưới dạng có thể tính toán O(1)."

  Hướng A — Boolean logic encoding:
    Mỗi constraint là một boolean expression.
    Kết hợp tất cả thành một constraint matrix.
    Tính toán violation score trong O(1).

  Hướng B — Thermodynamics of crystal growth:
    Dùng lý thuyết nhiệt động học tinh thể (Gibbs 1876)
    để derive các constraints từ nguyên lý vật lý đầu tiên.
    Đây là cách tiếp cận "từ gốc rễ" thay vì "từ quan sát".
    Nếu làm được → prior art cực ít → vàng 10.

  Hướng C — Mutual information:
    I(X;Y) = entropy của correlation giữa 2 hash.
    Nếu I(surfaceHash; spectralHash) quá thấp → inconsistent.
    Cần ước tính mutual information trong O(N) — khó.

  YÊU CẦU OUTPUT:
    Liệt kê ít nhất 10 physical constraints cụ thể
    với căn cứ khoa học cho từng constraint.
    Đây là phần quan trọng nhất — không có căn cứ = vàng giả.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 3 — VÒNG 2: TÔI LUYỆN

BƯỚC 2.1 — CONSTRAINT MAP:

  Xây dựng bảng đầy đủ:

  | surfaceFeature | spectralFeature | inclusion | verdict |
  |----------------|-----------------|-----------|---------|
  | HPHT_sector    | GR1@741nm       | any       | IMPOSSIBLE |
  | CVD_striation  | HPHT_metallic   | metal     | IMPOSSIBLE |
  | ... (ít nhất 20 rows) ...                               |

  Mỗi row phải có:
    - Căn cứ vật lý cụ thể (tên bài báo, năm)
    - Xác suất xảy ra trong thực tế (nếu possible)

BƯỚC 2.2 — TYPESCRIPT IMPLEMENTATION:

  interface ConsistencyCheckResult {
    isConsistent        : boolean;
    violatedConstraints : ConstraintViolation[];
    consistencyScore    : number;    // [0,1]
    conflictType        : 'impossible'|'rare_but_real'|
                          'measurement_error'|'attack_suspected';
    recommendation      : string;
  }

  function checkCrossModalConsistency(
    fingerprint : DiamondFingerprint,
    decision    : DecisionOutput,
  ): ConsistencyCheckResult
  // Phải O(1) sau khi constraint map được load
  // RAM cho constraint map ≤ 1MB

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 4 — VÒNG 3: KIỂM ĐỊNH

BƯỚC 3.1 — 5 TÌNH HUỐNG BẺ GÃY (Tầng 5):

  Tình huống 1: Viên đá tự nhiên bình thường
    Tất cả constraints phải pass. Score = 1.0.

  Tình huống 2: CVD irradiated (possible nhưng rare)
    Phải phân loại là 'rare_but_real', không phải 'impossible'.

  Tình huống 3: HPHT + GR1 (impossible combination)
    Phải detect ngay lập tức với evidence cụ thể.

  Tình huống 4: Lỗi đo lường (spectralHash bị noise)
    Phân biệt được 'measurement_error' vs 'attack_suspected'?

  Tình huống 5: Viên đá lạ chưa từng gặp
    Không có constraint nào match → phải trả về
    'rare_but_real' với low confidence, không phải crash.

BƯỚC 3.2 — CLAIMS DRAFT (Tầng 7):

  Điểm mới nhất cần bảo vệ:
  THERMODYNAMIC DERIVATION của constraints —
  nếu đây là lần đầu tiên constraints được derive từ
  nhiệt động học tinh thể thay vì từ quan sát empirical
  → đây là vàng 10 thật.

  [A] Independent Claim tập trung vào thermodynamic origin
  [B] 4 Dependent Claims bao vây implementation
  [C] Attack Map: đối thủ claim "tôi chỉ check consistency
      bằng machine learning" → bị Claims bắt thế nào?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
PHẦN 5 — BÁO CÁO CUỐI

  Dấu hiệu vàng giả:
  ❌ Chỉ là if-else kiểm tra 2-3 rules → Vàng 7
  ❌ Không có căn cứ vật lý cho constraints → Vàng 8
  ❌ Không phân biệt impossible vs rare-but-real → Vàng 8
  ❌ Chỉ trigger human_review không có lý do → đã có rồi → Vàng 7
  ✅ Vàng 10 = Thermodynamic derivation + ≥20 constraints +
     Phân biệt 4 loại conflict + O(1) lookup
═══════════════════════════════════════════════════════════════════
