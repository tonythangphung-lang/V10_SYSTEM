// ============================================================
// Phase01Engine_V3.7_FINAL.ts
// IntelGrade V10 – PHASE 01 CORE ENGINE
// Deterministic • Offline • Topology-Preserving
// ------------------------------------------------------------
// PURPOSE:
// Phase 01 does NOT read answers.
// Phase 01 decides whether an image DESERVES to be read,
// while preserving handwritten strokes at all cost.
// ============================================================

export type RiskLevel = 'LOW' | 'MEDIUM' | 'HIGH' | 'UNCERTAIN';

export type RoutingDecision =
  | 'SIMPLE_OCR'
  | 'GRID_PUNCH_REQUIRED'
  | 'DIRECT_REASONING'
  | 'REJECT_UNCERTAIN';

export interface Phase01Output {
  signal_metrics: any;
  routing_decision: RoutingDecision;
  risk_level: RiskLevel;
  writer_fingerprint: number[];
  debug_bundle: any;
}

export class Phase01Engine {
  private width: number;
  private height: number;
  private gray: Float32Array;
  private ghostMask: Uint8Array;

  constructor(image: ImageData) {
    this.width = image.width;
    this.height = image.height;
    this.gray = this.toGrayscale(image);
    this.ghostMask = new Uint8Array(this.gray.length);
  }

  // ============================================================
  // ENTRY POINT
  // ============================================================
  run(): Phase01Output {
    const signal = this.evaluateSignal();
    const gridStats = this.topologyPreservingGridPunch();
    const risk = this.calibrateUncertainty(signal, gridStats);
    const routing = this.route(signal, risk);

    const debug = this.buildDebugBundle(signal, gridStats, risk, routing);

    return {
      signal_metrics: {
        ...signal,
        ghostCount: gridStats.ghostCount,
        skewVariance: this.variance(gridStats.skewMap),
      },
      routing_decision: routing,
      risk_level: risk,
      writer_fingerprint: this.generateFingerprint(signal),
      debug_bundle: debug,
    };
  }

  // ============================================================
  // GRAYSCALE CONVERSION (DETERMINISTIC)
  // ============================================================
  private toGrayscale(image: ImageData): Float32Array {
    const g = new Float32Array(image.width * image.height);
    for (let i = 0; i < g.length; i++) {
      const r = image.data[i * 4];
      const gr = image.data[i * 4 + 1];
      const b = image.data[i * 4 + 2];
      g[i] = 0.299 * r + 0.587 * gr + 0.114 * b;
    }
    return g;
  }

  // ============================================================
  // V3.4 – SKEW-AWARE TILE PROJECTION
  // ============================================================
  private estimateLocalSkew(x0: number, y0: number, size: number): number {
    const angles = [-6, -3, 0, 3, 6];
    let bestAngle = 0;
    let bestScore = -Infinity;

    for (const a of angles) {
      const score = this.projectionSharpness(x0, y0, size, a);
      if (score > bestScore) {
        bestScore = score;
        bestAngle = a;
      }
    }
    return bestAngle;
  }

  private projectionSharpness(
    x0: number,
    y0: number,
    size: number,
    angleDeg: number
  ): number {
    const angle = (angleDeg * Math.PI) / 180;
    const bins = new Float32Array(size);

    for (let y = 0; y < size; y++) {
      for (let x = 0; x < size; x++) {
        const xx = x0 + x;
        const yy = y0 + y;
        if (xx < 0 || yy < 0 || xx >= this.width || yy >= this.height) continue;

        const idx = yy * this.width + xx;
        const proj = Math.floor(x * Math.cos(angle) + y * Math.sin(angle));
        if (proj >= 0 && proj < bins.length) {
          bins[proj] += 255 - this.gray[idx];
        }
      }
    }

    let max = 0;
    let mean = 0;
    for (const v of bins) {
      max = Math.max(max, v);
      mean += v;
    }
    mean /= bins.length;
    return max - mean;
  }

  // ============================================================
  // V3.3 – TOPOLOGY-PRESERVING GRID PUNCH
  // ============================================================
  private topologyPreservingGridPunch() {
    const tileSize = 50;
    const stride = this.adaptiveStride();
    let ghostCount = 0;
    const skewMap: number[] = [];

    for (let y = 0; y < this.height; y += stride) {
      for (let x = 0; x < this.width; x += stride) {
        const skew = this.estimateLocalSkew(x, y, tileSize);
        skewMap.push(skew);

        for (let ty = 1; ty < tileSize - 1; ty++) {
          for (let tx = 1; tx < tileSize - 1; tx++) {
            const xx = x + tx;
            const yy = y + ty;
            if (xx <= 0 || yy <= 0 || xx >= this.width - 1 || yy >= this.height - 1)
              continue;

            const i = yy * this.width + xx;
            if (this.gray[i] < 200) {
              const ortho = this.countOrthogonalNeighbors(i);
              const diag = this.countDiagonalNeighbors(i);

              // Grid pixel: exactly 2 orthogonal neighbors, no diagonal continuity
              if (ortho === 2 && diag === 0) {
                this.ghostMask[i] = 1;
                ghostCount++;
              }
            }
          }
        }
      }
    }

    return { ghostCount, skewMap };
  }

  private countOrthogonalNeighbors(i: number): number {
    const w = this.width;
    let c = 0;
    if (this.gray[i - 1] < 200) c++;
    if (this.gray[i + 1] < 200) c++;
    if (this.gray[i - w] < 200) c++;
    if (this.gray[i + w] < 200) c++;
    return c;
  }

  private countDiagonalNeighbors(i: number): number {
    const w = this.width;
    let c = 0;
    if (this.gray[i - w - 1] < 200) c++;
    if (this.gray[i - w + 1] < 200) c++;
    if (this.gray[i + w - 1] < 200) c++;
    if (this.gray[i + w + 1] < 200) c++;
    return c;
  }

  // ============================================================
  // V3.6 – ADAPTIVE STRIDE (PERFORMANCE)
  // ============================================================
  private adaptiveStride(): number {
    let ink = 0;
    for (const g of this.gray) if (g < 180) ink++;
    const ratio = ink / this.gray.length;

    if (ratio < 0.02) return 80;
    if (ratio > 0.08) return 20;
    return 40;
  }

  // ============================================================
  // SIGNAL EVALUATION (QUANTITATIVE)
  // ============================================================
  private evaluateSignal() {
    let ink = 0;
    let mean = 0;

    for (const g of this.gray) {
      mean += g;
      if (g < 180) ink++;
    }
    mean /= this.gray.length;

    return {
      inkDensity: ink / this.gray.length,
      brightnessMean: mean,
    };
  }

  // ============================================================
  // V3.5 – UNCERTAINTY CALIBRATION
  // ============================================================
  private calibrateUncertainty(signal: any, grid: any): RiskLevel {
    if (signal.inkDensity < 0.005) return 'UNCERTAIN';
    if (grid.ghostCount === 0) return 'UNCERTAIN';
    if (signal.inkDensity > 0.15) return 'HIGH';
    return 'LOW';
  }

  // ============================================================
  // ROUTING DECISION (PHASE 01 BOUNDARY)
  // ============================================================
  private route(signal: any, risk: RiskLevel): RoutingDecision {
    if (risk === 'UNCERTAIN') return 'REJECT_UNCERTAIN';
    if (signal.inkDensity < 0.05) return 'SIMPLE_OCR';
    return 'GRID_PUNCH_REQUIRED';
  }

  // ============================================================
  // FINGERPRINT (PHASE 01 LEVEL – NO ID CLAIM)
  // ============================================================
  private generateFingerprint(signal: any): number[] {
    return [
      signal.inkDensity,
      signal.brightnessMean,
    ];
  }

  // ============================================================
  // V3.7 – DEBUG BUNDLE (AUDITABLE & TRACEABLE)
  // ============================================================
  private buildDebugBundle(
    signal: any,
    grid: any,
    risk: RiskLevel,
    routing: RoutingDecision
  ) {
    const decisionTrace: string[] = [];

    if (signal.inkDensity < 0.005)
      decisionTrace.push('inkDensity < 0.005 → UNCERTAIN');
    else decisionTrace.push('inkDensity OK');

    if (grid.ghostCount === 0)
      decisionTrace.push('grid NOT detected');
    else decisionTrace.push('grid detected');

    decisionTrace.push(`risk = ${risk}`);
    decisionTrace.push(`routing = ${routing}`);

    const snapshot = {
      inkDensity: signal.inkDensity,
      brightnessMean: signal.brightnessMean,
      ghostCount: grid.ghostCount,
      skewVariance: this.variance(grid.skewMap),
    };

    return {
      metrics_snapshot: snapshot,
      decision_trace: decisionTrace,
      uncertainty_evidence: {
        lowInk: signal.inkDensity < 0.005,
        gridMissing: grid.ghostCount === 0,
        skewUnstable: snapshot.skewVariance > 4,
      },
      debug_hash: this.simpleHash(
        JSON.stringify(snapshot) + decisionTrace.join('|')
      ),
    };
  }

  // ============================================================
  // UTILITIES
  // ============================================================
  private variance(arr: number[]): number {
    if (arr.length === 0) return 0;
    const mean = arr.reduce((a, b) => a + b, 0) / arr.length;
    return (
      arr.reduce((s, v) => s + (v - mean) * (v - mean), 0) / arr.length
    );
  }

  private simpleHash(s: string): string {
    let h = 0;
    for (let i = 0; i < s.length; i++) {
      h = (h << 5) - h + s.charCodeAt(i);
      h |= 0;
    }
    return `H${Math.abs(h)}`;
  }
}
