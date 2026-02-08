// DeltaEngineV2_5_TheHealer.ts
export class DeltaEngineV25 {
  tileSize = 50;
  stride = 25; // Sliding Window

  process(binary: Uint8Array, w: number, h: number): Uint8Array {
    const out = binary.slice();

    // 1) XÓA + ĐỤC bằng Sliding Window
    for (let y = 0; y <= h - this.tileSize; y += this.stride) {
      for (let x = 0; x <= w - this.tileSize; x += this.stride) {
        this.handleTile(out, w, h, x, y);
      }
    }

    // 2) HÀN GẮN (HEAL)
    this.healStrokes(out, w, h);
    return out;
  }

  // ---------- TILE LOGIC ----------
  private handleTile(img: Uint8Array, w: number, h: number, sx: number, sy: number) {
    const rows = this.horizontalProjection(img, w, h, sx, sy);
    const peaks = this.detectPeaks(rows, 0.6);

    for (const pyLocal of peaks) {
      const LR = rows[pyLocal] / this.tileSize;
      const TC = this.strokeConnectivity(img, w, h, sx, sy, pyLocal);
      const ST = this.strokeThickness(img, w, h, sx, sy, pyLocal);
      const CV = this.curvatureVariance(img, w, h, sx, sy, pyLocal);

      const py = sy + pyLocal;
      if (LR > 0.75 && TC < 3 && ST < 2.5 && CV < 0.15) {
        this.eraseRow(img, w, h, sx, py);
      } else if (LR > 0.6) {
        this.perforateRow(img, w, h, sx, py);
      }
    }
  }

  private horizontalProjection(img: Uint8Array, w: number, h: number, sx: number, sy: number): number[] {
    const rows = new Array(this.tileSize).fill(0);
    for (let y = 0; y < this.tileSize; y++) {
      const py = sy + y; if (py >= h) continue;
      for (let x = 0; x < this.tileSize; x++) {
        const px = sx + x; if (px >= w) continue;
        if (img[py * w + px]) rows[y]++;
      }
    }
    return rows;
  }

  // ---------- PEAK DETECTION (đa dòng) ----------
  private detectPeaks(rows: number[], ratio: number): number[] {
    const peaks: number[] = [];
    const max = Math.max(...rows);
    const th = max * ratio;

    for (let i = 1; i < rows.length - 1; i++) {
      if (rows[i] > th && rows[i] > rows[i - 1] && rows[i] > rows[i + 1]) {
        peaks.push(i);
      }
    }
    return peaks;
  }

  // ---------- ACTIONS ----------
  private eraseRow(img: Uint8Array, w: number, h: number, sx: number, py: number) {
    for (let x = 0; x < this.tileSize; x++) {
      const px = sx + x; if (px < w) img[py * w + px] = 0;
    }
  }

  private perforateRow(img: Uint8Array, w: number, h: number, sx: number, py: number) {
    for (let x = 0; x < this.tileSize; x += 3) {
      const px = sx + x;
      if (px < w && !this.isStrongStroke(img, w, h, px, py)) {
        img[py * w + px] = 0;
      }
    }
  }

  // ---------- METRICS ----------
  private strokeConnectivity(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number): number {
    const py = sy + y; let cc = 0, on = false;
    for (let x = 0; x < this.tileSize; x++) {
      const px = sx + x; if (px >= w) continue;
      const v = img[py * w + px] && this.hasVertical(img, w, h, px, py);
      if (v && !on) { cc++; on = true; }
      if (!v) on = false;
    }
    return cc;
  }

  private strokeThickness(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number): number {
    const py = sy + y; let sum = 0, cnt = 0;
    for (let x = 0; x < this.tileSize; x++) {
      const px = sx + x; if (px >= w) continue;
      if (img[py * w + px]) {
        let t = 1;
        if (py + 1 < h && img[(py + 1) * w + px]) t++;
        if (py - 1 >= 0 && img[(py - 1) * w + px]) t++;
        sum += t; cnt++;
      }
    }
    return cnt ? sum / cnt : 0;
  }

  private curvatureVariance(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number): number {
    const py = sy + y; const a: number[] = [];
    for (let x = 1; x < this.tileSize - 1; x++) {
      const px = sx + x;
      if (px <= 0 || px >= w - 1 || py <= 0 || py >= h - 1) continue;
      const gx =
        (img[(py - 1) * w + (px + 1)] ? 1 : 0) - (img[(py - 1) * w + (px - 1)] ? 1 : 0) +
        2 * ((img[py * w + (px + 1)] ? 1 : 0) - (img[py * w + (px - 1)] ? 1 : 0)) +
        (img[(py + 1) * w + (px + 1)] ? 1 : 0) - (img[(py + 1) * w + (px - 1)] ? 1 : 0);
      const gy =
        (img[(py + 1) * w + (px - 1)] ? 1 : 0) - (img[(py - 1) * w + (px - 1)] ? 1 : 0) +
        2 * ((img[(py + 1) * w + px] ? 1 : 0) - (img[(py - 1) * w + px] ? 1 : 0)) +
        (img[(py + 1) * w + (px + 1)] ? 1 : 0) - (img[(py - 1) * w + (px + 1)] ? 1 : 0);
      a.push(Math.atan2(gy, gx));
    }
    if (a.length < 2) return 0;
    const m = a.reduce((s, v) => s + v, 0) / a.length;
    return a.reduce((s, v) => s + (v - m) * (v - m), 0) / a.length;
  }

  // ---------- HEALER ----------
  private healStrokes(img: Uint8Array, w: number, h: number) {
    // Morphological Closing: Dilation → Erosion (kernel 3x3)
    const dilated = img.slice();

    // DILATE
    for (let y = 1; y < h - 1; y++) {
      for (let x = 1; x < w - 1; x++) {
        if (!img[y * w + x]) {
          let c = 0;
          for (let dy = -1; dy <= 1; dy++)
            for (let dx = -1; dx <= 1; dx++)
              if (img[(y + dy) * w + (x + dx)]) c++;
          if (c >= 3) dilated[y * w + x] = 1;
        }
      }
    }

    // ERODE
    for (let y = 1; y < h - 1; y++) {
      for (let x = 1; x < w - 1; x++) {
        if (dilated[y * w + x]) {
          let c = 0;
          for (let dy = -1; dy <= 1; dy++)
            for (let dx = -1; dx <= 1; dx++)
              if (dilated[(y + dy) * w + (x + dx)]) c++;
          if (c < 3) img[y * w + x] = 0;
        }
      }
    }
  }

  // ---------- HELPERS ----------
  private hasVertical(img: Uint8Array, w: number, h: number, x: number, y: number): boolean {
    return (y + 1 < h && img[(y + 1) * w + x]) || (y - 1 >= 0 && img[(y - 1) * w + x]);
  }

  private isStrongStroke(img: Uint8Array, w: number, h: number, x: number, y: number): boolean {
    let c = 0;
    for (let dy = -1; dy <= 1; dy++)
      for (let dx = -1; dx <= 1; dx++) {
        const nx = x + dx, ny = y + dy;
        if (nx >= 0 && ny >= 0 && nx < w && ny < h && img[ny * w + nx]) c++;
      }
    return c >= 4;
  }
}
