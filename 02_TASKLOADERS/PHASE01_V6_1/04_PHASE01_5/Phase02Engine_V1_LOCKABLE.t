/* ============================================================
 Phase02Engine_V1_LOCKABLE.ts
 ------------------------------------------------------------
 ROLE:
   Phase 02 – Signal Stabilization & Trust Preparation

 PRINCIPLES:
   - DO NOT reconstruct strokes
   - DO NOT modify topology
   - DO NOT beautify image
   - ONLY measure, normalize measurement space, and label stability

 DEPENDS ON:
   Output of Phase01Engine (admission already decided)

 AUTHOR:
   Tri Tam V17

 STATUS:
   V1 – Lockable Architecture (Phase 02 Entry Point)
 ============================================================ */

////////////////////////
// BASIC TYPES
////////////////////////

export interface GrayImage {
  width: number;
  height: number;
  data: Uint8ClampedArray; // grayscale [0..255]
}

export type ConfidenceBound = "LOW" | "MEDIUM" | "HIGH";

export interface Phase02Result {
  normalized_measure_space: NormalizedMeasureSpace;
  stroke_stability_map: Float32Array;
  writer_stability_vector: number[];
  confidence_bound: ConfidenceBound;
  audit_log: AuditLog;
}

////////////////////////
// NORMALIZED SPACE
////////////////////////

export interface NormalizedMeasureSpace {
  brightnessScale: number;
  contrastScale: number;
  referenceMean: number;
}

////////////////////////
// AUDIT
////////////////////////

export interface AuditLog {
  steps: string[];
  checksum: string;
}

////////////////////////
// ENGINE
////////////////////////

export class Phase02Engine {
  private audit: string[] = [];

  run(img: GrayImage): Phase02Result {
    this.audit = [];

    // A. NORMALIZE MEASUREMENT SPACE (NO PIXEL MOVE)
    const norm = this.normalizeMeasurementSpace(img);

    // B. STROKE STABILITY MAP
    const stabilityMap = this.computeStrokeStability(img);

    // C. WRITER STABILITY VECTOR
    const writerVector = this.computeWriterStability(
      img,
      stabilityMap
    );

    // D. CONFIDENCE BOUND
    const confidence = this.estimateConfidence(
      stabilityMap,
      writerVector
    );

    const result: Phase02Result = {
      normalized_measure_space: norm,
      stroke_stability_map: stabilityMap,
      writer_stability_vector: writerVector,
      confidence_bound: confidence,
      audit_log: {
        steps: this.audit.slice(),
        checksum: this.checksum(norm, writerVector, confidence),
      },
    };

    return result;
  }

  ////////////////////////
  // A. NORMALIZATION
  ////////////////////////

  private normalizeMeasurementSpace(
    img: GrayImage
  ): NormalizedMeasureSpace {
    let sum = 0;
    let sumSq = 0;
    const n = img.width * img.height;

    for (let i = 0; i < img.data.length; i++) {
      const v = img.data[i];
      sum += v;
      sumSq += v * v;
    }

    const mean = sum / n;
    const variance = sumSq / n - mean * mean;
    const std = Math.sqrt(Math.max(variance, 1));

    // These are scaling factors only – image not modified
    const brightnessScale = 128 / mean;
    const contrastScale = 64 / std;

    this.audit.push(
      `normalize: mean=${mean.toFixed(
        1
      )}, std=${std.toFixed(1)}`
    );

    return {
      brightnessScale,
      contrastScale,
      referenceMean: mean,
    };
  }

  ////////////////////////
  // B. STROKE STABILITY
  ////////////////////////

  private computeStrokeStability(
    img: GrayImage
  ): Float32Array {
    const w = img.width;
    const h = img.height;
    const d = img.data;

    const stability = new Float32Array(w * h);

    for (let y = 1; y < h - 1; y++) {
      for (let x = 1; x < w - 1; x++) {
        const i = y * w + x;
        const v = d[i];

        if (v > 180) {
          stability[i] = 0;
          continue;
        }

        let neighbors = 0;
        let aligned = 0;

        const up = d[i - w] < 180;
        const down = d[i + w] < 180;
        const left = d[i - 1] < 180;
        const right = d[i + 1] < 180;

        neighbors =
          (up ? 1 : 0) +
          (down ? 1 : 0) +
          (left ? 1 : 0) +
          (right ? 1 : 0);

        if (up && down) aligned++;
        if (left && right) aligned++;

        // Stability ∈ [0,1]
        stability[i] =
          0.5 * (neighbors / 4) +
          0.5 * (aligned / 2);
      }
    }

    this.audit.push("stroke_stability_map computed");

    return stability;
  }

  ////////////////////////
  // C. WRITER STABILITY
  ////////////////////////

  private computeWriterStability(
    img: GrayImage,
    stability: Float32Array
  ): number[] {
    let stableInk = 0;
    let totalInk = 0;

    let stabilitySum = 0;
    let stabilityVar = 0;

    for (let i = 0; i < img.data.length; i++) {
      if (img.data[i] < 180) {
        totalInk++;
        stabilitySum += stability[i];
      }
    }

    const meanStability =
      totalInk > 0 ? stabilitySum / totalInk : 0;

    for (let i = 0; i < img.data.length; i++) {
      if (img.data[i] < 180) {
        const diff = stability[i] - meanStability;
        stabilityVar += diff * diff;
      }
    }

    const varStability =
      totalInk > 0 ? stabilityVar / totalInk : 0;

    // Proxy for stroke thickness consistency
    stableInk = stability.filter((v) => v > 0.6).length;
    const thicknessConsistency =
      totalInk > 0 ? stableInk / totalInk : 0;

    this.audit.push(
      `writer_stability: mean=${meanStability.toFixed(
        3
      )}, var=${varStability.toFixed(3)}`
    );

    return [
      meanStability,
      varStability,
      thicknessConsistency,
      totalInk / (img.width * img.height),
    ];
  }

  ////////////////////////
  // D. CONFIDENCE
  ////////////////////////

  private estimateConfidence(
    stability: Float32Array,
    writerVec: number[]
  ): ConfidenceBound {
    const meanStability = writerVec[0];
    const varStability = writerVec[1];

    if (meanStability < 0.25) return "LOW";
    if (meanStability > 0.55 && varStability < 0.05)
      return "HIGH";
    return "MEDIUM";
  }

  ////////////////////////
  // CHECKSUM
  ////////////////////////

  private checksum(
    norm: NormalizedMeasureSpace,
    vec: number[],
    conf: ConfidenceBound
  ): string {
    const s =
      JSON.stringify(norm) +
      "|" +
      vec.join(",") +
      "|" +
      conf;

    let h = 0;
    for (let i = 0; i < s.length; i++) {
      h = (h * 31 + s.charCodeAt(i)) >>> 0;
    }
    return h.toString(16);
  }
}
