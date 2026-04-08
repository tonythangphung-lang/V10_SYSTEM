# PROMPT: IMPLEMENT WOOD-DEFECT-01 (PatchHash Anomaly Detection)

## [1] HEADER

```yaml
task: implement WoodDefectDetector for burr/scratch/dent detection using PatchHash anomaly
target_files:
  - src/wood/WoodDefectDetector.ts
  - src/wood/WoodIndustrialConfig.ts
  - src/__tests__/wood/WoodDefectDetector.test.ts
target_tcs: TC-WOOD-DEFECT-01 .. TC-WOOD-DEFECT-05 (must all pass)
priority: HIGH (critical for wood industrial domain)
constraints:
  - NO `new Float32Array` or any `new TypedArray` inside hot-path (use Nexus05BufferPool)
  - MUST import from existing pipeline: computePatchHash or computeStructureTensor (reuse)
  - DomainConfig pattern: WoodIndustrialConfig extends DomainConfig
  - Output must be frozen (Object.freeze) and contain only raw numbers (no domain labels)
  - Decision layer (if any) must NOT import pipeline functions – but this is pure detection, not decision
[2] TOÁN HỌC / THUẬT TOÁN
PatchHash Anomaly Score – reuse existing PatchHash from diamond pipeline but adapt to wood.

Given:

Input image: 512×512 grayscale (Float32Array normalized 0..1)

Grid: 8×8 patches, each patch = 64×64 pixels

Reference zone: top‑left 2×2 patches (indices 0,1,8,9) assumed defect‑free

Algorithm:

Compute mean intensity per patch (I_mean[patch_idx])

Compute roughness R(p) = standard deviation of high‑pass filtered patch (Gaussian blur subtract, sigma=1.0)

Reference values from reference zone:

μ_ref = mean(I_mean of ref patches)

σ_ref = std(I_mean of ref patches)

R_ref = mean(R of ref patches)

σ_R = std(R of ref patches)

Anomaly score for each patch:

text
A(p) = |I_mean(p) - μ_ref| / (σ_ref + 1e-6)  +  |R(p) - R_ref| / (σ_R + 1e-6)
Defect classification (thresholds from WCS v4.0 ESTIMATE, will be calibrated):

A(p) > 2.5 → defectType = 1 (burr/heavy scratch)

1.8 < A(p) ≤ 2.5 → defectType = 2 (light scratch/dent)

else → defectType = 0 (normal)

Important: If reference zone itself contains defects (unlikely but possible), fallback to using entire image mean+std as reference, but raise warning.

[3] INTERFACE (TypeScript)
typescript
// src/wood/WoodIndustrialConfig.ts
import { DomainConfig } from '../core/DomainConfig';

export interface WoodIndustrialConfig extends DomainConfig {
  domain: 'wood_industrial';
  patchSizePx: 64;          // fixed
  gridDim: 8;               // 8x8 patches
  anomalyThresholdHeavy: number;   // 2.5 (ESTIMATE)
  anomalyThresholdLight: number;   // 1.8 (ESTIMATE)
  referenceZoneIndices: number[];  // [0,1,8,9] (top-left 2x2)
  highPassSigma: number;           // 1.0 for roughness
}

// Default config (must be frozen)
export const WoodIndustrialConfigDefault: WoodIndustrialConfig = Object.freeze({
  domain: 'wood_industrial',
  patchSizePx: 64,
  gridDim: 8,
  anomalyThresholdHeavy: 2.5,
  anomalyThresholdLight: 1.8,
  referenceZoneIndices: [0, 1, 8, 9],
  highPassSigma: 1.0,
  // DomainConfig required fields:
  sigmaDerivative: 0.7,      // not used but required
  sigmaIntegration: 2.0,
  cohThreshold: 0.4,
  cohMinTrace: 0.1,
  roiSizePx: 512,
  featureDescription: 'PatchHash anomaly for wood defects'
});
typescript
// src/wood/WoodDefectDetector.ts
import { Nexus05BufferPool } from '../pool/Nexus05BufferPool';
import { WoodIndustrialConfig } from './WoodIndustrialConfig';

export interface SurfaceDefectReport {
  defectMask: Uint8Array;        // length 64, values 0=normal,1=burr/heavy,2=light scratch/dent
  anomalyScores: Float32Array;   // length 64, raw A(p) values
  warningZones: number[];        // patch indices where A(p) > anomalyThresholdLight
  suggestedAction: 'reject' | 'inspect' | 'pass';
  // metadata
  referenceUsed: number[];       // which patch indices were used as reference
  method: 'patchhash_anomaly';
}

export class WoodDefectDetector {
  private pool: Nexus05BufferPool;
  private config: WoodIndustrialConfig;

  constructor(config?: WoodIndustrialConfig) {
    this.config = config ?? WoodIndustrialConfigDefault;
    this.pool = Nexus05BufferPool.getInstance();
    // Ensure pool has registered buffers for 64 patches (each buffer size = patchSizePx*patchSizePx)
    // We'll borrow per call, no pre-allocation of per-patch buffers here.
  }

  /**
   * Main detection function.
   * @param grayImage Float32Array of length 512*512, normalized 0..1, row-major.
   * @returns SurfaceDefectReport (frozen)
   */
  detectSurfaceDefects(grayImage: Float32Array): SurfaceDefectReport {
    // 1. Borrow temporary buffers from pool (e.g., for patch means and roughness)
    // 2. Compute I_mean and R for each patch
    // 3. Determine reference statistics from referenceZoneIndices
    // 4. Compute anomaly scores
    // 5. Classify defects
    // 6. Build report and freeze
    // 7. Release all borrowed buffers in finally block
  }

  // Helper: compute mean of a 64x64 patch from grayImage
  private computePatchMean(grayImage: Float32Array, patchRow: number, patchCol: number): number { ... }

  // Helper: compute roughness (std of high-pass filtered patch)
  private computePatchRoughness(grayImage: Float32Array, patchRow: number, patchCol: number, sigma: number): number { ... }
}
[4] TEST SPEC
Create src/__tests__/wood/WoodDefectDetector.test.ts with the following TCs. Use synthetic images (generated programmatically) for now.

TC ID	Test name	Input generation	Expected output
TC-WOOD-DEFECT-01	normal uniform wood	512×512 all pixels = 0.5 (uniform gray)	defectMask all 0, anomalyScores all < 1.8, suggestedAction = 'pass'
TC-WOOD-DEFECT-02	burr (bright rough patch)	Set patch at (row=2,col=3) to random noise + mean 0.8	defectMask[2*8+3] = 1, anomalyScore > 2.5, warningZones includes that index
TC-WOOD-DEFECT-03	scratch across 3 patches	Simulate a dark line across patches (4,2), (4,3), (4,4)	Those three patches have defectType = 2 (light scratch), anomalyScore between 1.8 and 2.5
TC-WOOD-DEFECT-04	dent (dark smooth patch)	Patch at (5,5) set to mean 0.3, no extra roughness	defectType = 2, anomalyScore between 1.8 and 2.5
TC-WOOD-DEFECT-05	illumination change robustness	Same as TC-01 but multiply entire image by 0.8 (darker)	anomalyScores unchanged within ±0.2 (because reference zone also darkens)
Additional required TC (implicit):

TC-POOL-INTEGRATION: ensure no buffer leaks (pool.currentBorrows == 0 after detectSurfaceDefects returns)

[5] VERIFY
bash
# Run specific tests
npm run test -- --testNamePattern "WOOD-DEFECT"

# Expected output:
# PASS  src/__tests__/wood/WoodDefectDetector.test.ts
#   TC-WOOD-DEFECT-01 ✓ (5 ms)
#   TC-WOOD-DEFECT-02 ✓ (8 ms)
#   TC-WOOD-DEFECT-03 ✓ (7 ms)
#   TC-WOOD-DEFECT-04 ✓ (6 ms)
#   TC-WOOD-DEFECT-05 ✓ (9 ms)
#   TC-POOL-INTEGRATION ✓ (2 ms)

# Also run TypeScript check:
npx tsc --strict --noEmit
# Expected: 0 errors

# Check for no new TypedArray in hot-path:
grep -n "new Float32Array\|new Uint8Array\|new Int32Array" src/wood/WoodDefectDetector.ts
# Should return 0 matches (except maybe inside constructor which is init-time)
ADDITIONAL INSTRUCTIONS FOR CLAUDE
DO NOT rewrite from scratch – reuse existing computePatchHash or extractTopology if they exist; but if not, implement only what's needed.

Use Nexus05BufferPool – borrow Float32Array for temporary storage (patch means, roughness values). Example:

typescript
const patchMeans = this.pool.borrow('wood_patch_means', 64);
try {
  // compute
} finally {
  this.pool.release(patchMeans);
}
Register these buffer slots in EngineInitializer.boot() for wood domain.

No magic numbers – all constants must come from WoodIndustrialConfig.

Output must be frozen – Object.freeze(report).

No domain labels – the report contains only numbers and enums (0,1,2). No strings like "burr" inside the core output (allowed in suggestedAction).

Respect Điều 3 – This detector is not a decision engine; it's a feature extractor. It's allowed to import pipeline functions. But if you later create a WoodDecisionEngine, that one must NOT import pipeline.

Comments – Add // ESTIMATE for thresholds that are not empirically validated.

Self-verify – After implementation, run the tests and report results.

EXPECTED DELIVERABLES
src/wood/WoodIndustrialConfig.ts with frozen default config

src/wood/WoodDefectDetector.ts with full implementation

src/__tests__/wood/WoodDefectDetector.test.ts with all TCs passing

Update EngineInitializer.boot() to register required pool slots for wood domain (if not already)

Brief report: test results, any deviations, and estimated wall clock time for 1000 images batch

QUYỀN ĐÀO SÂU
You are allowed to add extra improvements:

Use Structure Tensor + coherence to detect oriented scratches more accurately.

Add adaptive reference zone selection if the default top-left contains defects (by checking variance).

Add illumination normalization before processing (e.g., histogram equalization per patch).

But these must not break the core TCs.

Start implementation now. Do not ask for clarification – use reasonable defaults.
