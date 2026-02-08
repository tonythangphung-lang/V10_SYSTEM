// DeltaEngineV2.ts
// IntelGrade V10 – Handwriting Identity Engine
// Trí Tâm 17 – Công nhân thực chiến

export class DeltaEngineV2 {
  // ===============================
  // PUBLIC API
  // ===============================

  calculateMetrics(imageData: ImageData) {
    const gray = this.toGrayscale(imageData.data);
    const binary = this.adaptiveBinarize(gray);
    const clean = this.removeGridLines(binary, imageData.width, imageData.height);

    const whiteSpaceEntropy = this.computeWhiteSpaceEntropy(clean);
    const gridLineInterference = this.computeGridLineInterference(binary, imageData.width, imageData.height);
    const edgeTransitions = this.computeEdgeTransitions(gray, imageData.width, imageData.height);

    return {
      inkDensity: this.computeInkDensity(clean),
      edgeTransitions,
      gridLineInterference,
      symbolFrequency: edgeTransitions,
      whiteSpaceEntropy,
      strokeConnectivity: this.computeStrokeConnectivity(clean, imageData.width, imageData.height),
      symmetryScore: this.computeVerticalSymmetry(clean, imageData.width, imageData.height),
      verticalAlignment: this.computeVerticalAlignment(clean, imageData.width, imageData.height),
      colorHistogram: { r: 0, g: 0, b: 0 },
      structuralComplexity: edgeTransitions * (1 + gridLineInterference)
    };
  }

  generateFingerprint(imageData: ImageData): string {
    const gray = this.toGrayscale(imageData.data);
    const binary = this.adaptiveBinarize(gray);
    const clean = this.removeGridLines(binary, imageData.width, imageData.height);

    const slantAngle = this.computeSlantAngle(clean, imageData.width, imageData.height);
    const strokeWidth = this.computeStrokeWidth(clean, imageData.width, imageData.height);

    const vector = this.l2Normalize([slantAngle, strokeWidth]);
    return btoa(JSON.stringify(vector));
  }

  compareFingerprints(f1: string, f2: string): number {
    const v1 = JSON.parse(atob(f1));
    const v2 = JSON.parse(atob(f2));

    let dot = 0;
    for (let i = 0; i < v1.length; i++) dot += v1[i] * v2[i];
    return Math.max(0, Math.min(1, dot));
  }

  // ===============================
  // IMAGE PREPROCESSING
  // ===============================

  private toGrayscale(data: Uint8ClampedArray): Uint8Array {
    const gray = new Uint8Array(data.length / 4);
    for (let i = 0; i < data.length; i += 4) {
      gray[i / 4] = (data[i] + data[i + 1] + data[i + 2]) / 3;
    }
    return gray;
  }

  private adaptiveBinarize(gray: Uint8Array): Uint8Array {
    const mean = gray.reduce((a, b) => a + b, 0) / gray.length;
    const out = new Uint8Array(gray.length);
    for (let i = 0; i < gray.length; i++) {
      out[i] = gray[i] < mean * 0.9 ? 1 : 0;
    }
    return out;
  }

  private removeGridLines(bin: Uint8Array, w: number, h: number): Uint8Array {
    const horiz = new Array(h).fill(0);
    const vert = new Array(w).fill(0);

    for (let y = 0; y < h; y++)
      for (let x = 0; x < w; x++)
        if (bin[y * w + x]) {
          horiz[y]++;
          vert[x]++;
        }

    const hThresh = Math.max(...horiz) * 0.6;
    const vThresh = Math.max(...vert) * 0.6;

    const out = bin.slice();

    for (let y = 0; y < h; y++)
      if (horiz[y] > hThresh)
        for (let x = 0; x < w; x++) out[y * w + x] = 0;

    for (let x = 0; x < w; x++)
      if (vert[x] > vThresh)
        for (let y = 0; y < h; y++) out[y * w + x] = 0;

    return out;
  }

  // ===============================
  // CORE METRICS
  // ===============================

  private computeWhiteSpaceEntropy(bin: Uint8Array): number {
    const total = bin.length;
    const white = bin.filter(v => v === 0).length;
    const pWhite = white / total;
    const pInk = 1 - pWhite;

    let entropy = 0;
    if (pWhite > 0) entropy -= pWhite * Math.log2(pWhite);
    if (pInk > 0) entropy -= pInk * Math.log2(pInk);
    return entropy;
  }

  private computeGridLineInterference(bin: Uint8Array, w: number, h: number): number {
    const horiz = new Array(h).fill(0);
    for (let y = 0; y < h; y++)
      for (let x = 0; x < w; x++)
        if (bin[y * w + x]) horiz[y]++;

    let peaks = 0;
    for (let i = 1; i < h - 1; i++) {
      if (horiz[i] > horiz[i - 1] && horiz[i] > horiz[i + 1]) peaks++;
    }
    return peaks / h;
  }

  private computeEdgeTransitions(gray: Uint8Array, w: number, h: number): number {
    let transitions = 0;
    for (let y = 0; y < h; y++)
      for (let x = 1; x < w; x++)
        if (gray[y * w + x] !== gray[y * w + x - 1]) transitions++;
    return transitions / (w * h);
  }

  private computeInkDensity(bin: Uint8Array): number {
    return bin.reduce((a, b) => a + b, 0) / bin.length;
  }

  private computeStrokeConnectivity(bin: Uint8Array, w: number, h: number): number {
    let connections = 0;
    for (let y = 1; y < h - 1; y++)
      for (let x = 1; x < w - 1; x++)
        if (bin[y * w + x]) {
          connections +=
            bin[(y - 1) * w + x] +
            bin[(y + 1) * w + x] +
            bin[y * w + x - 1] +
            bin[y * w + x + 1];
        }
    return connections / (w * h);
  }

  private computeVerticalSymmetry(bin: Uint8Array, w: number, h: number): number {
    let diff = 0;
    for (let y = 0; y < h; y++)
      for (let x = 0; x < w / 2; x++)
        diff += Math.abs(bin[y * w + x] - bin[y * w + (w - x - 1)]);
    return 1 / (1 + diff);
  }

  private computeVerticalAlignment(bin: Uint8Array, w: number, h: number): number {
    const colSum = new Array(w).fill(0);
    for (let y = 0; y < h; y++)
      for (let x = 0; x < w; x++)
        if (bin[y * w + x]) colSum[x]++;
    const mean = colSum.reduce((a, b) => a + b, 0) / w;
    const variance = colSum.reduce((s, v) => s + (v - mean) ** 2, 0) / w;
    return 1 / (1 + variance);
  }

  // ===============================
  // HANDWRITING ID CORE
  // ===============================

  private computeSlantAngle(bin: Uint8Array, w: number, h: number): number {
    let sum = 0, count = 0;
    for (let y = 1; y < h - 1; y++)
      for (let x = 1; x < w - 1; x++)
        if (bin[y * w + x]) {
          const dx = bin[y * w + x + 1] - bin[y * w + x - 1];
          const dy = bin[(y + 1) * w + x] - bin[(y - 1) * w + x];
          if (dx !== 0 || dy !== 0) {
            sum += Math.atan2(dy, dx);
            count++;
          }
        }
    return count ? sum / count : 0;
  }

  private computeStrokeWidth(bin: Uint8Array, w: number, h: number): number {
    let runs: number[] = [];
    for (let y = 0; y < h; y++) {
      let run = 0;
      for (let x = 0; x < w; x++) {
        if (bin[y * w + x]) run++;
        else if (run > 0) {
          runs.push(run);
          run = 0;
        }
      }
    }
    return runs.length ? runs.reduce((a, b) => a + b, 0) / runs.length : 0;
  }

  private l2Normalize(vec: number[]): number[] {
    const norm = Math.sqrt(vec.reduce((s, v) => s + v * v, 0));
    return vec.map(v => v / (norm || 1));
  }
}
