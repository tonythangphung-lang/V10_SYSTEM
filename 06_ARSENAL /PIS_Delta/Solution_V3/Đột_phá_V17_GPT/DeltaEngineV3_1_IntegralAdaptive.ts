// DeltaEngineV3_1_IntegralAdaptive.ts
// Trí Tâm 17 – V3.1 "Integral + Adaptive Stride"

type Pixel = 0 | 0.3 | 1;

export class DeltaEngineV3_1 {
  tileSize = 48;
  minStride = 10;
  maxStride = 48;

  process(gray: Uint8Array, w: number, h: number): Uint8Array {
    // ===== BINARIZE (hook for color-space later) =====
    const img = new Float32Array(gray.length);
    for (let i = 0; i < gray.length; i++) {
      img[i] = gray[i] < 180 ? 1 : 0;
    }

    // ===== INTEGRAL IMAGE (INK DENSITY) =====
    const integral = this.buildIntegral(img, w, h);

    // ===== ADAPTIVE STRIDE TILE SCAN =====
    for (let y = 0; y < h; ) {
      for (let x = 0; x < w; ) {
        const density = this.tileInkDensity(integral, w, h, x, y);
        const stride = density < 0.02 ? this.maxStride : this.minStride;

        if (density > 0.01) {
          this.softEraseTile(img, w, h, x, y);
        }

        x += stride;
      }
      y += this.minStride;
    }

    // ===== DIRECTIONAL HEAL =====
    this.directionalHeal(img, w, h);

    // ===== EXPORT =====
    const out = new Uint8Array(img.length);
    for (let i = 0; i < img.length; i++) {
      out[i] = img[i] > 0.5 ? 255 : 0;
    }
    return out;
  }

  // ==================================================
  // INTEGRAL IMAGE
  // ==================================================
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

  // ==================================================
  // SOFT ERASE – SKEW AWARE
  // ==================================================
  private softEraseTile(img: Float32Array, w: number, h: number, sx: number, sy: number) {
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

    const proj: number[] = new Array(this.tileSize * 2).fill(0);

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
          img[py * w + px] = 0.3; // ghost pixel
        }
      }
    }
  }

  // ==================================================
  // DIRECTIONAL HEALING
  // ==================================================
  private directionalHeal(img: Float32Array, w: number, h: number) {
    for (let i = 0; i < img.length; i++) {
      if (img[i] === 0.3) {
        const link = this.findStrokeLink(img, w, h, i);
        if (link) this.drawLine(img, w, h, link.a, link.b);
      }
    }
  }

  private findStrokeLink(
    img: Float32Array,
    w: number,
    h: number,
    idx: number
  ): { a: number; b: number } | null {
    const x = idx % w, y = Math.floor(idx / w);
    const ends: number[] = [];

    for (let dy = -7; dy <= 7; dy++) {
      for (let dx = -7; dx <= 7; dx++) {
        const nx = x + dx, ny = y + dy;
        if (nx < 1 || ny < 1 || nx >= w - 1 || ny >= h - 1) continue;
        const ni = ny * w + nx;
        if (img[ni] === 1 && this.isEndpoint(img, w, h, ni)) {
          ends.push(ni);
        }
      }
    }

    if (ends.length < 2) return null;
    return { a: ends[0], b: ends[1] };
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

  private drawLine(img: Float32Array, w: number, h: number, a: number, b: number) {
    let x0 = a % w, y0 = Math.floor(a / w);
    let x1 = b % w, y1 = Math.floor(b / w);

    const dx = Math.abs(x1 - x0);
    const dy = Math.abs(y1 - y0);
    const sx = x0 < x1 ? 1 : -1;
    const sy = y0 < y1 ? 1 : -1;
    let err = dx - dy;

    while (true) {
      const i = y0 * w + x0;
      img[i] = 1;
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
