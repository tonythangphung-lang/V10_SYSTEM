// DeltaEngineV2.ts
export class DeltaEngine {
  tileSize = 50;

  process(binary: Uint8Array, w: number, h: number): Uint8Array {
    const out = binary.slice();
    for (let ty = 0; ty < h; ty += this.tileSize) {
      for (let tx = 0; tx < w; tx += this.tileSize) {
        this.handleTile(out, w, h, tx, ty);
      }
    }
    return out;
  }

  private handleTile(img: Uint8Array, w: number, h: number, sx: number, sy: number) {
    const rows = new Array(this.tileSize).fill(0);
    for (let y = 0; y < this.tileSize; y++) {
      const py = sy + y; if (py >= h) continue;
      for (let x = 0; x < this.tileSize; x++) {
        const px = sx + x; if (px >= w) continue;
        rows[y] += img[py * w + px] ? 1 : 0;
      }
    }

    const maxRow = Math.max(...rows);
    const yStar = rows.indexOf(maxRow);
    const LR = maxRow / this.tileSize;
    if (LR < 0.6) return;

    const TC = this.strokeConnectivity(img, w, h, sx, sy, yStar);
    const ST = this.strokeThickness(img, w, h, sx, sy, yStar);
    const CV = this.curvatureVariance(img, w, h, sx, sy, yStar);

    if (LR > 0.75 && TC < 3 && ST < 2.5 && CV < 0.15) {
      this.eraseRow(img, w, h, sx, sy, yStar);
    } else {
      this.perforateRow(img, w, h, sx, sy, yStar);
    }
  }

  private eraseRow(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number) {
    const py = sy + y; if (py >= h) return;
    for (let x = 0; x < this.tileSize; x++) {
      const px = sx + x; if (px < w) img[py * w + px] = 0;
    }
  }

  private perforateRow(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number) {
    const py = sy + y; if (py >= h) return;
    for (let x = 0; x < this.tileSize; x += 3) { // đục chu kỳ
      const px = sx + x;
      if (px < w && !this.isStrongStroke(img, w, h, px, py)) {
        img[py * w + px] = 0;
      }
    }
  }

  private strokeConnectivity(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number): number {
    const py = sy + y; let cc = 0; let inComp = false;
    for (let x = 0; x < this.tileSize; x++) {
      const px = sx + x; if (px >= w) continue;
      const v = img[py * w + px] && (this.hasVertical(img, w, h, px, py));
      if (v && !inComp) { cc++; inComp = true; }
      if (!v) inComp = false;
    }
    return cc;
  }

  private strokeThickness(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number): number {
    const py = sy + y; let sum = 0, cnt = 0;
    for (let x = 0; x < this.tileSize; x++) {
      const px = sx + x; if (px >= w) continue;
      if (img[py * w + px]) {
        let t = 1;
        if (py+1<h && img[(py+1)*w+px]) t++;
        if (py-1>=0 && img[(py-1)*w+px]) t++;
        sum += t; cnt++;
      }
    }
    return cnt ? sum / cnt : 0;
  }

  private curvatureVariance(img: Uint8Array, w: number, h: number, sx: number, sy: number, y: number): number {
    const py = sy + y; const angles: number[] = [];
    for (let x = 1; x < this.tileSize-1; x++) {
      const px = sx + x; if (px<=0||px>=w-1||py<=0||py>=h-1) continue;
      const gx = (img[(py-1)*w+(px+1)]?1:0) - (img[(py-1)*w+(px-1)]?1:0)
               +2*((img[py*w+(px+1)]?1:0) - (img[py*w+(px-1)]?1:0))
               +((img[(py+1)*w+(px+1)]?1:0) - (img[(py+1)*w+(px-1)]?1:0));
      const gy = (img[(py+1)*w+(px-1)]?1:0) - (img[(py-1)*w+(px-1)]?1:0)
               +2*((img[(py+1)*w+px]?1:0) - (img[(py-1)*w+px]?1:0))
               +((img[(py+1)*w+(px+1)]?1:0) - (img[(py-1)*w+(px+1)]?1:0));
      angles.push(Math.atan2(gy, gx));
    }
    if (angles.length < 2) return 0;
    const mean = angles.reduce((a,b)=>a+b,0)/angles.length;
    return angles.reduce((s,a)=>s+(a-mean)*(a-mean),0)/angles.length;
  }

  private hasVertical(img: Uint8Array, w: number, h: number, x: number, y: number): boolean {
    return (y+1<h && img[(y+1)*w+x]) || (y-1>=0 && img[(y-1)*w+x]);
  }

  private isStrongStroke(img: Uint8Array, w: number, h: number, x: number, y: number): boolean {
    let c = 0;
    for (let dy=-1; dy<=1; dy++) for (let dx=-1; dx<=1; dx++) {
      const nx=x+dx, ny=y+dy;
      if (nx>=0&&ny>=0&&nx<w&&ny<h&&img[ny*w+nx]) c++;
    }
    return c >= 4;
  }
}
