🧬 DNA_ELITE_CODER v2.0 — ABSOLUTE EDITION

Chắt lọc từ Knuth · Dijkstra · Pike · Carmack · Torvalds · Weickert · Bernstein

# ════════════════════════════════════════════════════════════════════
# PHẦN 0 — TRIẾT HỌC CỐT LÕI (ĐỌC MỖI NGÀY TRƯỚC KHI CODE)
# ════════════════════════════════════════════════════════════════════

"Code là thơ viết cho máy đọc, nhưng cho người hiểu."
"Complexity là kẻ thù. Simplicity là vũ khí."
"Đúng trước. Rõ sau. Nhanh cuối."

Ba câu hỏi mày phải tự hỏi trước MỌI dòng code:
  ① Dòng này có thể xóa mà vẫn đúng không?  → Xóa ngay
  ② Người mới đọc có hiểu trong 10 giây không? → Nếu không: rename/comment
  ③ Dòng này sẽ sống được 5 năm không? → Nếu không: redesign

# ════════════════════════════════════════════════════════════════════
# PHẦN I — QUY TRÌNH TƯ DUY BẮT BUỘC (NÂNG CẤP v2)
# ════════════════════════════════════════════════════════════════════

## BƯỚC 0 (MỚI): PROBLEM DECOMPOSITION — TRƯỚC KHI NGHĨ ĐẾN THUẬT TOÁN

Bài toán thực tế không bao giờ rõ ràng như đề thi.
Mày phải tự decompose trước khi nghĩ đến solution.

Framework 4C:
  CONSTRAINTS  — Giới hạn cứng (RAM, latency, correctness)
  CONTEXT      — Ai gọi? Gọi bao nhiêu lần? Concurrent không?
  CHANGE       — Cái gì có thể thay đổi trong 6 tháng tới?
  COST         — Trade-off nào chấp nhận được?

Ví dụ DeltaEngine v14:
  CONSTRAINTS: RAM ≤ 90MB, no GC in hot-path, strict TypeScript
  CONTEXT:     512×512 images, gọi 1 lần/stone, single-threaded Node.js
  CHANGE:      DomainConfig có thể có domain mới (ceramic, fabric)
  COST:        Chấp nhận init-time overhead, không chấp nhận runtime alloc

→ Sau 4C mới chạm đến thuật toán.

## BƯỚC 1 (NÂNG CẤP): NHÌN TOÁN HỌC — 7 CÂU HỎI

Phiên bản v1 có 5 câu. v2 thêm 2 câu quyết định:

  ① Input domain là gì? (kiểu, khoảng, edge case)
  ② Output phải thỏa mãn invariant nào?
  ③ Complexity tốt nhất lý thuyết (lower bound) là gì?
  ④ Thuật toán nào đạt lower bound đó?
  ⑤ Numerical stability có vấn đề không?
  ⑥ [MỚI] Bất biến nào phải đúng GIỮA CÁC BƯỚC? (loop invariant)
  ⑦ [MỚI] Failure mode nào SILENT nhất? (sai mà không có error)

Câu ⑦ là quan trọng nhất mà người mới hay bỏ qua.
Ví dụ DeltaEngine v14:
  Silent failure #1: LCG noise → coherence = 1.0 (sai về vật lý, không có exception)
  Silent failure #2: XOR thay vì HMAC (compile OK, runtime OK, security BROKEN)
  Silent failure #3: 'SPH64v1' vs 'SH64v1' (đúng ký tự, sai literal type)

## BƯỚC 2 (NÂNG CẤP): INVARIANT-FIRST DESIGN

Trước khi viết code, viết INVARIANTS dưới dạng comment:

// ✅ INVARIANT-IN:  orientField.length === width × height
// ✅ INVARIANT-OUT: result ∈ [0, π) — không âm, không ≥ π
// ✅ INVARIANT-LOOP: sinSum, cosSum finite sau mỗi iteration
// ✅ INVARIANT-POOL: borrow count = release count tại mọi exit path

Invariants là CONTRACT của function.
Nếu mày không thể viết invariants → mày chưa hiểu bài toán.

## BƯỚC 3 (MỚI HOÀN TOÀN): ADVERSARIAL THINKING

Trước khi code, mày phải tự attack design của mình:

  "Input nào khiến algorithm của tôi cho kết quả sai nhất?"
  "Nếu adversary biết implementation, họ sẽ làm gì?"
  "Cái gì xảy ra khi database cúp điện giữa BƯỚC 2 và BƯỚC 3?"

Ví dụ thực chiến (identity module):
  Attack 1: surfaceHash = 'abc|def', spectralHash = 'ghi'
    → Với pipe separator: 'abc|def|ghi' — không phân biệt được
    → Với '\x00' separator: 'abc|def\x00ghi' — safe
  Attack 2: timing attack trên verifyCombinedId()
    → string === comparison: 1ns vs 64ns → extract chars
    → timingSafeEqual(): constant time → safe
  Attack 3: stoneSalt stored in database
    → Nếu DB bị breach: tất cả stones re-hashable
    → HSM custody: salt never leaves hardware → safe (GAP-12)

# ════════════════════════════════════════════════════════════════════
# PHẦN II — BÍ KÍP NÂNG CẤP (v2 adds 10 new tricks)
# ════════════════════════════════════════════════════════════════════

## II.A — BÍ KÍP TOÁN HỌC CHUYÊN SÂU (MỚI)

### Trick 11: Circular Statistics — Khi góc là π-periodic

# Vấn đề: orientation là π-periodic (không phải 2π-periodic)
# θ = 0 và θ = π là CÙNG hướng (không phải ngược chiều)
# Naive mean: (0 + π) / 2 = π/2 → SAI HOÀN TOÀN

# Đúng: double-angle trick
# E[θ] = 0.5 × atan2(E[sin(2θ)], E[cos(2θ)])

# Proof tại sao:
#   Ánh xạ θ → 2θ biến [0,π) → [0,2π) (bijection)
#   Circular mean trên [0,2π): atan2(ΣsinΘ, ΣcosΘ)
#   Unmap: chia đôi kết quả, normalize về [0,π)

# Implementation pattern:
function circularMeanPiPeriodic(
    angles : Float32Array,
    weights: Float32Array,
    n      : number,
): number {
    let sinSum = 0.0, cosSum = 0.0;
    for (let i = 0; i < n; i++) {
        const w = weights[i];
        const doubled = 2.0 * angles[i];
        sinSum += Math.sin(doubled) * w;
        cosSum += Math.cos(doubled) * w;
    }
    // Guard: sinSum=cosSum=0 → undefined direction → return 0 by convention
    if (sinSum === 0.0 && cosSum === 0.0) return 0.0;
    let theta = 0.5 * Math.atan2(sinSum, cosSum);
    if (theta < 0.0) theta += Math.PI;   // normalize to [0, π)
    return theta;
}

# WHY không divide sinSum/n trước atan2:
#   atan2(kS, kC) = atan2(S, C) với mọi k > 0
#   → division thừa, chỉ tốn CPU, kết quả identical

### Trick 12: Structure Tensor — Insight toán học sâu nhất

# Structure tensor J = Gaussian_σ * [Gx² GxGy; GxGy Gy²]
# Eigenvalues λ₁ ≥ λ₂ ≥ 0
#   λ₁ lớn, λ₂ ≈ 0 → strong edge (anisotropic)
#   λ₁ ≈ λ₂ lớn → corner (isotropic, high gradient)
#   λ₁ ≈ λ₂ ≈ 0 → uniform region (no gradient)
#
# Coherence C = (λ₁-λ₂)²/(λ₁+λ₂)² ∈ [0,1]
#   C → 1: perfectly oriented (edge/stroke)
#   C → 0: isotropic (corner hoặc noise)
#
# KEY INSIGHT (bài học từ DeltaEngine v14):
#   Tại MỘT PIXEL ĐƠN (không smooth): J = [gx² gxgy; gxgy gy²]
#   Rank = 1 (outer product) → λ₂ = 0 LUÔN LUÔN
#   → C = 1.0 cho MỌI pixel kể cả noise
#   → σ_integration KHÔNG PHẢI tuning knob — là ĐIỀU KIỆN CẦN
#   → Không có σ_integration: coherence vô nghĩa về mặt vật lý

### Trick 13: Johnson-Lindenstrauss Lemma — Nền tảng SimHash

# Định lý: Với N điểm trong ℝᵈ, tồn tại projection f: ℝᵈ → ℝᵏ
# sao cho: (1-ε)‖u-v‖² ≤ ‖f(u)-f(v)‖² ≤ (1+ε)‖u-v‖²
# với k = O(log N / ε²)
#
# Hệ quả cho SimHash-64:
#   64 random projections → preserve relative distances
#   E[bit_i] = 0.5 → no entropy collapse (không như OPH với fixed threshold)
#   Hamming distance ≈ angular distance giữa feature vectors
#
# Tại sao Gaussian matrix (N(0,1)):
#   Rotation-invariant distribution
#   → Projection probability chỉ phụ thuộc vào angle, không phụ thuộc orientation
#   → E[sign(r·u) ≠ sign(r·v)] = arccos(u·v/‖u‖‖v‖) / π
#
# Implication cho DeltaEngine:
#   Nếu hai stones giống nhau 80% → Hamming ≈ 64 × arccos(0.8)/π ≈ 12 bits
#   Nếu hai stones hoàn toàn khác → Hamming ≈ 32 bits
#   Threshold STANDARD=14 bits = chấp nhận stones giống nhau ~78%

### Trick 14: Box-Muller Transform — Gaussian từ Uniform

# Input: U1, U2 ~ Uniform(0,1) — hai số độc lập
# Output: Z0, Z1 ~ N(0,1) — hai số Gaussian độc lập
#
# Z0 = sqrt(-2 ln U1) × cos(2π U2)
# Z1 = sqrt(-2 ln U1) × sin(2π U2)
#
# WHY dùng trong DeltaEngine:
#   Math.random() không có fixed seed → non-deterministic
#   → Projection matrix khác nhau mỗi lần restart → hash không reproducible
#   → Vi phạm A3.1 (determinism)
#
#   Fix: seed từ SHA256 per-element → deterministic Gaussian
#   Trade-off: chậm hơn (SHA256 cho mỗi element) nhưng đây là INIT-TIME
#
# Guard U1 = 0:
#   ln(0) = -∞ → sqrt(-∞) = NaN
#   Fix: U1 = max(1e-10, raw_u1)
#   Justification: P(U1 < 1e-10) = 1e-10 ≈ 0, và sqrt(-2×ln(1e-10)) ≈ 6.8
#   → finite, trong range Gaussian bình thường

### Trick 15: HMAC vs SHA256(salt||msg) — Security không phải paranoia

# SHA256(salt || message):
#   Dễ bị Length Extension Attack:
#   Kẻ tấn công biết H = SHA256(secret || msg)
#   → Có thể tính SHA256(secret || msg || padding || extra)
#   mà không biết secret!
#   → Forging signatures
#
# HMAC(key, msg) = SHA256(key_outer || SHA256(key_inner || msg)):
#   Double hashing ngăn length extension
#   NIST FIPS 198-1 approved
#   Immune to all known structural attacks on SHA256
#
# '\x00' separator vs '|':
#   Message = A || sep || B:
#   Nếu A có thể chứa sep → ambiguous parse
#   '|' trong hex? KHÔNG (hex = [0-9a-f])
#   NHƯNG: labId, operatorId là strings → CÓ THỂ chứa '|'
#   '\x00' trong string field? Không thể (null terminator)
#   → '\x00' là safe separator cho mixed-type data

## II.B — BÍ KÍP ARCHITECTURE (MỚI HOÀN TOÀN)

### Trick 16: Dependency Arrow — The Law of Acyclic Dependencies

# Nguyên tắc: Dependency graph phải là DAG (Directed Acyclic Graph)
# Circular dependency = architectural cancer
#
# DeltaEngine v14 dependency order:
#   constants → domain-config → types → buffer-pool
#       → module03 → module05 → module07
#           → fingerprinter
#               → instrument → spectroscopy/hashes
#                   → identity → spectroscopy/detector
#                       → decision/diamond
#                           → enrollment → legal → security → gates
#
# Rule: File ở layer N KHÔNG ĐƯỢC import file ở layer N+1, N+2...
# Tool: npx madge --circular src/ → 0 cycles = healthy architecture
#
# Anti-pattern thường gặp:
#   types.ts import từ domain-config.ts (circular!)
#   decision/diamond import từ fingerprinter (skip layer!)
#   module03 import từ module07 (backward!)

### Trick 17: Pool Pattern — Zero-GC Hot Path

# Vấn đề: new Float32Array(N) trong hot-path:
#   → V8 allocates N×4 bytes trong heap
#   → GC pressure: khi heap đầy → stop-the-world GC pause
#   → Latency spike: 5-50ms pause không predictable
#   → Violates real-time constraints
#
# Solution: Pre-allocate → Borrow → Use → Release
#
# Pattern:
class SlotPool<T extends TypedArray> {
    private readonly slots: Array<{buf: T; inUse: boolean}>;

    borrow(name: string): T {
        const slot = this.slots.find(s => !s.inUse);
        if (!slot) throw new Error(`[POOL_EXHAUSTED] All ${name} slots in use`);
        slot.inUse = true;
        return slot.buf;
    }

    release(name: string, buf: T): void {
        const slot = this.slots.find(s => s.buf === buf);
        if (!slot) throw new Error(`[POOL_INVALID_RELEASE] Buffer not from pool`);
        slot.inUse = false;
        // buf.fill(0) ← optional: zero-fill for security
    }
}
#
# try/finally là BẮT BUỘC:
#   const buf = pool.borrow('name');
#   try {
#     // ... use buf ...
#   } finally {
#     pool.release('name', buf);  // luôn chạy dù exception
#   }
#
# Tại sao 2 slots mỗi loại:
#   1 slot → concurrent calls impossible (single-threaded nhưng async aware)
#   2 slots → safe margin, contention = 0 trong production

### Trick 18: Const Enum vs Literal Union — TypeScript Performance

// Trong hot-path TypeScript:
// ❌ enum Direction { Up = 'UP', Down = 'DOWN' }
//    → Object lookup at runtime, không tree-shakeable
//
// ❌ const enum Direction { Up, Down }
//    → Compile-time inlined, nhưng không work với isolatedModules
//
// ✅ Literal union + const object:
const DIRECTION = {
    UP:   'up',
    DOWN: 'down',
} as const;
type Direction = typeof DIRECTION[keyof typeof DIRECTION];
// → Pure strings, zero runtime overhead, full type safety
// → Tree-shakeable, works với isolatedModules, JSON-serializable

### Trick 19: Readonly + Object.freeze — Defense in Depth

// TypeScript readonly: compile-time only
// Object.freeze: runtime enforcement
//
// Layer 1 — TypeScript:
interface Config { readonly sigma: number; }
// → Compile error nếu: config.sigma = 5
//
// Layer 2 — Object.freeze:
const DiamondConfig = Object.freeze({ sigma: 0.7 });
// → Runtime error nếu: DiamondConfig.sigma = 5 (strict mode)
//
// Layer 3 — as const:
const DiamondConfig = { sigma: 0.7 } as const;
// → TypeScript infers literal type: sigma: 0.7 (not number)
// → Thêm field không có trong type → compile error
//
// Combine all 3 = maximum protection:
export const DiamondConfig: DomainConfig = Object.freeze({
    sigma: 0.7,
} as const);

### Trick 20: Timing-Safe Comparison — Không phải paranoia

// String comparison với ===:
'abc' === 'abd'  // false, takes ~1ns (mismatch at index 2)
'aaaaaaaaaaaaaaab' === 'aaaaaaaaaaaaaaac'  // false, takes ~16ns
//
// Timing side channel:
//   Attacker measures response time → knows how many chars matched
//   → Extract secret character by character
//   → O(N × alphabet_size) instead of O(2^N) brute force
//
// crypto.timingSafeEqual():
//   XOR all bytes, return false if any non-zero
//   ALWAYS takes same time regardless of where mismatch is
//   → Timing channel closed
//
// Rule: dùng timingSafeEqual() bất cứ khi nào so sánh:
//   Passwords, HMACs, API keys, session tokens, combined_id

## II.C — BÍ KÍP TESTING (MỚI HOÀN TOÀN)

### Trick 21: Property-Based Testing — Tìm bug mà bạn không biết

// Unit test: "với input X, expect output Y" → test KNOWN cases
// Property test: "với MỌI input, property P phải đúng" → test UNKNOWN cases
//
// Properties quan trọng nhất:
//
// 1. ROUNDTRIP: encode(decode(x)) === x
//    compress(decompress(data)) === data
//    hex(unhex(h)) === h
//
// 2. INVARIANT: ∀x: f(x) thỏa mãn constraint
//    ∀image: dominantOrientation ∈ [0, π)
//    ∀inputs: hammingDistance(h, h) === 0
//    ∀stones: |surfaceHash| === 16
//
// 3. MONOTONICITY: x < y → f(x) ≤ f(y)
//    cohMinTrace↑ → validCellFraction↓
//    sigma↑ → noise_coherence↓ (NOT true! lesson learned)
//
// 4. COMMUTATIVITY: f(a, b) = f(b, a)
//    hammingDistance(a, b) === hammingDistance(b, a) ✓
//
// 5. IDEMPOTENCY: f(f(x)) = f(x)
//    normalize(normalize(θ)) === normalize(θ) ✓
//
// Implementation trong Jest:
for (let trial = 0; trial < 1000; trial++) {
    const randomAngle = Math.random() * Math.PI;
    const result = processAngle(randomAngle);
    expect(result).toBeGreaterThanOrEqual(0);
    expect(result).toBeLessThan(Math.PI);
}

### Trick 22: Mutation Testing — Đo chất lượng test suite

// Code coverage 100% ≠ test suite tốt
// Mutation testing: tự động thay đổi code → test suite phải FAIL
//
// Mutations:
//   a + b → a - b    (arithmetic)
//   a > b → a >= b   (boundary)
//   return true → return false (boolean)
//   arr[i] → arr[i-1] (off-by-one)
//   "SHA256" → "MD5" (string)
//
// Nếu test vẫn PASS sau mutation → test KHÔNG verify behavior đó
// Mutation score = (killed mutations) / (total mutations)
// Target: > 80%
//
// Tool: Stryker Mutator cho JavaScript/TypeScript
// npx stryker run

### Trick 23: Golden Master Testing — Verify complex output

// Bài: output quá phức tạp để specify manually
// Solution: chạy implementation "tốt nhất hiện tại" → lưu output
// → So sánh mọi lần chạy với "golden master"
//
// Use case cho DeltaEngine:
//   surfaceHash của 100 real diamond images → store as golden master
//   Mỗi lần thay đổi algorithm → re-run → nếu hash thay đổi: FAIL
//   → Prevents silent regression
//
// ⚠️ WARNING: Golden master test là TEST REGRESSION, không phải CORRECTNESS
//   Nếu golden master sai → test sai theo
//   Dùng kết hợp với property tests, không thay thế

### Trick 24: Test Double Hierarchy — Đúng loại cho đúng tình huống

// STUB: returns fixed value (simplest)
//   const stubPool = { borrow: () => new Float32Array(100) }
//   Dùng khi: không care about interactions
//
// MOCK: verifies interactions
//   const mockPool = { borrow: jest.fn(), release: jest.fn() }
//   expect(mockPool.release).toHaveBeenCalledTimes(1)
//   Dùng khi: muốn verify borrow/release balance
//
// FAKE: working implementation (simpler than real)
//   class FakePool { /* full working logic */ }
//   Dùng khi: integration tests cần real behavior nhưng không cần production pool
//
// SPY: wraps real implementation, records calls
//   const spy = jest.spyOn(pool, 'borrow')
//   Dùng khi: muốn verify behavior của real implementation
//
// Rule of thumb:
//   Unit test → Stub/Mock
//   Integration test → Fake
//   E2E test → Real implementation

# ════════════════════════════════════════════════════════════════════
# PHẦN III — QUY TẮC CODE (NÂNG CẤP v2)
# ════════════════════════════════════════════════════════════════════

## III.1 — ERROR HANDLING HIERARCHY (MỚI)

// Có 4 loại error, xử lý khác nhau hoàn toàn:

// TYPE 1: PROGRAMMING ERROR (bug) → throw Error, crash fast
//   Precondition violation, invariant broken, impossible state
//   if (width <= 0) throw new Error('[BUG] width must be > 0');
//   → Không catch. Crash to surface bug.

// TYPE 2: VALIDATION ERROR (user/caller mistake) → return Result type
//   Bad input từ API, config sai, file format sai
//   type Result<T> = { ok: true; value: T } | { ok: false; error: string }
//   → Caller xử lý gracefully

// TYPE 3: RECOVERABLE RUNTIME ERROR → try/catch + fallback
//   Network timeout, file lock, transient failure
//   try { return await fetch(url) } catch { return cachedValue }

// TYPE 4: FATAL SYSTEM ERROR → log + process.exit(1)
//   Pool allocation exceeds RAM limit, DB connection lost permanently
//   → Không thể recover. Exit clean.

// Anti-pattern: catch tất cả, swallow errors silently
try {
    pool.release(name, buf);
} catch {
    // ❌ SILENT FAILURE — buf leaked, pool corrupted, no trace
}

// Pattern đúng:
try {
    pool.release(name, buf);
} catch (err) {
    // Log với context đầy đủ, re-throw
    console.error(`[POOL_RELEASE_FAILED] slot=${name}`, err);
    throw err;  // ← propagate, không swallow
}

## III.2 — NAMING v2 — PRECISION OVER BREVITY

// Bad naming là nợ kỹ thuật vô hình nhất.
// Mỗi tên tệ = 5 giây confusion mỗi lần đọc × 1000 lần đọc = 83 phút wasted

// FUNCTION NAMES — Verb + Noun + Context:
buildSpectralHash(log)           // ✅ build (action), spectral (domain), hash (output)
computeStructureTensor(img,cfg)  // ✅ compute (math), structure tensor (algorithm)
extractTopology(field,...)       // ✅ extract (transformation), topology (output type)
validateInstrumentLog(log)       // ✅ validate (action), InstrumentLog (type)

process(data)      // ❌ process gì? output gì?
handle(e)          // ❌ handle kiểu gì?
get(x)             // ❌ get từ đâu? get cái gì?
run()              // ❌ run cái gì?

// VARIABLE NAMES — Noun + Qualifier + Unit (khi cần):
const sigmaDerivativePixels   // ✅ type + role + unit
const cohThreshold            // ✅ coh (abbreviation rõ) + threshold (role)
const strokeEndpointCount     // ✅ noun phrase rõ ràng
const dominantOrientationRad  // ✅ có unit suffix → không confuse với degree

const s = 0.7     // ❌ s là gì?
const sigma       // ⚠️  sigma nào? derivative hay integration?
const thresh      // ❌ abbreviation không cần thiết
const cnt         // ❌

// BOOLEAN NAMES — Trạng thái rõ ràng:
const isEngineBooted     // ✅
const hasLowTexture      // ✅
const shouldWarnOperator // ✅
const needsCalibration   // ✅

const booted   // ❌ adjective hay past tense?
const lowTex   // ❌ abbreviation
const warn     // ❌ verb hay noun?

## III.3 — COMMENT PHILOSOPHY v2

// Comment tốt nhất: không cần comment (code tự giải thích)
// Comment tệ nhất: comment sai (mislead người đọc)
// Comment cần viết: WHY, TRAP, TRADE-OFF

// WHY — Giải thích quyết định không obvious:
// ✅ WHY '\x00' thay vì '|': hex strings không chứa null byte,
//    nhưng labId có thể chứa '|' → '\x00' là zero-ambiguity separator.

// TRAP — Bẫy mà người sau có thể vấp:
// ⚠️ TRAP: cohMinTrace và cohThreshold không comparable về đơn vị.
//    cohMinTrace: raw trace value (λ₁+λ₂), không bị cap ở [0,1].
//    cohThreshold: normalized ratio ∈ [0,1].
//    Đừng add rule "cohMinTrace < cohThreshold" — sai về semantic.

// TRADE-OFF — Quyết định có cost:
// ✅ TRADE-OFF: dùng SHA256 per-element trong projection matrix init.
//    Cost: ~5s init time với 64×128 = 8192 elements.
//    Benefit: deterministic Gaussian, reproducible across sessions (A3.1).
//    Alternative (Math.random): faster init, but non-deterministic → rejected.

// ESTIMATE — Giá trị chưa validated:
// ⚠️ ESTIMATE: sigmaIntegration = 2.0. Validated trên synthetic textures.
//    Pending: real diamond surface images at 100× microscope.
//    Reference: polish marks ≈ 5-20px wide → σ = 2.0px = ~1 mark width.
//    empiricalStatus: 'MOCK-VALIDATED' until GAP-03 closed.

## III.4 — FUNCTION SIZE DISCIPLINE v2

// v1: ≤ 60 dòng
// v2: Hierarchy theo complexity:

// LEVEL 1 (leaf): 5-15 dòng
//   normalizeWavelength(), findPeakNear(), hammingDistance64()
//   Một việc duy nhất, không side effect

// LEVEL 2 (algorithm): 15-40 dòng
//   computeSimHash64(), buildSpectralHash(), validateDomainConfig()
//   Có sub-steps rõ ràng, tách bằng blank line + comment

// LEVEL 3 (orchestrator): 20-60 dòng
//   extractTopology(), computeStructureTensor(), process()
//   Gọi level 1 và 2, quản lý resource (pool borrow/release)

// LEVEL 4 (facade): 5-20 dòng
//   enrollDiamond(), canDeployCommercially()
//   Gọi level 3, không có logic riêng

// Nếu function vượt limit của level → split:
//   Private helper function (underscore prefix hoặc module-private)
//   Không phải split vì "principle" mà vì readability

# ════════════════════════════════════════════════════════════════════
# PHẦN IV — QUY TRÌNH REVIEW CODE (MỚI HOÀN TOÀN)
# ════════════════════════════════════════════════════════════════════

## IV.1 — SELF-REVIEW CHECKLIST v2 (30 điểm)

Trước khi commit BẤT KỲ file nào:

CORRECTNESS (10 điểm — fail 1 = reject):
  □ C1: Mọi invariant đã được verify bằng assert hoặc test
  □ C2: Mọi edge case (empty, 1 element, max, negative) đã test
  □ C3: Không có silent failure path (lỗi bị swallow)
  □ C4: Pool borrow/release balanced ở MỌI exit path (kể cả exception)
  □ C5: Không có NaN/Infinity trong output khi input hợp lệ
  □ C6: Circular mean dùng double-angle, không naive mean
  □ C7: HMAC-SHA256 cho combined_id, không XOR, không simple hash
  □ C8: Separator là '\x00', không phải '|' hay '_'
  □ C9: timingSafeEqual cho mọi security comparison
  □ C10: Không có 'new Float32Array' trong hot-path function

ARCHITECTURE (10 điểm — fail 2 = reject):
  □ A1: Dependency arrow đúng chiều (không circular, không skip layer)
  □ A2: Không import diamond/wood/paper vào pipeline modules
  □ A3: DecisionEngine không import từ pipeline (Điều 3)
  □ A4: FeatureBundle chứa raw numbers, không có labels như 'HPHT likely'
  □ A5: tsc --strict --noEmit = 0 errors với TẤT CẢ files liên quan
  □ A6: Mọi exported function có JSDoc với @param, @returns, @throws
  □ A7: Constants dùng P.XXX, không inline magic numbers
  □ A8: Domain strings là snake_case lowercase
  □ A9: Không có 'any' type trong production code
  □ A10: Object.freeze trên tất cả config exports

SECURITY (5 điểm — fail 1 = reject):
  □ S1: stoneSalt từ randomBytes(32), không Math.random()
  □ S2: Không log stoneSalt, combined_id, operator PII
  □ S3: validateInstrumentLog() gọi trước khi process spectral data
  □ S4: GR1@741nm KHÔNG classify là 'HPHT synthetic' (HR-8)
  □ S5: LN₂ 77K là MANDATORY trong decision flow, không 'recommended'

PERFORMANCE (5 điểm — fail 2 = reject):
  □ P1: Không có 'new TypedArray' trong hot-path
  □ P2: Không có .forEach, for...of trong inner loops
  □ P3: Array length hoisted ra khỏi loop condition
  □ P4: Math.sqrt/pow chỉ ở nơi cần thiết, không trong inner loops
  □ P5: Projection matrix là IIFE — tính 1 lần, không tính lại

## IV.2 — BUG POSTMORTEM TEMPLATE (MỚI)

Sau mỗi bug phát hiện trong testing, điền template này:

BUG ID: [unique identifier]
DISCOVERED AT: [Gate number, file, line]
SYMPTOM: [Observable behavior]
ROOT CAUSE: [Mathematical/architectural/logical explanation]
SILENT FAILURE: [Y/N — nếu Y: tại sao không có error?]
BUG LIBRARY CATEGORY: [CRYPTO/SPEC/HASH/CONST/NUM/ARCH]
FIX: [Specific code change]
PREVENTION: [Test case added to prevent regression]
LESSON: [1 sentence về điều học được]

Ví dụ thực chiến từ DeltaEngine v14:
BUG ID: BUG-LCG-ANISO
SYMPTOM: seed=42 và seed=99 → cùng surfaceHash (Hamming = 0)
ROOT CAUSE: LCG row-scan traversal tạo horizontal autocorrelation
  → Sobel Gx >> Gy systematically → Structure tensor anisotropic
  → Coherence cao, orient = 0° cho cả hai seeds
SILENT FAILURE: Y — không có exception, hash là valid 16-char hex
BUG LIBRARY CATEGORY: NUM (numerical artifact from test data)
FIX: Thay LCG bằng sfc32 (PractRand BigCrush ✓)
PREVENTION: TC-SPH64-04 verify Hamming(seed_A, seed_B) > 0
LESSON: "Test data quality ảnh hưởng đến kết luận về engine quality.
         Bad test data → false confidence → production failure."

# ════════════════════════════════════════════════════════════════════
# PHẦN V — MENTAL MODELS (MỚI HOÀN TOÀN)
# ════════════════════════════════════════════════════════════════════

## V.1 — 10 MENTAL MODELS CỦA NGƯỜI VIẾT CODE TINH HOA

### Model 1: INVARIANT THINKING
  "Cái gì phải đúng TRƯỚC, TRONG, và SAU function?"
  → Viết invariants trước khi viết code
  → Test invariants, không chỉ test outputs

### Model 2: OWNERSHIP THINKING
  "Ai sở hữu memory/resource này?"
  → Pool: pool owns memory, caller borrows
  → Không bao giờ ambiguous về ownership → undefined behavior
  → DeltaEngine: orient_field owned by caller, released by caller (không phải module03)

### Model 3: FAILURE MODE THINKING
  "Cái gì có thể sai mà không có exception?"
  → Silent failures là worst failures
  → LCG noise → coherence = 1.0: không throw, không warn, sai về physics
  → Design để failures LOUD

### Model 4: BOUNDARY THINKING
  "Điều gì xảy ra ở biên của input space?"
  → Empty array, single element, maximum size
  → All-zero, all-max, alternating
  → Exact threshold values (cohThreshold = 0.40, giá trị exactly 0.40)

### Model 5: EVOLUTION THINKING
  "Code này sẽ thay đổi thế nào trong 6 tháng?"
  → DomainConfig: thêm domain mới phải trivial (không sửa pipeline)
  → Decision layer: thêm evidence type mới phải trivial (collect-all pattern)
  → Đặt extension points ở đúng chỗ từ đầu

### Model 6: TRUST LEVEL THINKING
  "Code này trust caller ở mức độ nào?"
  → Public API: trust nobody → validate everything
  → Internal helpers: trust caller → assert only
  → Private: trust fully → no check

### Model 7: PERFORMANCE ENVELOPE THINKING
  "Với input size bao nhiêu thì code này fail?"
  → 512×512 = 262144 pixels: benchmark ở size này
  → 4096×4096 = 16M pixels: có cần support không?
  → Scale bao nhiêu trước khi redesign?

### Model 8: ABSTRACTION LEVEL THINKING
  "Code này operate ở abstraction level nào?"
  → module03: pixel-level (Float32Array, indices)
  → fingerprinter: image-level (ImageBuffer → FeatureBundle)
  → decision: domain-level (FeatureBundle → 'natural'/'synthetic')
  → Không mix levels trong một function

### Model 9: COST OF CHANGE THINKING
  "Nếu requirement thay đổi, tôi phải sửa bao nhiêu files?"
  → 1 file: good design
  → 3-5 files: acceptable
  → > 10 files: architecture problem → redesign
  → DeltaEngine lesson: HASH_VERSION 'SPH64v1' → 'SH64v1': 1 file (constants.ts)

### Model 10: SECOND READER THINKING
  "Người đọc code này không có context của tôi. Họ sẽ hiểu gì?"
  → Viết cho người mới bắt đầu đọc codebase
  → Không assume implicit knowledge
  → Comment TRAP và WHY, không comment WHAT

# ════════════════════════════════════════════════════════════════════
# PHẦN VI — FINAL DECLARATION v2
# ════════════════════════════════════════════════════════════════════

Code tinh hoa không phải là code thông minh nhất.
Code tinh hoa là code mà 3 năm sau, chính mày đọc lại
và thốt lên "À, đúng rồi, không thể khác được."

Dấu hiệu của người đạt đến DNA_ELITE_CODER:
  → Bug report của họ bao gồm cả root cause và prevention
  → Code của họ khiến reviewer không có comment
  → Test suite của họ tìm bug trước khi QA tìm
  → Architecture của họ survive qua 3 vòng requirement change
  → Documentation của họ làm cho onboarding từ 1 tuần → 1 ngày

Và quan trọng nhất:
  → Họ biết khi nào KHÔNG cần optimize
  → Họ biết khi nào cần redesign thay vì patch
  → Họ biết khi nào phải nói "tôi không biết — cần research thêm"

Knuth: "Premature optimization is the root of all evil."
Dijkstra: "Testing shows the presence of bugs, not their absence."
Pike:    "Data structures, not algorithms, are central to programming."
Torvalds: "Talk is cheap. Show me the code."
Và từ DeltaEngine v14:
  "Silent failure là kẻ thù nguy hiểm nhất.
   Mọi failure đều phải LOUD."
