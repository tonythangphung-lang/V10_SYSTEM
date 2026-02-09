/* ============================================================
 Phase01Engine_V3.9_LOCKABLE.ts
 ------------------------------------------------------------
 PURPOSE:
   Phase 01 – Signal Gatekeeper for Handwritten Exam Images
   - Preserve handwriting topology at all cost
   - Quantify image signal quality
   - Decide routing, NOT understanding content
   - Deterministic, offline, reproducible

 AUTHOR:
   Tri Tam V17 – Phase 01 Lock Candidate

 STATUS:
   V3.9 – LOCKABLE (Subject to Council Audit)

 ============================================================ */

///////////////////////
// BASIC TYPES
///////////////////////

export type RoutingDecision =
  | "REJECT_NO_SIGNAL"
  | "SAFE_NO_GRID_SIMPLE_OCR"
  | "GRID_PRESENT_SIMPLE_OCR"
  | "GRID_PUNCH_REQUIRED"
  | "HIGH_SKEW_COMPLEX_REASONING"
  | "UNCERTAIN_HUMAN_REVIEW";

export type RiskLevel = "LOW" | "MEDIUM" | "HIGH" | "UNCERTAIN";

export interface Phase01Result {
  signal_metrics: SignalMetrics;
  routing_decision: RoutingDecision;
  risk_level: RiskLevel;
  writer_fingerprint: number[];
  debug_bundle?: DebugBundle;
}

///////////////////////
// IMAGE REPRESENTATION
///////////////////////

export interface GrayImage {
  width: number;
  height: number;
  data: Uint8ClampedArray; // grayscale [0..255]
}

///////////////////////
// METRICS
///////////////////////

export interface SignalMetrics {
  inkDensity: number;
  strokeContinuity: number;
  gridLineRatio: number;
  gridConsistency: number;
  ghostPixelRatio: number;
  skewMean: number;
  skewVariance: number;
  blurEstimate: number;
  brightnessMean: number;
  localContrast: number;
}

///////////////////////
// DEBUG & AUDIT
///////////////////////

export interface DebugBundle {
  decision_trace: string[];
  uncertainty_evidence: Record<string, number>;
  checksum: string;
}

///////////////////////
// CORE ENGINE
///////////////////////

export class Phase01EngineV39 {
  private trace: string[] = [];

  run(img: GrayImage, debug: boolean = true): Phase01Result {
    this.trace = [];

    // 1. SIGNAL EVALUATION
    const metrics = this.evaluateSignal(img);

    // 2. GRID TOPOLOGY ANALYSIS
    const gridInfo = this.analyzeGridTopology(img, metrics);

    // 3. TOPOLOGY-PRESERVING GRID PUNCH (LOGICAL ONLY)
    const ghostRatio = gridInfo.ghostPixelRatio;

    // 4. WRITER FINGERPRINT
    const fingerprint = this.extractWriterFingerprint(metrics);

    // 5. UNCERTAINTY CALIBRATION
    const risk = this.calibrateRisk(metrics, gridInfo);

    // 6. ROUTING DECISION
    const routing = this.route(metrics, gridInfo, risk);

    const result: Phase01Result = {
      signal_metrics: {
        ...metrics,
        ghostPixelRatio: ghostRatio,
      },
      routing_decision: routing,
      risk_level: risk,
      writer_fingerprint: fingerprint,
    };

    if (debug) {
      result.debug_bundle = {
        decision_trace: this.trace.slice(),
        uncertainty_evidence: this.collectUncertaintyEvidence(metrics, gridInfo),
        checksum: this.simpleChecksum(metrics, routing),
      };
    }

    return result;
  }

  ///////////////////////
  // SIGNAL EVALUATION
  ///////////////////////

  private evaluateSignal(img: GrayImage): SignalMetrics {
    const total = img.width * img.height;
    let ink = 0;
    let brightnessSum = 0;

    for (let i = 0; i < img.data.length; i++) {
      const v = img.data[i];
      brightnessSum += v;
      if (v < 180) ink++;
    }

    const inkDensity = ink / total;
    this.trace.push(`inkDensity=${inkDensity.toFixed(4)}`);

    const brightnessMean = brightnessSum / total;
    const localContrast = this.estimateLocalContrast(img);
    const blurEstimate = this.estimateBlur(img);

    const { skewMean, skewVariance } = this.estimateSkew(img);
    const strokeContinuity = this.estimateStrokeContinuity(img);

    return {
      inkDensity,
      strokeContinuity,
      gridLineRatio: 0,       // placeholder – filled later
      gridConsistency: 0,     // placeholder – filled later
      ghostPixelRatio: 0,     // placeholder – filled later
      skewMean,
      skewVariance,
      blurEstimate,
      brightnessMean,
      localContrast,
    };
  }

  ///////////////////////
  // GRID TOPOLOGY
  ///////////////////////

  private analyzeGridTopology(
    img: GrayImage,
    metrics: SignalMetrics
  ): {
    gridPresent: boolean;
    gridLineRatio: number;
    gridConsistency: number;
    ghostPixelRatio: number;
  } {
    let horizontal = 0;
    let vertical = 0;
    let intersections = 0;

    const w = img.width;
    const h = img.height;
    const d = img.data;

    for (let y = 1; y < h - 1; y++) {
      for (let x = 1; x < w - 1; x++) {
        const idx = y * w + x;
        const v = d[idx];
        if (v > 200) continue;

        const up = d[idx - w] < 200;
        const down = d[idx + w] < 200;
        const left = d[idx - 1] < 200;
        const right = d[idx + 1] < 200;

        const ortho = [up, down, left, right].filter(Boolean).length;

        if (ortho === 2 && ((up && down) || (left && right))) {
          if (up && down) vertical++;
          if (left && right) horizontal++;
        }

        if (ortho >= 3) intersections++;
      }
    }

    const gridLineRatio = (horizontal + vertical) / (w * h);
    const gridConsistency =
      intersections > 0 ? (horizontal + vertical) / intersections : 0;

    const ghostPixelRatio =
      gridLineRatio > 0.002 && metrics.strokeContinuity > 0.4
        ? gridLineRatio * 0.8
        : 0;

    this.trace.push(
      `gridLineRatio=${gridLineRatio.toFixed(4)}, gridConsistency=${gridConsistency.toFixed(3)}`
    );

    metrics.gridLineRatio = gridLineRatio;
    metrics.gridConsistency = gridConsistency;

    return {
      gridPresent: gridLineRatio > 0.001,
      gridLineRatio,
      gridConsistency,
      ghostPixelRatio,
    };
  }

  ///////////////////////
  // FINGERPRINT
  ///////////////////////

  private extractWriterFingerprint(m: SignalMetrics): number[] {
    return [
      m.inkDensity,
      m.strokeContinuity,
      m.skewMean,
      m.skewVariance,
      m.localContrast,
      m.blurEstimate,
      m.brightnessMean,
      m.gridLineRatio,
    ];
  }

  ///////////////////////
  // UNCERTAINTY
  ///////////////////////

  private calibrateRisk(
    m: SignalMetrics,
    grid: { gridPresent: boolean; gridConsistency: number }
  ): RiskLevel {
    if (m.inkDensity < 0.003) return "UNCERTAIN";
    if (m.blurEstimate > 0.7) return "HIGH";
    if (Math.abs(m.skewMean) > 7) return "HIGH";
    if (!grid.gridPresent && m.strokeContinuity > 0.5) return "LOW";
    if (grid.gridPresent && grid.gridConsistency < 0.5) return "MEDIUM";
    return "LOW";
  }

  ///////////////////////
  // ROUTING
  ///////////////////////

  private route(
    m: SignalMetrics,
    grid: { gridPresent: boolean; ghostPixelRatio: number },
    risk: RiskLevel
  ): RoutingDecision {
    if (m.inkDensity < 0.003) return "REJECT_NO_SIGNAL";

    if (!grid.gridPresent && risk === "LOW") {
      return "SAFE_NO_GRID_SIMPLE_OCR";
    }

    if (grid.gridPresent && grid.ghostPixelRatio > 0.001 && risk !== "HIGH") {
      return "GRID_PUNCH_REQUIRED";
    }

    if (Math.abs(m.skewMean) > 5) {
      return "HIGH_SKEW_COMPLEX_REASONING";
    }

    if (risk === "UNCERTAIN") {
      return "UNCERTAIN_HUMAN_REVIEW";
    }

    return "GRID_PRESENT_SIMPLE_OCR";
  }

  ///////////////////////
  // HELPERS
  ///////////////////////

  private estimateLocalContrast(img: GrayImage): number {
    let acc = 0;
    const w = img.width;
    const h = img.height;
    const d = img.data;

    for (let y = 1; y < h; y++) {
      for (let x = 1; x < w; x++) {
        const i = y * w + x;
        acc += Math.abs(d[i] - d[i - 1]);
      }
    }
    return acc / (w * h * 255);
  }

  private estimateBlur(img: GrayImage): number {
    // variance of Laplacian proxy
    let sum = 0;
    let sumSq = 0;
    const w = img.width;
    const h = img.height;
    const d = img.data;

    for (let y = 1; y < h - 1; y++) {
      for (let x = 1; x < w - 1; x++) {
        const i = y * w + x;
        const lap =
          4 * d[i] -
          d[i - 1] -
          d[i + 1] -
          d[i - w] -
          d[i + w];
        sum += lap;
        sumSq += lap * lap;
      }
    }
    const mean = sum / (w * h);
    const variance = sumSq / (w * h) - mean * mean;
    return Math.min(1, 1 / (variance + 1));
  }

  private estimateSkew(img: GrayImage): { skewMean: number; skewVariance: number } {
    // simple projection-based skew proxy
    const rows = img.height;
    const w = img.width;
    const d = img.data;

    const centers: number[] = [];
    for (let y = 0; y < rows; y++) {
      let sumX = 0;
      let count = 0;
      for (let x = 0; x < w; x++) {
        if (d[y * w + x] < 180) {
          sumX += x;
          count++;
        }
      }
      if (count > 0) centers.push(sumX / count);
    }

    if (centers.length < 2) return { skewMean: 0, skewVariance: 0 };

    const slopes: number[] = [];
    for (let i = 1; i < centers.length; i++) {
      slopes.push(centers[i] - centers[i - 1]);
    }

    const mean =
      slopes.reduce((a, b) => a + b, 0) / slopes.length;
    const variance =
      slopes.reduce((a, b) => a + (b - mean) ** 2, 0) /
      slopes.length;

    return { skewMean: mean, skewVariance: variance };
  }

  private estimateStrokeContinuity(img: GrayImage): number {
    let connected = 0;
    let total = 0;
    const w = img.width;
    const h = img.height;
    const d = img.data;

    for (let y = 1; y < h - 1; y++) {
      for (let x = 1; x < w - 1; x++) {
        const i = y * w + x;
        if (d[i] < 180) {
          total++;
          if (
            d[i - 1] < 180 ||
            d[i + 1] < 180 ||
            d[i - w] < 180 ||
            d[i + w] < 180
          ) {
            connected++;
          }
        }
      }
    }
    return total > 0 ? connected / total : 0;
  }

  private collectUncertaintyEvidence(
    m: SignalMetrics,
    grid: { gridLineRatio: number }
  ): Record<string, number> {
    return {
      inkDensity: m.inkDensity,
      blurEstimate: m.blurEstimate,
      skewMean: m.skewMean,
      gridLineRatio: grid.gridLineRatio,
    };
  }

  private simpleChecksum(
    m: SignalMetrics,
    r: RoutingDecision
  ): string {
    const s =
      JSON.stringify(m) + "|" + r;
    let hash = 0;
    for (let i = 0; i < s.length; i++) {
      hash = (hash * 31 + s.charCodeAt(i)) >>> 0;
    }
    return hash.toString(16);
  }
}
