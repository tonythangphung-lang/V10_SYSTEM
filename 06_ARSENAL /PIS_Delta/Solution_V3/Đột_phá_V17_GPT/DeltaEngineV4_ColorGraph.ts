// DeltaEngineV4_ColorGraph.ts
// Trí Tâm 17 – V4 "Color Suppression + Stroke Graph"

type Pixel = 0 | 0.3 | 1;

interface StrokeNode {
  id: number;
  x: number;
  y: number;
}

interface StrokeEdge {
  from: number;
  to: number;
}

export class DeltaEngineV4 {
  tileSize = 48;
  minStride = 10;
  maxStride = 48;

  // ===============================
  // ENTRY
  // ===============================
  process(
    rgba: Uint8ClampedArray,
    w: number,
    h: number
  ): Uint8Array {
    // ===== V3.2 COLOR GRID SUPPRESSION =====
    const gray = this.colorSuppress(rgba);

    // ===== BINARIZE =====
    const img = new Float32Array(gray.length);
    for (let i = 0; i < gray.length; i++) {
      img[i] = gray[i] < 180 ? 1 : 0;
    }

    // ===== INTEGRAL IMAGE =====
    const ii = this.buildIntegral(img, w, h);

    // ===== ADAPTIVE TILE SCAN =====
    for (let y = 0; y < h; ) {
      for (let x = 0; x < w; ) {
        const density = this.tileInkDensity(ii, w, h, x, y);
        const stride = density < 0.02 ? this.maxStride : this.minStride;

        if (density > 0.01) {
          this.softEraseTile(img, w, h, x, y);
        }

        x += stride;
      }
      y += this.minStride;
    }

    // ===== V4 STROKE GRAPH HEAL =====
    this.graphHeal(img, w, h);

    // ===== EXPORT =====
    const out = new Uint8Array(img.length);
    for (let i = 0; i < img.length; i++) {
      out[i] = img[i] > 0.5 ? 255 : 0;
    }
    return out;
  }

  // =========================================================
  // V3.2 COLOR-SPACE GRID SUPPRESSION
  // =========================================================
  private colorSuppress(rgba: Uint8ClampedArray): Uint8Array {
    const gray = new Uint8Array(rgba.length / 4);

    for (let i = 0; i < rgba.length; i += 4) {
      const r = rgba[i], g = rgba[i + 1], b = rgba[i + 2];

      // --- Convert to HSV (simplified)
      const max = Math.max(r, g, b);
      const min = Math.min(r, g, b);
      const delta = max - min;

      let hue = 0;
      if (delta !== 0) {
        if (max === r) hue = ((g - b) / delta) % 6;
        else if (max === g) hue = (b - r) / delta + 2;
        else hue = (r - g) / delta + 4;
        hue *= 60;
        if (hue < 0) hue += 360;
      }

      const sat = max === 0 ? 0 : delta / max;

      // --- Rule: grid lines are light blue / violet, high hue, low saturation
      const isGrid =
        (hue > 180 && hue < 260) &&
        sat < 0.4 &&
        max > 150;

      if (isGrid) {
        gray[i / 4] = 255; // suppress grid
      } else {
        gray[i / 4] = (r * 0.3 + g * 0.59 + b * 0.11) | 0;
      }
    }
    return gray;
  }

  // =========================================================
  // INTEGRAL IMAGE + TILE
  // =========================================================
  private buildIntegral(img: Float32Array, w: number, h: number): Uint32Array {
    const ii = new Uint32Array(img.length);
    for (let y = 0; y < h; y++) {
      let rowSum = 0;
      for (let x = 0; x < w; x++) {
        const i = y * w + x;
        rowSum += img[i] === 1 ? 1 : 0;
        ii[i] = rowSum + (y > 0 ? ii[(y - 1) * w + x] : 0);
      }
    }
    return ii;
  }

  private tileInkDensity(
    ii: Uint32Array,
    w: number,
    h: number,
    sx: number,
    sy: number
  ): number {
    const ex = Math.min(sx + this.tileSize, w - 1);
    const ey = Math.min(sy + this.tileSize, h - 1);

    const A = sx > 0 && sy > 0 ? ii[(sy - 1) * w + (sx - 1)] : 0;
    const B = sy > 0 ? ii[(sy - 1) * w + ex] : 0;
    const C = sx > 0 ? ii[ey * w + (sx - 1)] : 0;
    const D = ii[ey * w + ex];

    const ink = D - B - C + A;
    const area = (ex - sx + 1) * (ey - sy + 1);
    return ink / area;
  }

  // =========================================================
  // SKEW-AWARE SOFT ERASE
  // =========================================================
  private softEraseTile(
    img: Float32Array,
    w: number,
    h: number,
    sx: number,
    sy: number
  ) {
    const angles: number[] = [];

    for (let y = 1; y < this.tileSize - 1; y++) {
      for (let x = 1; x < this.tileSize - 1; x++) {
        const px = sx + x, py = sy + y;
        if (px <= 0 || py <= 0 || px >= w - 1 || py >= h - 1) continue;

        const gx = img[py * w + (px + 1)] - img[py * w + (px - 1)];
        const gy = img[(py + 1) * w + px] - img[(py - 1) * w + px];

        if (gx !== 0 || gy !== 0) {
          angles.push(Math.atan2(gy, gx));
        }
      }
    }

    if (angles.length < 8) return;
    const theta = this.circularMean(angles);

    const proj = new Array(this.tileSize * 2).fill(0);

    for (let y = 0; y < this.tileSize; y++) {
      for (let x = 0; x < this.tileSize; x++) {
        const px = sx + x, py = sy + y;
        if (px >= w || py >= h) continue;
        const t = Math.round(y * Math.cos(theta) + x * Math.sin(theta));
        if (t >= 0 && t < proj.length && img[py * w + px] === 1) {
          proj[t]++;
        }
      }
    }

    const max = Math.max(...proj);
    if (max < this.tileSize * 0.4) return;

    for (let y = 0; y < this.tileSize; y++) {
      for (let x = 0; x < this.tileSize; x++) {
        const px = sx + x, py = sy + y;
        if (px >= w || py >= h) continue;
        const t = Math.round(y * Math.cos(theta) + x * Math.sin(theta));
        if (proj[t] > max * 0.7 && img[py * w + px] === 1) {
          img[py * w + px] = 0.3;
        }
      }
    }
  }

  // =========================================================
  // V4 LEARNING-FREE STROKE GRAPH RECONSTRUCTION
  // =========================================================
  private graphHeal(img: Float32Array, w: number, h: number) {
    const nodes: StrokeNode[] = [];
    const edges: StrokeEdge[] = [];

    // --- Detect endpoints
    for (let i = 0; i < img.length; i++) {
      if (img[i] === 1 && this.isEndpoint(img, w, h, i)) {
        nodes.push({
          id: nodes.length,
          x: i % w,
          y: Math.floor(i / w)
        });
      }
    }

    // --- Build graph (no ML)
    for (let i = 0; i < nodes.length; i++) {
      let best = -1;
      let bestDist = Infinity;

      for (let j = 0; j < nodes.length; j++) {
        if (i === j) continue;
        const dx = nodes[i].x - nodes[j].x;
        const dy = nodes[i].y - nodes[j].y;
        const d = Math.hypot(dx, dy);
        if (d > 3 && d < 15 && d < bestDist) {
          bestDist = d;
          best = j;
        }
      }

      if (best !== -1) {
        edges.push({ from: i, to: best });
      }
    }

    // --- Draw edges
    for (const e of edges) {
      this.drawLine(
        img,
        w,
        h,
        nodes[e.from].y * w + nodes[e.from].x,
        nodes[e.to].y * w + nodes[e.to].x
      );
    }
  }

  private isEndpoint(img: Float32Array, w: number, h: number, i: number): boolean {
    let c = 0;
    const x = i % w, y = Math.floor(i / w);
    for (let dy = -1; dy <= 1; dy++) {
      for (let dx = -1; dx <= 1; dx++) {
        if (dx === 0 && dy === 0) continue;
        const nx = x + dx, ny = y + dy;
        if (nx >= 0 && ny >= 0 && nx < w && ny < h) {
          if (img[ny * w + nx] === 1) c++;
        }
      }
    }
    return c === 1;
  }

  private drawLine(
    img: Float32Array,
    w: number,
    h: number,
    a: number,
    b: number
  ) {
    let x0 = a % w, y0 = Math.floor(a / w);
    let x1 = b % w, y1 = Math.floor(b / w);
    const dx = Math.abs(x1 - x0);
    const dy = Math.abs(y1 - y0);
    const sx = x0 < x1 ? 1 : -1;
    const sy = y0 < y1 ? 1 : -1;
    let err = dx - dy;

    while (true) {
      img[y0 * w + x0] = 1;
      if (x0 === x1 && y0 === y1) break;
      const e2 = 2 * err;
      if (e2 > -dy) { err -= dy; x0 += sx; }
      if (e2 < dx) { err += dx; y0 += sy; }
    }
  }

  private circularMean(a: number[]): number {
    let sx = 0, sy = 0;
    for (const v of a) {
      sx += Math.cos(v);
      sy += Math.sin(v);
    }
    return Math.atan2(sy, sx);
  }
}
