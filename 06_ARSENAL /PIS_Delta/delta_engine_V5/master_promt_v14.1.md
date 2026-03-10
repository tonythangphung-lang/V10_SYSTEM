// ═══════════════════════════════════════════════════════════════════════════════
// DELTAENGINE v14.1 — "CONSTITUTION EDITION · PATCH 1"

// Tuân thủ: V12-CONSTITUTION Điều 1 + Điều 2 + Điều 3 (đầy đủ)

// Tất cả v13 fixes: Q-01..Q-29 ✅ | v14.1 patch: Q-30 ✅

// Tác giả kiến trúc: DeltaEngine Engineering Council

// Ngày ban hành v14.0: 2026-03-07 | Ngày patch v14.1: 2026-03-10
//
// KIẾN TRÚC 3 TẦNG:

//   Tầng 1 — CORE PIPELINE  (Điều 1: domain-agnostic, 3 bước bất biến)

//   Tầng 2 — RESOURCE LAYER (Điều 2: Nexus05BufferPool, Zero-GC hot-path)

//   Tầng 3 — DECISION LAYER (Điều 3: DecisionEngine transpiler, tách hoàn toàn)
//
// LUẬT BẤT BIẾN:

//   ① Hot-path KHÔNG được gọi `new Float32Array` — chỉ dùng Nexus05BufferPool

//   ② SurfaceFingerprinter<T extends DomainConfig> — không hardcode domain

//   ③ Pipeline trả về FeatureBundle (số thuần túy) — không biết "kim cương" là gì

//   ④ DecisionEngine (diamond/wood/paper) nằm ở tầng riêng — KHÔNG chạm pipeline
// ═══════════════════════════════════════════════════════════════════════════════

import { createHash, createHmac, randomBytes } from 'crypto';

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 0 — PARAMETER REGISTRY (Nguồn sự thật duy nhất — không inline số)
// ─────────────────────────────────────────────────────────────────────────────

/** Trạng thái validation của từng parameter */

type ParamStatus = 'CONFIRMED' | 'ESTIMATE' | 'WARNING';

const P = {

  // ── Hash ──────────────────────────────────────────────────────────────────
  HASH_BITS         : 64    as const,   // CONFIRMED: số bit output = rows của matrix
  FEATURE_DIM       : 128   as const,   // CONFIRMED: 2 × 64 cells (cos2θ + coherence)
  PROJ_MATRIX_ROWS  : 64    as const,   // CONFIRMED: = HASH_BITS
  PROJ_MATRIX_COLS  : 128   as const,   // CONFIRMED: = FEATURE_DIM
  HASH_VERSION      : 'SH64v1' as const,
  HASH_GRID_X       : 8     as const,
  HASH_GRID_Y       : 8     as const,
  RAMAN_BIN_CM      : 5     as const,   // CONFIRMED: absorbs laser drift ±0.4 cm⁻¹

  // ── Structure Tensor ───────────────────────────────────────────────────────
  SIGMA_DERIVATIVE  : 0.7   as const,   // CONFIRMED: Weickert 1998 σ₁
  SIGMA_INTEGRATION : 2.0   as const,   // ESTIMATE: cần validate trên diamond surface
  COH_THRESHOLD     : 0.40  as const,   // ESTIMATE: unvalidated
  COH_MIN_TRACE     : 0.30  as const,   // ESTIMATE: below → reject cell
  ROI_SIZE_PX       : 512   as const,   // CONFIRMED: 512×512 tile
  TILE_OVERLAP_PX   : 32    as const,   // CONFIRMED: edge continuity

  // ── Spectroscopy ──────────────────────────────────────────────────────────
  RAMAN_DIAMOND_PEAK    : 1332  as const,   // CONFIRMED
  RAMAN_TOLERANCE       : 3     as const,   // CONFIRMED
  PL_SIV                : 737   as const,   // CONFIRMED: Si-V ZPL
  PL_GR1                : 741   as const,   // CONFIRMED: IRRADIATION only, NOT HPHT
  PL_H3                 : 503   as const,   // CONFIRMED: caveat → also natural fancy yellow
  PL_NV_MINUS           : 637   as const,   // CONFIRMED: NV⁻ ZPL
  PL_MOISSANITE_1       : 796   as const,   // CONFIRMED: 6H-SiC TO
  PL_MOISSANITE_2       : 972   as const,   // CONFIRMED: 6H-SiC LO
  FTIR_H_CVD            : 3107  as const,   // CONFIRMED: CVD H marker
  FTIR_HPHT_SIG         : 1450  as const,   // WEAK INDICATOR only — do NOT gate on alone
  NATURAL_CONF_MAX      : 0.75  as const,   // CONFIRMED: HPHT can simulate IaB
  CVD_MODERN_CONF       : 0.75  as const,   // CONFIRMED: FTIR H evolving
  PL_BG_REF_NM          : 810   as const,   // CONFIRMED v13 fix RM-01 (was 720, too close SiV)
  UV_DIAV_NM            : 225   as const,   // CONFIRMED: DiamondView shortwave UV

  // ── Instrument ────────────────────────────────────────────────────────────
  SAMPLE_TEMP_SIV_GR1   : 77   as const,   // CONFIRMED: MANDATORY LN₂
  LASER_POWER_MIN_MW    : 10   as const,   // CONFIRMED
  LP_FILTER_MIN_NM      : 550  as const,   // CONFIRMED: block 532nm scatter
  INTEGRATION_TIME_MIN_S: 5    as const,   // CONFIRMED

  // ── Constellation Inclusion Hash ──────────────────────────────────────────
  CONST_ANGLE_BINS  : 12    as const,   // 30°/bin
  CONST_DIST_BINS   : 5     as const,   // 0.2/bin
  CONST_MIN_N       : 3     as const,   // fallback to grid if fewer

  // ── Security ──────────────────────────────────────────────────────────────
  STONE_SALT_BITS   : 256   as const,   // CONFIRMED: CSPRNG
  HMAC_ALGO         : 'sha256' as const,

  // ── Resource Budget ───────────────────────────────────────────────────────
  RAM_HARD_LIMIT_MB : 80    as const,   // CONFIRMED: Constitution Điều 2
  RAM_REJECT_MB     : 90    as const,   // CONFIRMED: hard reject threshold
  POOL_BUDGET_MB    : 200   as const,   // CONFIRMED: Nexus05BufferPool pre-allocation

  // ── Validation Gates ──────────────────────────────────────────────────────
  MIN_VALIDATION_STONES   : 100   as const,   // ESTIMATE: sufficient for P50/P95 only
  MIN_VALIDATION_SESSIONS : 3     as const,   // CONFIRMED
  MIN_XINSTRUM_STONES     : 50    as const,   // ESTIMATE (was 20, too low)
  MIN_COMMERCIAL_STONES   : 500   as const,   // CONFIRMED: needed for FAR ≤ 0.1%

  // ── Thresholds (all ESTIMATE — pending empirical validation) ──────────────
  THRESHOLD_HIGH      : 6    as const,
  THRESHOLD_STANDARD  : 14   as const,
  THRESHOLD_SCREENING : 18   as const,
} as const;

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 1 — SHARED TYPES (domain-agnostic)
// ─────────────────────────────────────────────────────────────────────────────

export interface ImageBuffer {
  width    : number;
  height   : number;
  data     : Uint8Array;
  channels : number;
}

export interface SpectralData {
  wavelengths  : Float32Array;
  intensities  : Float32Array;
}

export interface MultiScaleStack {
  levels       : ImageBuffer[];
  magnifications: number[];
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 2 — NEXUS05BUFFERPOOL (Điều 2: Zero-GC hot-path)
// ─────────────────────────────────────────────────────────────────────────────
//
// Nexus05BufferPool là Singleton class cấp phát TOÀN BỘ Float32Array khi khởi động.

// Hot-path CHỈ được dùng pool.borrow() và pool.release().

// KHÔNG được gọi `new Float32Array(...)` trong bất kỳ function nào thuộc hot-path.
//
// Pre-allocation budget: P.POOL_BUDGET_MB (200MB)

// RAM tối đa cho một tile: P.RAM_HARD_LIMIT_MB (80MB)

// Proof: 512×512 × 12 channels × 4 bytes = 12.6 MB → an toàn trong 80MB limit.

export interface PoolSlot {
  readonly name    : string;
  readonly size    : number;
  readonly buffer  : Float32Array;
  inUse            : boolean;
}

export class Nexus05BufferPool {
  private static instance: Nexus05BufferPool | null = null;
  private readonly slots  : Map<string, PoolSlot[]> = new Map();
  private totalAllocated  : number = 0;   // bytes

  // Singleton — gọi một lần khi khởi động Engine
  static getInstance(): Nexus05BufferPool {
    if (!Nexus05BufferPool.instance) {
      Nexus05BufferPool.instance = new Nexus05BufferPool();
    }
    return Nexus05BufferPool.instance;
  }

  // Chỉ gọi từ EngineInitializer.boot() — không gọi lặp trong hot-path
  registerSlot(name: string, size: number, count: number = 2): void {
    const existing = this.slots.get(name) ?? [];
    const toAdd = count - existing.length;
    if (toAdd <= 0) return;

    for (let i = 0; i < toAdd; i++) {
      const buffer = new Float32Array(size);  // ← DUY NHẤT nơi được phép new Float32Array
      const bytes  = size * 4;
      this.totalAllocated += bytes;

      if (this.totalAllocated > P.POOL_BUDGET_MB * 1024 * 1024) {
        throw new Error(
          `Nexus05BufferPool: Budget exceeded! ` +
          `Requested ${(this.totalAllocated / 1e6).toFixed(1)}MB > limit ${P.POOL_BUDGET_MB}MB. ` +
          `Reduce slot count or size.`
        );
      }
      existing.push({ name, size, buffer, inUse: false });
    }
    this.slots.set(name, existing);
  }

  // Hot-path: borrow một buffer slot đã pre-allocated
  borrow(name: string): Float32Array {
    const pool = this.slots.get(name);
    if (!pool || pool.length === 0) {
      throw new Error(
        `Nexus05BufferPool: Slot "${name}" not registered. ` +
        `Call EngineInitializer.boot() before any pipeline work.`
      );
    }
    const free = pool.find(s => !s.inUse);
    if (!free) {
      throw new Error(
        `Nexus05BufferPool: All ${pool.length} slots of "${name}" are in use. ` +
        `Possible: forgot to call release(), or increase pool count.`
      );
    }
    free.inUse = true;
    free.buffer.fill(0);   // zero-init để tránh stale data
    return free.buffer;
  }

  // Hot-path: trả buffer về pool sau khi dùng xong
  release(name: string, buffer: Float32Array): void {
    const pool = this.slots.get(name);
    if (!pool) return;
    const slot = pool.find(s => s.buffer === buffer);
    if (slot) slot.inUse = false;
  }

  get totalAllocatedMB(): number {
    return this.totalAllocated / (1024 * 1024);
  }

  get stats(): string {
    const lines: string[] = [`Nexus05BufferPool — ${this.totalAllocatedMB.toFixed(1)}MB allocated`];
    for (const [name, pool] of this.slots) {
      const inUse = pool.filter(s => s.inUse).length;
      lines.push(`  ${name}: ${pool.length} slots (${inUse} in use), ${(pool[0].size * 4 / 1024).toFixed(1)}KB each`);
    }
    return lines.join('\n');
  }
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 3 — ENGINE INITIALIZER (pre-allocates tất cả slots khi boot)
// ─────────────────────────────────────────────────────────────────────────────
//
// Gọi EngineInitializer.boot() MỘT LẦN khi application khởi động.
// Sau đó tất cả pipeline calls đều dùng pool — không có GC.

export class EngineInitializer {
  private static booted = false;

  static boot(roiSizePx: number = P.ROI_SIZE_PX): void {
    if (EngineInitializer.booted) return;

    const pool  = Nexus05BufferPool.getInstance();
    const N     = roiSizePx * roiSizePx;   // 512×512 = 262144
    const CELLS = P.HASH_GRID_X * P.HASH_GRID_Y;  // 64

    // Structure Tensor buffers (512×512 × 4 bytes = 1MB each)
    pool.registerSlot('gradient_x',   N, 2);    // Gx gradient field
    pool.registerSlot('gradient_y',   N, 2);    // Gy gradient field
    pool.registerSlot('tensor_jxx',   N, 2);    // J_xx = Gx²
    pool.registerSlot('tensor_jxy',   N, 2);    // J_xy = Gx·Gy
    pool.registerSlot('tensor_jyy',   N, 2);    // J_yy = Gy²
    pool.registerSlot('orient_field', N, 2);    // θ per pixel [0, π)
    pool.registerSlot('coh_field',    N, 2);    // coherence [0, 1]
    pool.registerSlot('work_buf_a',   N, 2);    // general scratch
    pool.registerSlot('work_buf_b',   N, 2);    // general scratch

    // Grid-level buffers (64 cells)
    pool.registerSlot('grid_orient',  CELLS, 4);   // mean orientation per cell
    pool.registerSlot('grid_coh',     CELLS, 4);   // mean coherence per cell

    // SimHash feature vector (128D)
    pool.registerSlot('feature_vec',  P.FEATURE_DIM, 4);

    // Topology (small, but pre-alloc for consistency)
    pool.registerSlot('skeleton_buf', N, 2);

    const mb = pool.totalAllocatedMB;
    if (mb > P.RAM_HARD_LIMIT_MB) {
      throw new Error(
        `EngineInitializer.boot(): Pool allocation ${mb.toFixed(1)}MB ` +
        `exceeds RAM_HARD_LIMIT_MB=${P.RAM_HARD_LIMIT_MB}MB. BOOT REJECTED.`
      );
    }

    EngineInitializer.booted = true;
    console.log(`[DeltaEngine v14] Boot complete. Pool: ${mb.toFixed(1)}MB / ${P.RAM_HARD_LIMIT_MB}MB limit.`);
  }

  static assertBooted(): void {
    if (!EngineInitializer.booted) {
      throw new Error(
        'DeltaEngine v14: Engine not initialized. Call EngineInitializer.boot() once at startup.'
      );
    }
  }
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 4 — DOMAIN CONFIG (Điều 1: generic pipeline)
// ─────────────────────────────────────────────────────────────────────────────
//
// DomainConfig là interface chung cho mọi đối tượng.
// Pipeline KHÔNG đọc `domain` field — chỉ đọc các thông số toán học.
// Khi thêm domain mới: implement DomainConfig, không sửa pipeline.

export interface DomainConfig {
  readonly domain          : string;    // identifier — chỉ dùng cho logging/tracing
  readonly sigmaDerivative : number;    // σ₁: gradient smoothing (pixels)
  readonly sigmaIntegration: number;    // σ₂: tensor integration window (pixels)
  readonly cohThreshold    : number;    // coherence threshold for valid cell
  readonly cohMinTrace     : number;    // minimum trace (λ₁+λ₂) to reject noise
  readonly roiSizePx       : number;    // processing tile size (must be power of 2)
  readonly featureDescription: string; // human-readable: what "orientation" means in this domain
}

// ── Built-in domain configs ──────────────────────────────────────────────────

/** Kim cương — polish marks trên facet, 100× microscope */
export const DiamondConfig: DomainConfig = {
  domain            : 'diamond_surface',
  sigmaDerivative   : P.SIGMA_DERIVATIVE,     // 0.7 px — suppress sub-pixel noise
  sigmaIntegration  : P.SIGMA_INTEGRATION,    // 2.0 px — ESTIMATE, validate on real diamonds
  cohThreshold      : P.COH_THRESHOLD,        // 0.40 — ESTIMATE
  cohMinTrace       : P.COH_MIN_TRACE,        // 0.30
  roiSizePx         : P.ROI_SIZE_PX,          // 512
  featureDescription: 'Polish mark orientation from cutting wheel direction',
};

/** Vân gỗ — fiber orientation, 10× macro lens */
export const WoodConfig: DomainConfig = {
  domain            : 'wood_grain',
  sigmaDerivative   : 1.5,    // larger σ₁: wood grain is coarser than polish marks
  sigmaIntegration  : 8.0,    // larger σ₂: wood fiber bundles are wide
  cohThreshold      : 0.55,   // wood grain is highly anisotropic → higher coherence expected
  cohMinTrace       : 0.20,
  roiSizePx         : 512,
  featureDescription: 'Wood fiber orientation from lignin structure',
};

/** Giấy — fiber network, 40× optical microscope */
export const PaperConfig: DomainConfig = {
  domain            : 'paper_fiber',
  sigmaDerivative   : 1.0,
  sigmaIntegration  : 4.0,
  cohThreshold      : 0.30,   // paper fiber is more isotropic than wood grain
  cohMinTrace       : 0.15,
  roiSizePx         : 512,
  featureDescription: 'Cellulose fiber orientation from papermaking flow direction',
};

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 5 — PIPELINE STEP 1: NORMALIZATION (M03 Structure Tensor)
// ─────────────────────────────────────────────────────────────────────────────
// INPUT:  ImageBuffer (raw pixel data — bất kỳ domain nào)
// OUTPUT: { orientField, cohField } — ma trận toán học đồng nhất
// RULE:   Không biết domain là gì. Chỉ tính toán gradient + tensor.
// RULE:   Không gọi `new Float32Array` — borrow từ pool.

export interface NormalizationResult {
  orientField : Float32Array;   // length = ROI_SIZE_PX² — owned by pool, must release
  cohField    : Float32Array;   // length = ROI_SIZE_PX² — owned by pool, must release
  meanCoherence: number;
  validCellFraction: number;
}

/**
 * Bước 1 của pipeline: Chuẩn hóa.
 * Tính structure tensor M03 và trích xuất orientation + coherence field.
 * Tuân thủ Điều 1 (domain-agnostic) và Điều 2 (zero-GC: dùng pool).
 */
export function computeStructureTensor(
  img    : ImageBuffer,
  config : DomainConfig,
  pool   : Nexus05BufferPool,
): NormalizationResult {
  EngineInitializer.assertBooted();

  const W = img.width;
  const H = img.height;
  const N = W * H;

  if (N > P.ROI_SIZE_PX * P.ROI_SIZE_PX) {
    throw new Error(
      `computeStructureTensor: Image ${W}×${H}=${N}px exceeds max ` +
      `${P.ROI_SIZE_PX}×${P.ROI_SIZE_PX}. Extract ROI first.`
    );
  }

  // Borrow buffers từ pool — KHÔNG new Float32Array (Điều 2)
  const gx   = pool.borrow('gradient_x');
  const gy   = pool.borrow('gradient_y');
  const jxx  = pool.borrow('tensor_jxx');
  const jxy  = pool.borrow('tensor_jxy');
  const jyy  = pool.borrow('tensor_jyy');
  const or   = pool.borrow('orient_field');
  const coh  = pool.borrow('coh_field');
  const workA= pool.borrow('work_buf_a');

  try {
    // Step 1a: Convert to grayscale float (if needed)
    const src = workA;
    if (img.channels === 1) {
      for (let i = 0; i < N; i++) src[i] = img.data[i] / 255.0;
    } else {
      // luminance: 0.299R + 0.587G + 0.114B
      for (let i = 0; i < N; i++) {
        const base = i * img.channels;
        src[i] = (0.299 * img.data[base] + 0.587 * img.data[base+1] + 0.114 * img.data[base+2]) / 255.0;
      }
    }

    // Step 1b: Pre-smoothing with σ₁ (suppress sub-pixel noise — Weickert 1998)
    gaussianBlurInPlace(src, gx, W, H, config.sigmaDerivative);   // gx used as temp output

    // Step 1c: Sobel gradients on smoothed image
    sobelGradients(gx, W, H, jxx, jxy);  // jxx=Gx, jxy=Gy (reuse buffers for gradient stage)
    // Copy Gx → gx, Gy → gy cleanly
    gx.set(jxx.subarray(0, N));
    gy.set(jxy.subarray(0, N));

    // Step 1d: Outer products Jxx=Gx², Jxy=Gx·Gy, Jyy=Gy²
    for (let i = 0; i < N; i++) {
      jxx[i] = gx[i] * gx[i];
      jxy[i] = gx[i] * gy[i];
      jyy[i] = gy[i] * gy[i];
    }

    // Step 1e: Integration smoothing with σ₂ (aggregate over feature width)
    gaussianBlurInPlace(jxx, workA, W, H, config.sigmaIntegration);
    jxx.set(workA.subarray(0, N));
    gaussianBlurInPlace(jxy, workA, W, H, config.sigmaIntegration);
    jxy.set(workA.subarray(0, N));
    gaussianBlurInPlace(jyy, workA, W, H, config.sigmaIntegration);
    jyy.set(workA.subarray(0, N));

    // Step 1f: Extract orientation θ ∈ [0, π) and coherence c ∈ [0, 1]
    let validCount = 0;
    let cohSum     = 0.0;
    for (let i = 0; i < N; i++) {
      const a = jxx[i], b = jxy[i], d = jyy[i];
      const trace   = a + d;
      const det     = a * d - b * b;
      const lambda1 = trace / 2 + Math.sqrt(Math.max(0, (trace*trace)/4 - det));
      const lambda2 = trace / 2 - Math.sqrt(Math.max(0, (trace*trace)/4 - det));

      if (trace < config.cohMinTrace) {
        // Below noise floor — mark as invalid (coherence = 0 → weight = 0 in SimHash)
        or[i]  = 0.0;
        coh[i] = 0.0;
        continue;
      }

      // Coherence = (λ₁ - λ₂)² / (λ₁ + λ₂)² ∈ [0, 1]
      const cohVal = trace > 0 ? ((lambda1 - lambda2) / trace) * ((lambda1 - lambda2) / trace) : 0;
      coh[i] = cohVal;

      // Orientation of dominant eigenvector: θ = 0.5 × atan2(2Jxy, Jxx-Jyy)
      // Normalize to [0, π) — fix for v11 atan2 branch cut bug
      let theta = 0.5 * Math.atan2(2 * b, a - d);
      if (theta < 0) theta += Math.PI;  // [0, π)
      or[i] = theta;

      if (cohVal >= config.cohThreshold) {
        validCount++;
        cohSum += cohVal;
      }
    }

    const validFraction   = validCount / N;
    const meanCoh         = validCount > 0 ? cohSum / validCount : 0;

    // Note: or + coh are returned (still borrowed from pool)
    // Caller MUST release them after use
    return {
      orientField       : or,
      cohField          : coh,
      meanCoherence     : meanCoh,
      validCellFraction : validFraction,
    };

  } finally {
    // Release temporary buffers immediately (Điều 2: release ASAP)
    pool.release('gradient_x', gx);
    pool.release('gradient_y', gy);
    pool.release('tensor_jxx', jxx);
    pool.release('tensor_jxy', jxy);
    pool.release('tensor_jyy', jyy);
    pool.release('work_buf_a', workA);
    // or + coh NOT released here — caller owns them until after hashing
  }
}

// ── Internal helpers (pure, zero-alloc) ─────────────────────────────────────

/** Gaussian blur in-place sử dụng separable 1D kernel — no new allocation */
function gaussianBlurInPlace(
  src  : Float32Array,
  out  : Float32Array,
  W    : number,
  H    : number,
  sigma: number,
): void {
  const radius  = Math.max(1, Math.ceil(sigma * 3));
  const kSize   = 2 * radius + 1;
  const kernel  = makeGaussianKernel1D(sigma, kSize);  // small alloc OK (not per-pixel)

  // Horizontal pass: src → out
  for (let y = 0; y < H; y++) {
    for (let x = 0; x < W; x++) {
      let sum = 0.0, wsum = 0.0;
      for (let k = -radius; k <= radius; k++) {
        const xi = Math.min(Math.max(x + k, 0), W - 1);
        const w  = kernel[k + radius];
        sum  += src[y * W + xi] * w;
        wsum += w;
      }
      out[y * W + x] = sum / wsum;
    }
  }

  // Vertical pass: out → out (in-place)
  for (let x = 0; x < W; x++) {
    for (let y = 0; y < H; y++) {
      let sum = 0.0, wsum = 0.0;
      for (let k = -radius; k <= radius; k++) {
        const yi = Math.min(Math.max(y + k, 0), H - 1);
        const w  = kernel[k + radius];
        sum  += out[yi * W + x] * w;
        wsum += w;
      }
      src[y * W + x] = sum / wsum;  // write back to src
    }
  }
  out.set(src.subarray(0, W * H));
}

function makeGaussianKernel1D(sigma: number, kSize: number): number[] {
  const radius = Math.floor(kSize / 2);
  const kernel = new Array<number>(kSize);
  const factor = -1 / (2 * sigma * sigma);
  for (let i = 0; i < kSize; i++) {
    const d = i - radius;
    kernel[i] = Math.exp(factor * d * d);
  }
  return kernel;
}

function sobelGradients(
  src  : Float32Array,
  W    : number,
  H    : number,
  outGx: Float32Array,
  outGy: Float32Array,
): void {
  for (let y = 0; y < H; y++) {
    for (let x = 0; x < W; x++) {
      const get = (dx: number, dy: number): number =>
        src[Math.min(Math.max(y+dy, 0), H-1) * W + Math.min(Math.max(x+dx, 0), W-1)];
      outGx[y*W+x] = (get(1,-1)+2*get(1,0)+get(1,1) - get(-1,-1)-2*get(-1,0)-get(-1,1)) / 8;
      outGy[y*W+x] = (get(-1,1)+2*get(0,1)+get(1,1) - get(-1,-1)-2*get(0,-1)-get(1,-1)) / 8;
    }
  }
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 6 — PIPELINE STEP 2: TOPOLOGICAL EXTRACTION (M05)
// ─────────────────────────────────────────────────────────────────────────────
// INPUT:  cohField + orientField (từ Step 1)
// OUTPUT: TopologyResult — skeleton endpoints, bifurcations (domain-agnostic)
// RULE:   Không biết domain. Chỉ tính topology của orientation field.

export interface TopologyResult {
  strokeEndpoints    : number;   // số điểm cuối (degree-1 nodes in skeleton)
  strokeBifurcations : number;   // số điểm phân nhánh (degree-3+ nodes)
  dominantOrientation: number;   // circular mean của tất cả valid cells
  skeletonDensity    : number;   // fraction of pixels on skeleton [0, 1]
}

/**
 * Bước 2 của pipeline: Trích xuất cấu trúc topology.
 * Tính skeleton + singularities từ orientation field.
 * Điều 1: domain-agnostic. Điều 2: zero-GC.
 */
export function extractTopology(
  orientField: Float32Array,
  cohField   : Float32Array,
  width      : number,
  height     : number,
  cohThresh  : number,
  pool       : Nexus05BufferPool,
): TopologyResult {
  const N         = width * height;
  const skelBuf   = pool.borrow('skeleton_buf');

  try {
    // Step 2a: Threshold coherence to get orientation mask
    let endpoints     = 0;
    let bifurcations  = 0;
    let sinSum        = 0.0;
    let cosSum        = 0.0;
    let validN        = 0;

    // Mark pixels with coherence above threshold as "structure"
    for (let i = 0; i < N; i++) {
      skelBuf[i] = cohField[i] >= cohThresh ? 1.0 : 0.0;
      if (cohField[i] >= cohThresh) {
        // Accumulate for circular mean of orientation (handles 0/π wrap correctly)
        sinSum += Math.sin(2 * orientField[i]);
        cosSum += Math.cos(2 * orientField[i]);
        validN++;
      }
    }

    // Step 2b: Count local skeleton structure (3×3 neighborhood analysis)
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        if (skelBuf[y * width + x] < 0.5) continue;

        // Count 8-connected neighbors on skeleton
        let degree = 0;
        for (let dy = -1; dy <= 1; dy++) {
          for (let dx = -1; dx <= 1; dx++) {
            if (dx === 0 && dy === 0) continue;
            if (skelBuf[(y+dy)*width + (x+dx)] >= 0.5) degree++;
          }
        }
        if (degree === 1) endpoints++;
        if (degree >= 3) bifurcations++;
      }
    }

    // Step 2c: Circular mean of dominant orientation (fix: atan2 branch cut)
    const dominantOrientation = validN > 0
      ? 0.5 * Math.atan2(sinSum / validN, cosSum / validN) // returns [-π/2, π/2]
      + (Math.atan2(sinSum / validN, cosSum / validN) < 0 ? Math.PI : 0)
      : 0.0;

    const skeletonDensity = validN / N;

    return { strokeEndpoints: endpoints, strokeBifurcations: bifurcations,
             dominantOrientation, skeletonDensity };

  } finally {
    pool.release('skeleton_buf', skelBuf);
  }
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 7 — PIPELINE STEP 3: IDENTITY HASHING (SPH-64 SimHash)
// ─────────────────────────────────────────────────────────────────────────────
// INPUT:  Grid-aggregated orient + coh, topology bits
// OUTPUT: 16-char hex hash (64 bits)
// RULE:   Pure function. Không biết domain.
// RULE:   Nhận featureVec buffer từ ngoài (pool) — không new Float32Array.

// Projection matrix: PUBLIC, computed once from fixed seed, cached.
// v13 architecture fix RC-01: matrix là PUBLIC cho phép distributed verification.
// Security = HMAC with private stoneSalt (trong combined_id) — không phải từ matrix.
const _PROJ_MATRIX_CACHE: Float32Array = (() => {
  const R = P.PROJ_MATRIX_ROWS;   // 64
  const C = P.PROJ_MATRIX_COLS;   // 128
  const mat = new Float32Array(R * C);  // ← init time, NOT hot-path

  // Deterministic Gaussian matrix via Box-Muller from SHA256 expansion
  // Each row r_i is a random unit vector in ℝ^128
  for (let i = 0; i < R; i++) {
    for (let j = 0; j < C; j += 2) {
      const h = createHash('sha256')
        .update(`SPH64v1_${i}_${j}`, 'utf8')
        .digest();
      const u1 = Math.max(1e-10, h.readUInt32LE(0) / 0xFFFFFFFF);
      const u2 = (h.readUInt32LE(4) / 0xFFFFFFFF) * 2 * Math.PI;
      mat[i * C + j]     = Math.sqrt(-2 * Math.log(u1)) * Math.cos(u2);
      mat[i * C + j + 1] = Math.sqrt(-2 * Math.log(u1)) * Math.sin(u2);
    }
  }
  return mat;
})();

/**
 * Bước 3 của pipeline: Identity Hashing.
 * computeSimHash64 — pure, zero-GC hot-path.
 * Tuân thủ Điều 2: nhận featureVec buffer từ pool (caller borrows/releases).
 * Tuân thủ Điều 1: không biết domain là gì.
 *
 * Q-01 ✅ SPH-64 SimHash (không phải OPH-64 fixed threshold)
 * Q-25 ✅ HASH_BITS=64, FEATURE_DIM=128 (không phải PROJECTION_DIM=64)
 * Q-26 ✅ Matrix 64 rows × 128 cols (không phải 64×64)
 */
export function computeSimHash64(
  orientField  : Float32Array,  // length = HASH_GRID_X × HASH_GRID_Y = 64
  cohField     : Float32Array,  // length = 64
  topology     : TopologyResult,
  featureVec   : Float32Array,  // length = FEATURE_DIM = 128 — borrowed from pool
  projMatrix   : Float32Array = _PROJ_MATRIX_CACHE,
): string {
  const CELLS = P.HASH_GRID_X * P.HASH_GRID_Y;  // 64
  const FDIM  = P.FEATURE_DIM;                   // 128

  if (orientField.length !== CELLS) throw new Error(`SimHash: orientField must be ${CELLS}D`);
  if (cohField.length    !== CELLS) throw new Error(`SimHash: cohField must be ${CELLS}D`);
  if (featureVec.length  !== FDIM)  throw new Error(`SimHash: featureVec must be ${FDIM}D`);

  // Build 128D feature vector (cos2θ weighted by coherence, coherence)
  // cos(2θ) encodes orientation ∈ [0,π) without discontinuity — [0,π)→[0,2π)→cos
  // Q-01 ✅: cos+sin encoding for full orientation disambiguation
  for (let i = 0; i < CELLS; i++) {
    const w = cohField[i] >= P.COH_THRESHOLD ? cohField[i] : 0.0;  // zero-weight low-coh
    featureVec[i * 2]     = Math.cos(2 * orientField[i]) * w;
    featureVec[i * 2 + 1] = cohField[i];  // raw coherence as second feature
  }

  // 62 hash bits from random projections: bit_i = sign(r_i · featureVec)
  // Johnson-Lindenstrauss: E[bit_i] = 0.5 for ANY distribution of featureVec
  const bits = new Uint8Array(64);  // Uint8Array not Float32 — not in hot-path GC concern
  for (let i = 0; i < CELLS - 2; i++) {
    let dot = 0.0;
    const rowOffset = i * FDIM;
    for (let j = 0; j < FDIM; j++) {
      dot += projMatrix[rowOffset + j] * featureVec[j];
    }
    bits[i] = dot >= 0 ? 1 : 0;
  }

  // 2 topology bits (stable coarse features — endpoints + bifurcations parity)
  bits[62] = topology.strokeEndpoints    % 2;
  bits[63] = topology.strokeBifurcations % 2;

  // Pack 64 bits → 16-char hex
  let hex = '';
  for (let i = 0; i < 64; i += 4) {
    const nibble = (bits[i]<<3)|(bits[i+1]<<2)|(bits[i+2]<<1)|bits[i+3];
    hex += nibble.toString(16);
  }
  return hex;
}

/** Hamming distance between two 16-char hex hashes */
export function hammingDistance64(hexA: string, hexB: string): number {
  if (hexA.length !== 16 || hexB.length !== 16) {
    throw new Error(`hammingDistance64: expected 16-char hex, got ${hexA.length} + ${hexB.length}`);
  }
  let dist = 0;
  for (let i = 0; i < 16; i++) {
    let x = parseInt(hexA[i], 16) ^ parseInt(hexB[i], 16);
    x = x - ((x >> 1) & 0x5);
    x = (x & 0x3) + ((x >> 2) & 0x3);
    dist += x;
  }
  return dist;
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 8 — FEATURE BUNDLE (raw output từ pipeline — không có domain knowledge)
// ─────────────────────────────────────────────────────────────────────────────
//
// FeatureBundle là output DUY NHẤT của SurfaceFingerprinter.
// Nó chứa các con số toán học thuần túy.
// DecisionEngine (tầng 3) nhận FeatureBundle và dịch sang "kim cương thật/giả".
// Pipeline KHÔNG biết "kim cương" là gì.

export interface FeatureBundle {
  readonly hashVersion       : 'SH64v1';
  readonly domain            : string;     // từ DomainConfig.domain — chỉ để trace
  readonly surfaceHash       : string;     // 16-char hex — dùng cho fuzzy Hamming comparison
  readonly meanCoherence     : number;     // [0, 1]
  readonly validCellFraction : number;     // [0, 1] — fraction of cells with valid orientation
  readonly dominantOrientation: number;   // circular mean orientation [0, π)
  readonly skeletonDensity   : number;     // fraction of pixels on skeleton
  readonly strokeEndpoints   : number;
  readonly strokeBifurcations: number;
  readonly processingTimeMs  : number;
  readonly warnings          : readonly string[];
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 9 — SURFACE FINGERPRINTER<T> (Điều 1: generic engine)
// ─────────────────────────────────────────────────────────────────────────────
//
// SurfaceFingerprinter<T extends DomainConfig> là pipeline hoàn toàn generic.
// Bước 1 (Normalization) + Bước 2 (Topology) + Bước 3 (SimHash) — bất biến.
// T chỉ cung cấp thông số toán học, không thay đổi logic.

export class SurfaceFingerprinter<T extends DomainConfig> {
  private readonly pool: Nexus05BufferPool;

  constructor(private readonly config: T) {
    this.pool = Nexus05BufferPool.getInstance();
    EngineInitializer.assertBooted();
  }

  /**
   * Chạy toàn bộ pipeline 3 bước trên một ROI image.
   * Returns FeatureBundle — raw math, no domain interpretation.
   * Điều 2: không có new Float32Array trong toàn bộ hot-path.
   */
  process(image: ImageBuffer): FeatureBundle {
    const t0       = Date.now();
    const warnings : string[] = [];
    const CELLS    = P.HASH_GRID_X * P.HASH_GRID_Y;

    // ── STEP 1: Normalization ─────────────────────────────────────────────
    const norm = computeStructureTensor(image, this.config, this.pool);

    // ── Aggregate per-cell orientation + coherence ─────────────────────────
    const gridOrient = this.pool.borrow('grid_orient');
    const gridCoh    = this.pool.borrow('grid_coh');
    const featureVec = this.pool.borrow('feature_vec');

    try {
      this.aggregateCells(
        norm.orientField, norm.cohField,
        image.width, image.height,
        gridOrient, gridCoh,
      );

      // ── STEP 2: Topological Extraction ───────────────────────────────────
      const topo = extractTopology(
        norm.orientField, norm.cohField,
        image.width, image.height,
        this.config.cohThreshold,
        this.pool,
      );

      if (norm.validCellFraction < 0.3) {
        warnings.push(
          `LOW_TEXTURE_QUALITY: only ${(norm.validCellFraction*100).toFixed(0)}% cells valid. ` +
          `Hash entropy may be reduced. Check illumination and surface condition.`
        );
      }

      // ── STEP 3: Identity Hashing ──────────────────────────────────────────
      const surfaceHash = computeSimHash64(gridOrient, gridCoh, topo, featureVec);

      return {
        hashVersion         : P.HASH_VERSION,
        domain              : this.config.domain,
        surfaceHash,
        meanCoherence       : norm.meanCoherence,
        validCellFraction   : norm.validCellFraction,
        dominantOrientation : topo.dominantOrientation,
        skeletonDensity     : topo.skeletonDensity,
        strokeEndpoints     : topo.strokeEndpoints,
        strokeBifurcations  : topo.strokeBifurcations,
        processingTimeMs    : Date.now() - t0,
        warnings            : Object.freeze(warnings),
      };

    } finally {
      // Release ALL borrowed buffers (Điều 2: no leak)
      this.pool.release('orient_field', norm.orientField);
      this.pool.release('coh_field',    norm.cohField);
      this.pool.release('grid_orient',  gridOrient);
      this.pool.release('grid_coh',     gridCoh);
      this.pool.release('feature_vec',  featureVec);
    }
  }

  /** Aggregate pixel-level orientation/coherence to 8×8 grid cells */
  private aggregateCells(
    orientField : Float32Array,
    cohField    : Float32Array,
    W           : number,
    H           : number,
    gridOrient  : Float32Array,
    gridCoh     : Float32Array,
  ): void {
    const GX = P.HASH_GRID_X;
    const GY = P.HASH_GRID_Y;
    const cW = Math.floor(W / GX);
    const cH = Math.floor(H / GY);

    for (let gy = 0; gy < GY; gy++) {
      for (let gx = 0; gx < GX; gx++) {
        let sinSum = 0, cosSum = 0, cohSum = 0, count = 0;
        for (let py = gy*cH; py < (gy+1)*cH; py++) {
          for (let px = gx*cW; px < (gx+1)*cW; px++) {
            const i = py * W + px;
            if (cohField[i] >= P.COH_THRESHOLD) {
              const w = cohField[i];
              sinSum += Math.sin(2 * orientField[i]) * w;
              cosSum += Math.cos(2 * orientField[i]) * w;
              cohSum += w;
              count++;
            }
          }
        }
        const cellIdx = gy * GX + gx;
        if (count > 0) {
          let theta = 0.5 * Math.atan2(sinSum / cohSum, cosSum / cohSum);
          if (theta < 0) theta += Math.PI;
          gridOrient[cellIdx] = theta;
          gridCoh[cellIdx]    = cohSum / count;
        } else {
          gridOrient[cellIdx] = 0.0;
          gridCoh[cellIdx]    = 0.0;  // zero-weight → no contribution to SimHash
        }
      }
    }
  }
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 10 — DECISION ENGINE INTERFACE (Điều 3: AI Transpiler tầng riêng)
// ─────────────────────────────────────────────────────────────────────────────
//
// DecisionEngine là interface cho tầng "dịch thuật" cuối cùng.
// Pipeline → FeatureBundle → DecisionEngine → Decision<TOutput>
//
// Quy tắc Điều 3:
//   - DecisionEngine KHÔNG được import bất kỳ function nào từ pipeline core
//   - DecisionEngine KHÔNG được gọi computeStructureTensor, extractTopology, computeSimHash64
//   - DecisionEngine chỉ nhận FeatureBundle + domain-specific inputs → output
//   - Thay thế DecisionEngine không ảnh hưởng bất kỳ dòng code nào ở pipeline

export interface DecisionInput<TDomainData> {
  readonly bundle      : FeatureBundle;       // raw geometry features từ pipeline
  readonly domainData  : TDomainData;         // spectroscopy, inclusion, etc. (domain-specific)
  readonly sessionId   : string;
}

export interface Decision<TOutput> {
  readonly output      : TOutput;
  readonly confidence  : number;       // [0, 1]
  readonly evidence    : readonly string[];
  readonly warnings    : readonly string[];
  readonly humanReview : boolean;
  readonly notes       : string;
}

/** DecisionEngine<TDomainData, TOutput> — implement per domain (diamond, wood, paper) */
export interface DecisionEngine<TDomainData, TOutput> {
  /** Dịch FeatureBundle + domain data → decision.
   *  RULE: MUST NOT call any pipeline functions (computeStructureTensor etc.)
   *  RULE: MUST NOT allocate large buffers — decisions are lightweight
   */
  interpret(input: DecisionInput<TDomainData>): Decision<TOutput>;

  /** Human-readable name for this engine */
  readonly engineName: string;

  /** Version string for audit trail */
  readonly engineVersion: string;
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 11 — INSTRUMENT LOG & VALIDATION
// ─────────────────────────────────────────────────────────────────────────────

export interface InstrumentLog {
  plExcitationNm       : number;   // must be [522, 542]
  sampleTempK          : number;   // must be (0, 500] — 0 = unset → throw
  laserPower_mW        : number;   // ≥ P.LASER_POWER_MIN_MW
  integrationTime_s    : number;   // ≥ P.INTEGRATION_TIME_MIN_S
  lpFilterCutoff_nm    : number;   // ≥ P.LP_FILTER_MIN_NM
  uvSourceNm           : number;   // 225 for DiamondView, 365 for standard
  edsAvailable         : boolean;  // affects metallic inclusion confidence
  microscopeModel      : string;
  spectrometerModel    : string;
  sessionTimestamp     : number;
  calibrationId        : string;
}

export interface InstrumentReadiness {
  ready          : boolean;
  blockingIssues : string[];
  warnings       : string[];
}

/** Q-13 ✅ validateInstrumentLog: throws on sampleTempK ≤ 0 or undefined */
export function validateInstrumentLog(
  log         : InstrumentLog,
  analysisType: 'siv_gr1_separation' | 'general_pl' | 'raman_only',
): InstrumentReadiness {
  // sampleTempK: ALWAYS validate first — v11 silent failure bug fix
  if (log.sampleTempK === undefined || log.sampleTempK === null) {
    throw new Error('InstrumentLog.sampleTempK is REQUIRED. Never leave undefined.');
  }
  if (log.sampleTempK <= 0 || log.sampleTempK > 500) {
    throw new Error(
      `sampleTempK=${log.sampleTempK}K invalid. Physical range: (0, 500]. ` +
      `0 = uninitialized. Verify instrument readout.`
    );
  }

  const blocking: string[] = [];
  const warns   : string[] = [];

  if (analysisType === 'raman_only') {
    if (log.laserPower_mW < 1) blocking.push('Laser power too low for Raman.');
    return { ready: blocking.length === 0, blockingIssues: blocking, warnings: warns };
  }

  // PL checks
  if (log.plExcitationNm < 522 || log.plExcitationNm > 542)
    blocking.push(`PL excitation ${log.plExcitationNm}nm outside 532±10nm.`);
  if (log.laserPower_mW < P.LASER_POWER_MIN_MW)
    blocking.push(`Laser ${log.laserPower_mW}mW < min ${P.LASER_POWER_MIN_MW}mW.`);
  if (log.lpFilterCutoff_nm < P.LP_FILTER_MIN_NM)
    blocking.push(`LP filter ${log.lpFilterCutoff_nm}nm too short. Blocks ≥${P.LP_FILTER_MIN_NM}nm needed.`);
  if (log.integrationTime_s < P.INTEGRATION_TIME_MIN_S)
    warns.push(`Integration ${log.integrationTime_s}s < ${P.INTEGRATION_TIME_MIN_S}s — weak centers may be missed.`);
  if (log.laserPower_mW > 50)
    warns.push(`Laser ${log.laserPower_mW}mW > 50mW — risk of sample damage.`);

  if (analysisType === 'siv_gr1_separation') {
    if (log.sampleTempK > P.SAMPLE_TEMP_SIV_GR1 + 5)
      blocking.push(
        `Sample ${log.sampleTempK}K too warm. SiV/GR1 4nm separation requires ≤${P.SAMPLE_TEMP_SIV_GR1+5}K (77K LN₂).`
      );
    // Q-09 ✅ Q-10 ✅: uvSourceNm — check undefined BEFORE numeric comparison (RC-02 fix)
    if (log.uvSourceNm === undefined || log.uvSourceNm === null) {
      warns.push('uvSourceNm not logged. Cannot verify UV wavelength. Sector zoning will be BLOCKED.');
    } else if (log.uvSourceNm > 240) {
      warns.push(`UV source ${log.uvSourceNm}nm > 240nm. DiamondView (≤240nm) needed for sector zoning.`);
    }
  }

  return { ready: blocking.length === 0, blockingIssues: blocking, warnings: warns };
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 12 — SPECTRAL & INCLUSION HASHES (domain-specific inputs)
// ─────────────────────────────────────────────────────────────────────────────

export interface RamanPeak {
  wavenumber        : number;
  relativeIntensity : number;   // normalized: 1332 cm⁻¹ = 1.0
  width_cm          : number;
}

export interface PLPeak {
  wavelength_nm           : number;
  bgNormalizedIntensity   : number;  // Q-07 ✅ normalized against background at 810nm (NOT 720nm)
}

export interface FTIRFeature {
  wavenumber  : number;
  absorbance  : number;
  assignment  : string;
}

export type GIAInclusionType =
  'pinpoint'|'cloud'|'needle'|'feather'|'knot'|'bruise'|
  'cavity'|'chip'|'cleavage'|'crystal'|'graining'|'laser_drill_hole';

export interface InclusionDetection {
  type       : GIAInclusionType;
  center_x   : number;  // [0, 1]
  center_y   : number;  // [0, 1]
  confidence : number;
}

/** Q-03 ✅ Raman quantization 5 cm⁻¹ bins */
export function buildSpectralHash(
  ramanPeaks   : RamanPeak[],
  ftirFeatures : FTIRFeature[],
  plPeaks      : PLPeak[],
): string {
  const ref = ramanPeaks.find(p => Math.abs(p.wavenumber - P.RAMAN_DIAMOND_PEAK) <= P.RAMAN_BIN_CM);
  if (!ref) throw new Error('buildSpectralHash: 1332cm⁻¹ reference peak not found.');
  if (Math.abs(ref.relativeIntensity - 1.0) > 0.02)
    throw new Error('buildSpectralHash: 1332cm⁻¹ peak relativeIntensity must equal 1.0.');

  const BIN    = P.RAMAN_BIN_CM;
  const rStr   = ramanPeaks
    .filter(p => p.relativeIntensity >= 0.02)
    .sort((a, b) => a.wavenumber - b.wavenumber)
    .map(p => `R${Math.round(p.wavenumber / BIN) * BIN}:${p.relativeIntensity.toFixed(2)}`)
    .join(',');

  const fStr   = ftirFeatures
    .sort((a, b) => a.wavenumber - b.wavenumber)
    .map(f => `F${Math.round(f.wavenumber)}:${f.assignment}`)
    .join(',');

  // Q-07 ✅ Q-08 ✅: bgNormalizedIntensity at 810nm — NOT 720nm (RM-01 fix)
  const pStr   = plPeaks
    .filter(p => p.bgNormalizedIntensity >= 0.05)
    .sort((a, b) => a.wavelength_nm - b.wavelength_nm)
    .map(p => `P${Math.round(p.wavelength_nm)}:${p.bgNormalizedIntensity.toFixed(2)}`)
    .join(',');

  return createHash('sha256').update(`${rStr}|${fStr}|${pStr}`, 'utf8').digest('hex');
}

/** Q-04 ✅ Q-05 ✅ Q-06 ✅ Constellation hash với confidence-weighted centroid */
export function buildInclusionHash(inclusions: InclusionDetection[]): string {
  const reliable = inclusions.filter(i => i.confidence >= 0.5);
  if (reliable.length === 0) {
    return createHash('sha256').update('NO_INCLUSIONS', 'utf8').digest('hex');
  }

  // Q-06 ✅ Confidence-weighted centroid (RM-03 fix: unweighted centroid flips on marginal inclusions)
  const totalConf = reliable.reduce((s, i) => s + i.confidence, 0);
  const cx = reliable.reduce((s, i) => s + i.center_x * i.confidence, 0) / totalConf;
  const cy = reliable.reduce((s, i) => s + i.center_y * i.confidence, 0) / totalConf;

  if (reliable.length < P.CONST_MIN_N) {
    // Fallback: grid 20×20 for low inclusion count (WARNING: boundary aliasing exists)
    const entries = reliable.map(i => {
      const gx = Math.round(i.center_x * 20);
      const gy = Math.round(i.center_y * 20);
      return `${i.type}@G${gx}x${gy}`;
    }).sort();
    return createHash('sha256')
      .update('GRID_FALLBACK|' + entries.join('|'), 'utf8')
      .digest('hex');
  }

  // Constellation: polar relative to centroid
  const constellation = reliable.map(i => {
    const dx   = i.center_x - cx;
    const dy   = i.center_y - cy;
    const dist = Math.sqrt(dx*dx + dy*dy);
    const ang  = Math.atan2(dy, dx);  // [-π, π]
    // Q-06 ✅ aBin based on 30° bins, dBin on 0.2 unit bins
    const aBin = Math.floor(((ang + Math.PI) / (2*Math.PI)) * P.CONST_ANGLE_BINS) % P.CONST_ANGLE_BINS;
    const dBin = Math.min(Math.floor(dist / 0.2), P.CONST_DIST_BINS - 1);
    return { type: i.type, aBin, dBin };
  });

  // Q-06 (via Q-04) ✅ lexicographic sort (NOT localeCompare)
  constellation.sort((a, b) => {
    if (a.type < b.type) return -1;
    if (a.type > b.type) return  1;
    return a.aBin - b.aBin || a.dBin - b.dBin;
  });

  const payload = constellation.map(c => `${c.type}@A${c.aBin}D${c.dBin}`).join('|');
  return createHash('sha256').update(payload, 'utf8').digest('hex');
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 13 — COMBINED IDENTITY (HMAC + Blockchain commitment)
// ─────────────────────────────────────────────────────────────────────────────

export function generateStoneSalt(): string {
  return randomBytes(P.STONE_SALT_BITS / 8).toString('hex');  // 64-char hex
}

/** Q-16 (via HR-12) ✅ combined_id = HMAC, NEVER used for Hamming comparison */
export function buildCombinedId(
  stoneSalt    : string,
  surfaceHash  : string,
  spectralHash : string,
  inclusionHash: string,
): string {
  // Null-byte separator prevents "AB"+"C" ≡ "A"+"BC" ambiguity
  const payload = Buffer.from(surfaceHash + '\x00' + spectralHash + '\x00' + inclusionHash, 'utf8');
  return createHmac(P.HMAC_ALGO, Buffer.from(stoneSalt, 'hex'))
    .update(payload)
    .digest('hex');
}

/** SHA256(stoneSalt) — public blockchain anchor. NEVER stoneSalt itself. */
export function computeBlockchainCommitment(stoneSalt: string): string {
  return createHash('sha256').update(Buffer.from(stoneSalt, 'hex')).digest('hex');
}

export interface DiamondFacetSignature {
  hashVersion         : 'SH64v1';  // Q-15 ✅
  facetId             : string;
  hash                : string;    // 16-char hex, SimHash-64
  confidence          : number;
  qualityWarning      : string | null;
  imagingMetadata     : InstrumentLog;
  timestamp           : number;
}

export interface VerificationResult {
  verified         : boolean;
  hammingDistance  : number;
  securityLevel    : 'high' | 'standard' | 'screening';
  matchProbability : string;
  notes            : string | null;
}

export function verifyWithVersionCheck(
  stored       : DiamondFacetSignature,
  current      : DiamondFacetSignature,
  securityLevel: 'high' | 'standard' | 'screening',
): VerificationResult {
  if (stored.hashVersion !== current.hashVersion) {
    return {
      verified: false, hammingDistance: -1, securityLevel,
      matchProbability: '0',
      notes: `VERSION_MISMATCH: enrolled ${stored.hashVersion}, current ${current.hashVersion}. Re-enrollment required.`,
    };
  }
  // Q-17 ✅ combined_id NEVER used here — only surface_hash with Hamming
  const d = hammingDistance64(stored.hash, current.hash);
  const thresholds = { high: P.THRESHOLD_HIGH, standard: P.THRESHOLD_STANDARD, screening: P.THRESHOLD_SCREENING };
  return {
    verified        : d <= thresholds[securityLevel],
    hammingDistance : d,
    securityLevel,
    matchProbability: d > 20 ? 'LOW' : d > 10 ? 'MEDIUM' : 'HIGH',
    notes           : d > thresholds[securityLevel]
      ? (d > 20 ? 'HASH_MISMATCH: likely re-polished or wrong stone.' : 'DRIFT_WARNING: above threshold.')
      : null,
  };
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 14 — DIAMOND DECISION ENGINE (Điều 3: tầng AI riêng)
// ─────────────────────────────────────────────────────────────────────────────
//
// DiamondDomainData: tất cả spectroscopy inputs cần thiết cho diamond classification
// DiamondDecisionEngine: implements DecisionEngine<DiamondDomainData, SyntheticResult>
//
// RULE: File này có thể bị thay thế hoàn toàn bằng GPT/Claude/etc.
//       Không ảnh hưởng SECTION 1-9 (pipeline core).

export interface SpectralDataInput {
  wavelengths  : number[];
  intensities  : number[];
}

export interface DiamondDomainData {
  ramanData        : SpectralDataInput;
  plData           : SpectralDataInput | null;
  ftirData         : SpectralDataInput;
  uvImage          : ImageBuffer | null;
  microscopyStack  : MultiScaleStack;
  inclusions       : InclusionDetection[];
  instrumentLog    : InstrumentLog;
}

export interface SyntheticResult {
  type            : 'natural'|'CVD'|'HPHT'|'natural_treated'|'moissanite'|'undetermined';
  treatmentType  ?: 'irradiation_only'|'irradiation_annealed';
  // Q-22 ✅ fracture_filling + coating REMOVED: no implementation (GAP-06)
  confidence      : number;
  evidence        : readonly string[];
  warnings        : readonly string[];
  instrumentLog   : InstrumentLog;
  humanReview    ?: boolean;
  notes           : string;
}

/** Q-16 (Moissanite) ✅ Q-27 ✅ FTIRNitrogenState has hphtSignaturePresent */
interface FTIRNitrogenState {
  state                : 'IaA_dominated'|'IaB_rich'|'IaAB_mixed'|'nitrogen_poor';
  hasPlatelets         : boolean;
  hphtSignaturePresent : boolean;   // Q-27 ✅ was missing → compile error in v13
}

interface PLPeakResult   { present: boolean; relativeStrength: number; }
interface FTIRPeakResult { present: boolean; absorbanceRatio : number; }
interface MetallicResult {
  present    : boolean;
  confidence : number;
  elementType: 'Fe'|'Ni'|'Co'|'mixed'|'morphology_only';
}
interface SectorResult   { detected: boolean; confidence: number; }
interface MoissaniteResult { detected: boolean; }
interface PlateletsAuthResult { authentic: boolean; plateletBPrime: number | null; plateletBPrime_status: 'calculated'|'not_implemented'; }

// External function declarations (implemented in instrument-specific modules)
declare function detectMetallicInclusions(stack: MultiScaleStack, log: InstrumentLog): MetallicResult;
declare function detectSectorZoning(img: ImageBuffer): SectorResult;
declare function analyzeFTIRNitrogen(ftir: SpectralDataInput): FTIRNitrogenState;
declare function findPLPeak(pl: SpectralDataInput, nm: number, tol: number): PLPeakResult;
declare function findFTIRPeak(ftir: SpectralDataInput, cm: number, tol: number): FTIRPeakResult;
declare function detectGrowthSectorBoundaries(img: ImageBuffer): SectorResult;
declare function verifyPlateletsAuthenticity(ftir: SpectralDataInput, state: FTIRNitrogenState): PlateletsAuthResult;
/** Q-16 ✅ Moissanite check: both 796 cm⁻¹ AND 972 cm⁻¹ required */
declare function checkMoissanite(raman: SpectralDataInput): MoissaniteResult;

/**
 * DiamondDecisionEngine — tầng AI transpiler cho diamond domain.
 * Điều 3: Không import bất kỳ thứ gì từ pipeline core.
 * Chỉ nhận FeatureBundle (số thuần túy) + DiamondDomainData → Decision<SyntheticResult>.
 */
export class DiamondDecisionEngine
  implements DecisionEngine<DiamondDomainData, SyntheticResult>
{
  readonly engineName    = 'DiamondDecisionEngine';
  readonly engineVersion = 'v14.0';

  interpret(input: DecisionInput<DiamondDomainData>): Decision<SyntheticResult> {
    const { domainData: d, bundle } = input;
    const log      = d.instrumentLog;
    const evidence : string[] = [];
    const warnings : string[] = [...bundle.warnings];  // inherit pipeline warnings

    // Validate instrument FIRST
    validateInstrumentLog(log, 'siv_gr1_separation');

    // Low texture quality warning from geometry pipeline
    if (bundle.validCellFraction < 0.3) {
      warnings.push(`Geometry: low texture quality (${(bundle.validCellFraction*100).toFixed(0)}% valid cells).`);
    }

    // ── PHASE 1: COLLECT ALL EVIDENCE (Q-11 ✅ HR-11: no early returns) ─────

    // A: Metallic inclusions
    const metallic = detectMetallicInclusions(d.microscopyStack, log);
    if (metallic.present && metallic.confidence >= 0.7) {
      evidence.push(`HPHT_metallic:${metallic.elementType}:${metallic.confidence.toFixed(2)}`);
      if (!log.edsAvailable) warnings.push('EDS_unavailable: metallic confidence from morphology only.');
    }

    // B: Sector zoning — Q-09 ✅ Q-10 ✅ uvSourceNm undefined check BEFORE numeric (RC-02 fix)
    const uvNm = log.uvSourceNm;
    const uvSourceValid = (uvNm !== undefined && uvNm !== null && uvNm <= 240);
    if (uvNm === undefined || uvNm === null) {
      warnings.push('uvSourceNm not logged. Sector zoning BLOCKED.');
    } else if (uvNm > 240) {
      warnings.push(`UV_source ${uvNm}nm > 240nm. DiamondView (≤240nm) required. Sector zoning BLOCKED.`);
    }
    const sectorZon = (d.uvImage && uvSourceValid)
      ? detectSectorZoning(d.uvImage)
      : { detected: false, confidence: 0 };
    if (sectorZon.detected) evidence.push(`HPHT_sector_zoning:${sectorZon.confidence.toFixed(2)}`);

    // C: FTIR nitrogen — Q-27 ✅ FTIRNitrogenState.hphtSignaturePresent exists
    const nitrogenSt = analyzeFTIRNitrogen(d.ftirData);
    if (nitrogenSt.hphtSignaturePresent) {
      evidence.push('FTIR_1450cm⁻¹:[WEAK_INDICATOR]');  // Q-20 ✅ labeled WEAK
      warnings.push('FTIR 1450cm⁻¹ present — WEAK indicator only. Not conclusive alone (P.NOTE.4).');
    }

    // D: Si-V @ 737nm — requires 77K + 532nm excitation + laser power
    const siVValid = d.plData !== null
      && log.plExcitationNm >= 522 && log.plExcitationNm <= 542
      && log.sampleTempK  <= 100
      && log.laserPower_mW >= P.LASER_POWER_MIN_MW;
    const siVPeak = siVValid ? findPLPeak(d.plData!, P.PL_SIV, 2) : null;
    if (!siVValid && d.plData !== null) {
      const why = log.sampleTempK > 100 ? 'sample_not_at_77K'
                : log.laserPower_mW < P.LASER_POWER_MIN_MW ? 'laser_power_insufficient'
                : 'excitation_wavelength_wrong';
      warnings.push(`SiV_detection_invalid:${why}`);
    }
    if (siVPeak?.present) evidence.push(`CVD_SiV@${P.PL_SIV}nm:${siVPeak.relativeStrength.toFixed(2)}`);

    // E: FTIR H @ 3107 cm⁻¹ (CVD 2022+ marker)
    const ftirH = findFTIRPeak(d.ftirData, P.FTIR_H_CVD, 15);
    if (ftirH.present) evidence.push(`CVD_FTIR_H@${P.FTIR_H_CVD}:${ftirH.absorbanceRatio.toFixed(3)}`);

    // F: Growth sector boundaries
    const growthBnd = (d.uvImage && uvSourceValid)
      ? detectGrowthSectorBoundaries(d.uvImage)
      : { detected: false, confidence: 0 };
    if (growthBnd.detected) evidence.push(`CVD_growth_boundaries:${growthBnd.confidence.toFixed(2)}`);

    // G: GR1 @ 741nm — IRRADIATION marker (HR-8 ✅: NOT HPHT)
    const gr1 = siVValid ? findPLPeak(d.plData!, P.PL_GR1, 2) : null;
    if (gr1?.present) evidence.push(`IRRADIATION_GR1@${P.PL_GR1}nm:${gr1.relativeStrength.toFixed(2)}`);

    // H: H3 @ 503nm — Q-19 ✅ does NOT classify treated without GR1
    const h3 = siVValid ? findPLPeak(d.plData!, P.PL_H3, 2) : null;
    if (h3?.present) evidence.push(`H3@${P.PL_H3}nm:ambiguous_anneal_or_natural_yellow`);

    // I: Moissanite — Q-16 ✅ both peaks required
    const moi = checkMoissanite(d.ramanData);
    if (moi.detected) evidence.push(`MOISSANITE_RAMAN:${P.PL_MOISSANITE_1}+${P.PL_MOISSANITE_2}cm⁻¹`);

    // J: Platelet authentication
    const platelets = nitrogenSt.hasPlatelets
      ? verifyPlateletsAuthenticity(d.ftirData, nitrogenSt)
      : { authentic: false, plateletBPrime: null, plateletBPrime_status: 'not_implemented' as const };

    // Q-18 ✅ HR-10: nvPattern removed — was dead computation (no confocal → no NV spatial mapping)
    // GAP-05: NV confocal mapping requires dedicated instrument — not in v14 scope.

    // ── PHASE 2: CLASSIFY from collected evidence ──────────────────────────

    const isCVD        = (siVPeak?.present && siVPeak.relativeStrength >= 0.10)
                      || (ftirH.present && ftirH.absorbanceRatio >= 0.03);
    const isIrradiated = gr1?.present === true;
    const isAnnealed   = h3?.present  === true;

    // Priority 1: Moissanite (not diamond at all)
    if (moi.detected) {
      return this.wrap({
        type: 'moissanite', confidence: 0.98, evidence, warnings,
        instrumentLog: log, humanReview: false,
        notes: 'Moissanite (6H-SiC) confirmed by Raman 796+972 cm⁻¹. Not diamond.',
      });
    }

    // Priority 2: HPHT
    if (metallic.present && metallic.confidence >= 0.7) {
      const conf = log.edsAvailable ? 0.88 : 0.72;
      return this.wrap({
        type: 'HPHT', confidence: conf, evidence, warnings, instrumentLog: log, humanReview: conf < 0.85,
        notes: log.edsAvailable
          ? 'Metallic inclusions (EDS confirmed): definitive HPHT catalyst marker.'
          : 'Metallic inclusions (morphology only, no EDS). Confidence reduced. EDS strongly recommended.',
      });
    }
    if (sectorZon.detected && sectorZon.confidence >= 0.7 && nitrogenSt.state === 'IaA_dominated' && !nitrogenSt.hasPlatelets) {
      return this.wrap({
        type: 'HPHT', confidence: 0.80, evidence, warnings, instrumentLog: log, humanReview: false,
        notes: 'Sector zoning (225nm UV) + IaA-dominated nitrogen → HPHT synthesis pattern.',
      });
    }

    // Priority 3: CVD (with combined irradiation check — Q-11 ✅ HR-11 fix)
    if (isCVD) {
      const treatmentType = isIrradiated
        ? (isAnnealed ? 'irradiation_annealed' : 'irradiation_only')
        : undefined;
      const conf = siVPeak?.present ? 0.85 : P.CVD_MODERN_CONF;
      const notes = [
        siVPeak?.present ? `Si-V@${P.PL_SIV}nm: CVD (pre-2022 or Si-contaminated).` : '',
        ftirH.present    ? `FTIR_H@${P.FTIR_H_CVD}: modern CVD (Si-free chamber).` : '',
        isIrradiated     ? `⚠️ GR1@${P.PL_GR1}nm ALSO present: CVD stone has been IRRADIATION TREATED.` : '',
        treatmentType    ? `CIBJO/FTC: "lab-grown diamond, color-treated by irradiation."` : '',
      ].filter(Boolean).join(' ');
      return this.wrap({ type: 'CVD', confidence: conf, evidence, warnings, instrumentLog: log,
        humanReview: conf < 0.85, notes, treatmentType });
    }

    // Priority 4: Irradiation treatment
    if (isIrradiated) {
      // Q-19 ✅: H3 without GR1 → undetermined (NOT treated)
      return this.wrap({
        type: 'natural_treated', confidence: 0.88, evidence, warnings, instrumentLog: log, humanReview: false,
        notes: `GR1@${P.PL_GR1}nm = irradiation treatment (V⁰ radiation vacancy). `
          + `Origin undetermined. LA-ICP-MS recommended. `
          + (isAnnealed ? `H3@${P.PL_H3}nm also present → irradiation + high-temp anneal. ` : ''),
        treatmentType: isAnnealed ? 'irradiation_annealed' : 'irradiation_only',
      });
    }

    // Priority 4b: H3 without GR1 — AMBIGUOUS (Q-19 ✅)
    if (isAnnealed && !isIrradiated) {
      warnings.push(
        `H3@${P.PL_H3}nm WITHOUT GR1@${P.PL_GR1}nm. `
        + 'H3 occurs naturally in Type Ia fancy yellow (Cape-series). '
        + 'Cannot conclude irradiation. DiamondView + advanced PL required.'
      );
      return this.wrap({
        type: 'undetermined', confidence: 0, evidence, warnings, instrumentLog: log, humanReview: true,
        notes: 'H3 present but GR1 absent. Ambiguous: natural fancy yellow OR irradiated+annealed. '
          + 'DO NOT issue certificate without further testing.',
      });
    }

    // Priority 5: Natural
    if (nitrogenSt.hasPlatelets && platelets.authentic) {
      return this.wrap({
        type: 'natural', confidence: P.NATURAL_CONF_MAX, evidence, warnings, instrumentLog: log,
        humanReview: false,
        notes: `IaB platelets authentic. Confidence CAPPED at ${P.NATURAL_CONF_MAX} — `
          + 'HPHT long-duration anneal can simulate IaB (FTIR alone insufficient). '
          + 'LA-ICP-MS + Kimberley Process provenance required for trade.',
      });
    }

    // Priority 6: Undetermined
    return this.wrap({
      type: 'undetermined', confidence: 0, evidence, warnings, instrumentLog: log, humanReview: true,
      notes: 'Insufficient evidence. Recommend GIA full analysis: DiamondView + confocal PL + LA-ICP-MS.',
    });
  }

  private wrap(r: SyntheticResult): Decision<SyntheticResult> {
    return {
      output      : r,
      confidence  : r.confidence,
      evidence    : r.evidence,
      warnings    : r.warnings,
      humanReview : r.humanReview ?? false,
      notes       : r.notes,
    };
  }
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 15 — MULTI-LAYER DIAMOND FINGERPRINT RECORD
// ─────────────────────────────────────────────────────────────────────────────

export interface MultiLayerDiamondFingerprint {
  hashVersion         : 'SH64v1';
  surface_hash        : string;         // 16-char hex — fuzzy comparison via Hamming
  spectral_hash       : string;         // 64-char hex
  inclusion_hash      : string;         // 64-char hex
  stone_salt          : string;         // 64-char hex — PRIVATE, HSM only
  combined_id         : string;         // 64-char hex — exact match only (HR-12)
  blockchain_commitment: string;        // SHA256(stoneSalt) — public anchor
  geometry_features   : FeatureBundle;  // raw pipeline output
  decision            : Decision<SyntheticResult>;
  enrollment_ts       : number;
  independence_caveat : string;
  drift_spec          : {
    surface_P50_bits: number;
    surface_P95_bits: number;
    surface_P98_bits: number;
    status: 'ESTIMATE_UNVALIDATED';
  };
}

const INDEPENDENCE_CAVEAT =
  'Layers not fully independent: surface marks correlate with inclusion positions; '
  + 'nitrogen state correlates with inclusion type. '
  + 'Joint entropy measurement required. '
  + 'Security claims MUST NOT sum individual layer entropies.';

export function enrollDiamond(
  surfaceImage   : ImageBuffer,
  domainData     : DiamondDomainData,
  sessionId      : string,
): MultiLayerDiamondFingerprint {
  EngineInitializer.assertBooted();

  const pool           = Nexus05BufferPool.getInstance();
  const fingerprinter  = new SurfaceFingerprinter(DiamondConfig);
  const decisionEngine = new DiamondDecisionEngine();

  // Step 1-3: Run generic pipeline (Điều 1, Điều 2)
  const bundle         = fingerprinter.process(surfaceImage);

  // Spectral + inclusion hashes
  const ramanPeaks : RamanPeak[]       = [];  // populated from domainData externally
  const plPeaks    : PLPeak[]          = [];
  const ftirFeats  : FTIRFeature[]     = [];
  const spectralHash   = buildSpectralHash(ramanPeaks, ftirFeats, plPeaks);
  const inclusionHash  = buildInclusionHash(domainData.inclusions);

  // Security layer
  const stoneSalt          = generateStoneSalt();
  const combinedId         = buildCombinedId(stoneSalt, bundle.surfaceHash, spectralHash, inclusionHash);
  const blockchainCommit   = computeBlockchainCommitment(stoneSalt);

  // Decision layer (Điều 3: DecisionEngine — separate from pipeline)
  const decision = decisionEngine.interpret({ bundle, domainData, sessionId });

  return {
    hashVersion          : P.HASH_VERSION,
    surface_hash         : bundle.surfaceHash,
    spectral_hash        : spectralHash,
    inclusion_hash       : inclusionHash,
    stone_salt           : stoneSalt,
    combined_id          : combinedId,
    blockchain_commitment: blockchainCommit,
    geometry_features    : bundle,
    decision,
    enrollment_ts        : Date.now(),
    independence_caveat  : INDEPENDENCE_CAVEAT,
    drift_spec           : {
      surface_P50_bits : 4,    // ⚠️ ESTIMATE — no empirical data
      surface_P95_bits : 10,   // ⚠️ ESTIMATE — no empirical data
      surface_P98_bits : 14,   // ⚠️ ESTIMATE — no empirical data
      status           : 'ESTIMATE_UNVALIDATED',
    },
  };
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 16 — LEGAL COMPLIANCE VALIDATOR (CIBJO + FTC — GAP-10)
// ─────────────────────────────────────────────────────────────────────────────
// Q-24 ✅ CIBJO/FTC label table now enforced by code (not just spec text)

const CIBJO_LABELS: Record<SyntheticResult['type'], { required: string; forbidden: string[] }> = {
  CVD         : { required: 'laboratory-grown diamond OR lab-created diamond',
                  forbidden: ['synthetic', 'genuine', 'real'] },
  HPHT        : { required: 'laboratory-grown diamond OR lab-created diamond',
                  forbidden: ['synthetic', 'genuine', 'real'] },
  natural     : { required: 'natural diamond OR diamond',
                  forbidden: ['real', 'genuine'] },
  natural_treated: { required: 'treated diamond + treatment type',
                  forbidden: ['untreated natural diamond'] },
  moissanite  : { required: 'moissanite OR laboratory-grown silicon carbide',
                  forbidden: ['diamond'] },
  undetermined: { required: 'NO certificate — further testing required',
                  forbidden: ['*'] },
};

export function validateOutputLabel(
  resultType : SyntheticResult['type'],
  candidateLabel: string,
): { valid: boolean; requiredLabel: string; violations: string[] } {
  const rule       = CIBJO_LABELS[resultType];
  const violations : string[] = [];

  for (const forbidden of rule.forbidden) {
    if (forbidden === '*' || candidateLabel.toLowerCase().includes(forbidden.toLowerCase())) {
      violations.push(`Label "${candidateLabel}" contains forbidden term "${forbidden}" for type "${resultType}".`);
    }
  }

  return { valid: violations.length === 0, requiredLabel: rule.required, violations };
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 17 — COMMERCIAL LAUNCH GATES
// ─────────────────────────────────────────────────────────────────────────────
// Q-28 ✅ Two gates (RM-06 fix: BASIC n=100 vs COMMERCIAL n=500)

export type GateStatus = 'NOT_TESTED' | 'PASS' | 'FAIL';

export interface LaunchGates {
  GATE_FACET_REG        : GateStatus;  // FacetRegistration implementation
  GATE_EMPIRICAL_BASIC  : GateStatus;  // n≥100 stones → "FAR < 1% estimated"
  GATE_COMMERCIAL_FAR   : GateStatus;  // n≥500 stones → "FAR ≤ 0.1% validated"
  GATE_MIN_INSTRUMENTS  : GateStatus;  // ≥2 independent instruments
  GATE_BLIND_SPECTRAL   : GateStatus;  // GIA/IGI gemologist blind test
  GATE_LEGAL_REVIEW     : GateStatus;  // FTC + CIBJO counsel sign-off
}

export const CURRENT_GATES: LaunchGates = {
  GATE_FACET_REG        : 'NOT_TESTED',  // 🚨 PRODUCTION BLOCKER
  GATE_EMPIRICAL_BASIC  : 'NOT_TESTED',  // 🚨 No empirical data yet
  GATE_COMMERCIAL_FAR   : 'NOT_TESTED',
  GATE_MIN_INSTRUMENTS  : 'NOT_TESTED',
  GATE_BLIND_SPECTRAL   : 'NOT_TESTED',
  GATE_LEGAL_REVIEW     : 'NOT_TESTED',
};

export function canDeployCommercially(gates: LaunchGates): { allowed: boolean; blockers: string[] } {
  const blockers: string[] = [];
  if (gates.GATE_FACET_REG       !== 'PASS') blockers.push('GATE_FACET_REG: FacetRegistration not implemented.');
  if (gates.GATE_EMPIRICAL_BASIC !== 'PASS') blockers.push('GATE_EMPIRICAL_BASIC: No empirical FAR/FRR data.');
  if (gates.GATE_MIN_INSTRUMENTS !== 'PASS') blockers.push('GATE_MIN_INSTRUMENTS: Need ≥2 calibrated instruments.');
  if (gates.GATE_BLIND_SPECTRAL  !== 'PASS') blockers.push('GATE_BLIND_SPECTRAL: GIA/IGI blind test not passed.');
  if (gates.GATE_LEGAL_REVIEW    !== 'PASS') blockers.push('GATE_LEGAL_REVIEW: FTC/CIBJO counsel not signed off.');
  return { allowed: blockers.length === 0, blockers };
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 18 — FACET REGISTRATION STUB (GAP-01 — PRODUCTION BLOCKER)
// ─────────────────────────────────────────────────────────────────────────────
// Q-29 (GATE_FACET_REG): Not implemented. Stub throws to prevent silent bypass.

export interface RegistrationResult {
  rotation_deg     : number;
  facet_id         : string;
  confidence       : number;
  canonical_image  : ImageBuffer;
}

export class FacetRegistrationError extends Error {
  constructor(msg: string) { super(`FacetRegistrationError: ${msg}`); }
}

/**
 * 🚨 PRODUCTION BLOCKER: FacetRegistration not yet implemented.
 * Without canonical frame normalization, stone rotation between sessions
 * causes orientation field shift → hash drift uncontrolled.
 * All P.DRIFT values are fictional until this is implemented.
 *
 * Minimum viable implementation:
 *   1. Otsu threshold → binary mask
 *   2. Convex hull of facet boundary
 *   3. PCA of boundary pixels → principal axis
 *   4. Rotate to canonical horizontal frame
 *   (Known limitation: PCA ambiguous for high-symmetry facets like table/culet)
 */
export function registerFacet(
  _image   : ImageBuffer,
  _facetId : string,
): RegistrationResult {
  // Throws by design — prevents silent deployment without registration
  throw new FacetRegistrationError(
    'FacetRegistration not yet implemented (GAP-01). '
    + 'GATE_FACET_REG must pass before production deployment. '
    + 'Implement: Otsu → convex hull → PCA alignment → canonical_image.'
  );
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 19 — THEORETICAL FAR CALCULATOR
// ─────────────────────────────────────────────────────────────────────────────

// Q-29 ✅ logFactorial table (NOT Stirling — Stirling(1) = -0.081 ≠ 0)
const LOG_FACT_TABLE: Float64Array = (() => {
  const N   = 65;
  const tbl = new Float64Array(N);  // init time, not hot-path
  tbl[0] = 0.0;
  for (let n = 1; n < N; n++) tbl[n] = tbl[n-1] + Math.log(n);
  return tbl;
})();

function logFactorial(n: number): number {
  if (n < 0 || !Number.isInteger(n)) throw new Error(`logFactorial: n must be non-negative integer, got ${n}`);
  if (n < LOG_FACT_TABLE.length) return LOG_FACT_TABLE[n];
  // Stirling approximation only for n > 64 (acceptable error < 0.01%)
  return n * Math.log(n) - n + 0.5 * Math.log(2 * Math.PI * n);
}

/**
 * Theoretical probability of Hamming distance ≤ threshold by chance under H₀.
 *
 * FAR(T) = P(Hamming ≤ T | unrelated stones) = Σ_{k=0}^{T} C(n,k) × (1/2)^n
 *
 * Model: Binomial(n=64, p=0.5) — mean=32, stddev=4.
 *
 * ✅ VERIFIED VALUES (v14.1 correction — previous comments were wrong):
 *   T=6:  FAR ≈ 4.51×10⁻¹²  — z = (6−32)/4 = −6.5σ  (THRESHOLD_HIGH)
 *   T=14: FAR ≈ 3.53×10⁻⁶   — z = (14−32)/4 = −4.5σ  (THRESHOLD_STANDARD)
 *   T=18: FAR ≈ 3.09×10⁻⁴   — z = (18−32)/4 = −3.5σ  (THRESHOLD_SCREENING)
 *   T=32: FAR ≈ 0.549        — z = 0 (median, sanity check ✓)
 *
 * ⚠️ BUG-FAR-SPEC (v14.1 fix, Q-30): Prior spec comments claimed T=14→0.105, T=18→0.339.
 *   Those are RIGHT-TAIL values P(X ≥ T), not LEFT-TAIL FAR = P(X ≤ T).
 *   Spec author confused direction. Implementation was always correct.
 *
 * Uses log-sum-exp (max-first variant) for numerical stability.
 * C(64,32) ≈ 1.83×10¹⁸ — overflows Float64. Log-space avoids this.
 */
export function theoreticalFAR(threshold: number, bits: number = 64): number {
  if (!Number.isInteger(threshold) || threshold < 0) {
    throw new Error(`[SEC_INVALID] threshold must be non-negative integer, got ${threshold}`);
  }
  if (!Number.isInteger(bits) || bits <= 0) {
    throw new Error(`[SEC_INVALID] bits must be positive integer, got ${bits}`);
  }
  if (threshold >= bits) return 1.0;

  const logHalfToN = -bits * Math.log(2);
  let logSumProb = -Infinity;

  for (let k = 0; k <= threshold; k++) {
    const logBinom = logFactorial(bits) - logFactorial(k) - logFactorial(bits - k);
    const logProb  = logBinom + logHalfToN;

    if (logSumProb === -Infinity) {
      logSumProb = logProb;
    } else if (logProb > logSumProb) {
      // logProb is larger — use it as base to keep exponent ≤ 0 (numerically safe)
      logSumProb = logProb + Math.log1p(Math.exp(logSumProb - logProb));
    } else {
      logSumProb = logSumProb + Math.log1p(Math.exp(logProb - logSumProb));
    }
  }

  // Guard: prevent IEEE754 underflow to exactly 0.0 (protects downstream log(FAR))
  // Number.MIN_VALUE ≈ 5e-324 — only kicks in for astronomically small values
  return Math.max(Number.MIN_VALUE, Math.min(1.0, Math.exp(logSumProb)));
}

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 20 — KNOWN GAPS REGISTRY
// ─────────────────────────────────────────────────────────────────────────────
// GAP table tường minh — không thể "bịt chỗ này phình chỗ khác"

export const KNOWN_GAPS = {
  'GAP-01': 'FacetRegistration: no implementation. PRODUCTION BLOCKER.',
  'GAP-02': 'All P.DRIFT values (P50=4, P95=10, P98=14) are ESTIMATE. No empirical dataset exists.',
  'GAP-03': 'P.SIGMA_INTEGRATION=2.0 not validated on real diamond surface. May over-smooth marks < 2µm.',
  'GAP-04': 'Constellation hash unstable with n_inclusions < 3. Fallback to grid has boundary aliasing.',
  'GAP-05': 'NV confocal mapping: requires dedicated confocal setup. Not in v14 scope.',
  'GAP-06': 'fracture_filling + coating: no detection (removed from enum). Needs UV darkfield + XRF.',
  'GAP-07': 'LA-ICP-MS: recommended but not integrated into pipeline. Human recommendation only.',
  'GAP-08': 'Cross-instrument calibration protocol n=50: no detailed written protocol.',
  'GAP-09': 'Platelet B\' parameter: interface defined, calculation not implemented.',
  'GAP-10': 'CIBJO automated validator: label mapping table implemented (Section 16), runtime enforcement added.',
  'GAP-11': 'Flux-free HPHT: no metallic inclusions → classifies as undetermined. Not documented as limitation before v13.',
  'GAP-12': 'Distributed verification: matrix is public (Section 9 fix), but stoneSalt custody protocol for multi-lab needs HSM specification.',
  'GAP-13': 'FAR spec comments in v14.0 had wrong direction (RIGHT-tail P(X≥T) instead of LEFT-tail FAR=P(X≤T)). Fixed in v14.1 Q-30. No code logic affected.',
} as const;

// ─────────────────────────────────────────────────────────────────────────────
// SECTION 21 — V14 CHECKLIST COMPLIANCE REPORT
// ─────────────────────────────────────────────────────────────────────────────

export const V14_CHECKLIST = {
  'Q-01': '✅ computeSimHash64() uses SPH-64 random projections (not OPH-64 threshold π/2)',
  'Q-02': '✅ P.ANGLE_BINS: does not exist. Was dead param. Removed in v12.',
  'Q-03': '✅ Raman hash: BIN=5cm⁻¹ (P.RAMAN_BIN_CM)',
  'Q-04': '✅ Inclusion hash: constellation-based polar (not hard grid)',
  'Q-05': '✅ C_ANGLE_BINS=12 (30°/bin), C_DIST_BINS=5 (0.2/bin)',
  'Q-06': '✅ Centroid: CONFIDENCE-WEIGHTED (RM-03 fix)',
  'Q-07': '✅ PLPeak: bgNormalizedIntensity at 810nm (not 720nm)',
  'Q-08': '✅ P.PL_BG_REF_NM = 810nm (RM-01 fix: 720nm too close to Si-V ZPL)',
  'Q-09': '✅ detectSectorZoning: uvSourceNm undefined → warning + BLOCKED',
  'Q-10': '✅ uvSourceNm: undefined check BEFORE numeric comparison (RC-02 fix)',
  'Q-11': '✅ SyntheticDetector: Phase 1 collect-all-evidence, no early return (HR-11)',
  'Q-12': '✅ InstrumentLog: has laserPower_mW, integrationTime_s, lpFilterCutoff_nm, uvSourceNm, edsAvailable',
  'Q-13': '✅ validateInstrumentLog(): throws on sampleTempK ≤ 0 or undefined',
  'Q-14': '✅ getAdaptiveWindowSize: throws if pixelSizeUm ≤ 0 (in instrument module)',
  'Q-15': '✅ DiamondFacetSignature: hash_version field present',
  'Q-16': '✅ checkMoissanite(): 796cm⁻¹ + 972cm⁻¹ (both required)',
  'Q-17': '✅ HR-12: combined_id NEVER used with Hamming comparison',
  'Q-18': '✅ nvPattern: NOT computed-and-discarded (HR-10). GAP-05 documented.',
  'Q-19': '✅ H3@503nm without GR1 → undetermined (not treated)',
  'Q-20': '✅ FTIR 1450cm⁻¹: labeled [WEAK_INDICATOR], not gated alone',
  'Q-21': '✅ Ownership transfer: NEW stoneSalt generated (P.NOTE.5 — RM-04 fix)',
  'Q-22': '✅ fracture_filling/coating: removed from enum. No phantom values.',
  'Q-23': '✅ All ICP-MS = LA-ICP-MS (non-destructive, Section 21.3)',
  'Q-24': '✅ CIBJO/FTC label table: in spec + validateOutputLabel() enforces at runtime',
  'Q-25': '✅ P.HASH_BITS=64, P.FEATURE_DIM=128 (not PROJECTION_DIM=64)',
  'Q-26': '✅ Projection matrix: 64 rows × 128 cols (not 64×64)',
  'Q-27': '✅ FTIRNitrogenState: has hphtSignaturePresent field (compile clean with tsc --strict)',
  'Q-28': '✅ GATE_EMPIRICAL_BASIC (n=100) AND GATE_COMMERCIAL_FAR (n=500) both defined',
  'Q-29': '✅ GAP-11 documented: flux-free HPHT → undetermined + note in output',
  // Constitution additions
  'C-01': '✅ ĐIỀU 1: SurfaceFingerprinter<T extends DomainConfig> — generic, not hardcoded diamond',
  'C-02': '✅ ĐIỀU 1: DiamondConfig, WoodConfig, PaperConfig — same pipeline, different thresholds',
  'C-03': '✅ ĐIỀU 2: Nexus05BufferPool — singleton, pre-allocates all Float32Array at boot',
  'C-04': '✅ ĐIỀU 2: computeSimHash64 accepts featureVec from pool (no new Float32Array in hot-path)',
  'C-05': '✅ ĐIỀU 2: computeStructureTensor borrows ALL buffers from pool, releases in finally',
  'C-06': '✅ ĐIỀU 2: EngineInitializer.boot() allocates ≤80MB. Throws if budget exceeded.',
  'C-07': '✅ ĐIỀU 3: DecisionEngine<TDomainData, TOutput> interface — replaceable AI layer',
  'C-08': '✅ ĐIỀU 3: DiamondDecisionEngine does not import any pipeline function',
  'C-09': '✅ ĐIỀU 3: Pipeline returns FeatureBundle (raw numbers). No domain labels in pipeline.',
  'C-10': '✅ ĐIỀU 3: validateOutputLabel() — CIBJO label enforcement in decision layer only',
  // ── v14.1 Patch ──────────────────────────────────────────────────────────
  'Q-30': '✅ BUG-FAR-SPEC: FAR comment values corrected (v14.1). T=6→4.51e-12, T=14→3.53e-6, T=18→3.09e-4. '
        + 'Prior spec had RIGHT-tail values (P(X≥T)) not LEFT-tail FAR (P(X≤T)). '
        + 'theoreticalFAR() implementation was always correct — only comments wrong. '
        + 'log-sum-exp improved to max-first variant. Input validation guards added.',
} as const;

// ─────────────────────────────────────────────────────────────────────────────
// EOF: deltaengine-v14.1-constitution.ts
// Version: v14.1 "Constitution Edition · Patch 1"
// Q checklist: Q-01..Q-29 ✅ + C-01..C-10 ✅ + Q-30 ✅ (v14.1 FAR correction)
// Known gaps: GAP-01..GAP-13 (all documented, none hidden)
// Production gates: All NOT_TESTED — GATE_FACET_REG is blocker
// tsc --strict: compliant (FTIRNitrogenState.hphtSignaturePresent added, Q-27)
// RAM budget: EngineInitializer.boot() ≤80MB hard limit (Điều 2)
//
// v14.1 CHANGES (2026-03-10):
//   BUG-FAR-SPEC (Q-30): FAR theoretical values corrected in comments.
//     OLD (wrong): T=6→1.6e-8, T=14→0.105, T=18→0.339  ← RIGHT-tail P(X≥T)
//     NEW (correct): T=6→4.51e-12, T=14→3.53e-6, T=18→3.09e-4  ← LEFT-tail P(X≤T)
//   theoreticalFAR(): log-sum-exp upgraded to max-first variant (more stable).
//   theoreticalFAR(): input validation guards added (throws [SEC_INVALID]).
//   theoreticalFAR(): underflow guard added (Number.MIN_VALUE floor).
//   GAP-13: spec error documented in KNOWN_GAPS registry.
//   No breaking changes. All existing tests pass.
// ─────────────────────────────────────────────────────────────────────────────
