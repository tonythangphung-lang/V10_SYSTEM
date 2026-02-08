// DeltaEngineV3_Reconstructor.ts
// Trí Tâm 17 – V3 "The Reconstructor"

type Pixel = 0 | 0.3 | 1;

export class DeltaEngineV3 {
  tileSize = 48;

  process(gray: Uint8Array, w: number, h: number): Uint8Array {
    // 0 = bg, 1 = stroke, 0.3 = ghost
    const img: Float32Array = new Float32Array(gray.length);
    for (let i = 0; i < gray.length; i++) {
      img[i] = gray[i] < 180 ? 1 : 0;
    }

    // --- SOFT ERASE GRID (SKEW AWARE) ---
    for (let sy = 0; sy < h; sy += this.tileSize) {
      for (let sx = 0; sx < w; sx += this.tileSize) {
        this.softEraseTile(img, w, h, sx, sy);
      }
    }

    // --- DIRECTIONAL HEALING ---
    this.directionalHeal(img, w, h);

    // Export binary
    const out = new Uint8Array(img.length);
    for (let i = 0; i < img.length; i++) {
      out[i] = img[i] > 0.5 ? 255 : 0;
    }
    return out;
  }

  // ============================================================
  // 1. SOFT ERASE (Ghost pixel instead of hard erase)
  // ============================================================
  private softEraseTile(img: Float32Array, w: number, h: number, sx: number, sy: number) {
    const angles: number[] = [];

    // Estimate dominant angle (Sobel)
    for (let y = 1; y < this.tileSize - 1; y++) {
      for (let x = 1; x < this.tileSize - 1; x++) {
        const px = sx + x, py = sy + y;
        if (px <= 0 || py <= 0 || px >= w - 1 || py >= h - 1) continue;

        const gx =
          img[(py - 1) * w + (px + 1)] - img[(py - 1) * w + (px - 1)] +
          2 * (img[py * w + (px + 1)] - img[py * w + (px - 1)]) +
          img[(py + 1) * w + (px + 1)] - img[(py + 1) * w + (px - 1)];

        const gy =
          img[(py + 1) * w + (px - 1)] - img[(py - 1) * w + (px - 1)] +
          2 * (img[(py + 1) * w + px] - img[(py - 1) * w + px]) +
          img[(py + 1) * w + (px + 1)] - img[(py - 1) * w + (px + 1)];

        if (gx !== 0 || gy !== 0) {
          angles.push(Math.atan2(gy, gx));
        }
      }
    }

    if (angles.length < 10) return;
    const theta = this.circularMean(angles);

    // Skew-aware projection
    const proj: number[] = new Array(this.tileSize * 2).fill(0);
    for (let y = 0; y < this.tileSize; y++) {
      for (let x = 0; x < this.tileSize; x++) {
        const px = sx + x, py = sy + y;
        if (px >= w || py >= h) continue;
        const t = Math.round(y * Math.cos(theta) + x * Math.sin(theta));
        if (t >= 0 && t < proj.length) {
          proj[t] += img[py * w + px] === 1 ? 1 : 0;
        }
      }
    }

    const max = Math.max(...proj);
    const threshold = max * 0.7;

    // Soft erase peaks
    for (let y = 0; y < this.tileSize; y++) {
      for (let x = 0; x < this.tileSize; x++) {
        const px = sx + x, py = sy + y;
        if (px >= w || py >= h) continue;
        const t = Math.round(y * Math.cos(theta) + x * Math.sin(theta));
        if (proj[t] > threshold && img[py * w + px] === 1) {
          img[py * w + px] = 0.3; // ghost pixel
        }
      }
    }
  }

  // ============================================================
  // 2. DIRECTIONAL HEALING (Stroke-aware)
  // ============================================================
  private directionalHeal(img: Float32Array, w: number, h: number) {
    const visited = new Uint8Array(img.length);

    for (let i = 0; i < img.length; i++) {
      if (img[i] === 0.3 && !visited[i]) {
        const p = this.findEndpoints(img, w, h, i);
        if (p) {
          this.drawLine(img, w, h, p.a, p.b);
        }
        visited[i] = 1;
      }
    }
  }

  // Find two endpoints aligned through ghost zone
  private findEndpoints(
    img: Float32Array,
    w: number,
    h: number,
    idx: number
  ): { a: number; b: number } | null {
    const x = idx % w, y = Math.floor(idx / w);
    const ends: number[] = [];

    for (let dy = -6; dy <= 6; dy++) {
      for (let dx = -6; dx <= 6; dx++) {
        const nx = x + dx, ny = y + dy;
        if (nx < 1 || ny < 1 || nx >= w - 1 || ny >= h - 1) continue;
        const ni = ny * w + nx;
        if (img[ni] === 1 && this.isEndpoint(img, w, h, ni)) {
          ends.push(ni);
        }
      }
    }

    if (ends.length < 2) return null;

    // Pick best aligned pair
    let best: [number, number] | null = null;
    let bestScore = Infinity;

    for (let i = 0; i < ends.length; i++) {
      for (let j = i + 1; j < ends.length; j++) {
        const a = ends[i], b = ends[j];
        const ax = a % w, ay = Math.floor(a / w);
        const bx = b % w, by = Math.floor(b / w);
        const score = Math.hypot(ax - x, ay - y) + Math.hypot(bx - x, by - y);
        if (score < bestScore) {
          bestScore = score;
          best = [a, b];
        }
      }
    }

    return best ? { a: best[0], b: best[1] } : null;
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

  // Bresenham thin line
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
      if (img[i] !== 1) img[i] = 1;
      if (x0 === x1 && y0 === y1) break;
      const e2 = 2 * err;
      if (e2 > -dy) { err -= dy; x0 += sx; }
      if (e2 < dx) { err += dx; y0 += sy; }
    }
  }

  // Circular mean for angles
  private circularMean(a: number[]): number {
    let sx = 0, sy = 0;
    for (const v of a) {
      sx += Math.cos(v);
      sy += Math.sin(v);
    }
    return Math.atan2(sy, sx);
  }
}
