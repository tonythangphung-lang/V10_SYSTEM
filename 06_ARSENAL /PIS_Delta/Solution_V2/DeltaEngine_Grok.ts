// DeltaEngine.ts
// Pure TypeScript class for image analysis in IntelGrade V10

interface DeltaMetrics {
  inkDensity: number; // Mật độ mực
  edgeTransitions: number; // Độ sắc nét biên (Sobel)
  gridLineInterference: number; // Nhiễu dòng kẻ
  symbolFrequency: number; // Tần suất ký hiệu toán học
  whiteSpaceEntropy: number; // Phân phối khoảng trắng
  strokeConnectivity: number; // Độ liên kết nét
  symmetryScore: number; // Điểm đối xứng
  verticalAlignment: number; // Căn lề dọc
  colorHistogram: { r: number, g: number, b: number }; // Màu mực
  structuralComplexity: number; // Độ phức tạp tổng thể
}

class DeltaEngine {
  // Helper to get grayscale value
  private getGrayscale(data: Uint8ClampedArray, i: number): number {
    return (data[i] * 0.299 + data[i + 1] * 0.587 + data[i + 2] * 0.114);
  }

  // Calculate Shannon Entropy from histogram
  private calculateShannonEntropy(hist: number[], total: number): number {
    let entropy = 0;
    for (let p of hist) {
      if (p > 0) {
        const prob = p / total;
        entropy -= prob * Math.log2(prob);
      }
    }
    return entropy;
  }

  // Basic Sobel filter for edge detection
  private applySobel(imageData: ImageData): Uint8ClampedArray {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    const sobelData = new Uint8ClampedArray(width * height);

    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        const i = (y * width + x) * 4;
        const gx = 
          -this.getGrayscale(data, (y-1)*width*4 + (x-1)*4) - 2*this.getGrayscale(data, (y)*width*4 + (x-1)*4) - this.getGrayscale(data, (y+1)*width*4 + (x-1)*4) +
          this.getGrayscale(data, (y-1)*width*4 + (x+1)*4) + 2*this.getGrayscale(data, (y)*width*4 + (x+1)*4) + this.getGrayscale(data, (y+1)*width*4 + (x+1)*4);
        const gy = 
          -this.getGrayscale(data, (y-1)*width*4 + (x-1)*4) - 2*this.getGrayscale(data, (y-1)*width*4 + (x)*4) - this.getGrayscale(data, (y-1)*width*4 + (x+1)*4) +
          this.getGrayscale(data, (y+1)*width*4 + (x-1)*4) + 2*this.getGrayscale(data, (y+1)*width*4 + (x)*4) + this.getGrayscale(data, (y+1)*width*4 + (x+1)*4);
        sobelData[y * width + x] = Math.min(255, Math.sqrt(gx * gx + gy * gy));
      }
    }
    return sobelData;
  }

  // Find connected components (simple flood fill for estimation)
  private findConnectedComponents(imageData: ImageData, threshold: number): { count: number, avgSize: number } {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    const visited = new Uint8Array(width * height);
    let componentCount = 0;
    let totalSize = 0;

    const stack: [number, number][] = [];
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = y * width + x;
        if (visited[idx] || this.getGrayscale(data, idx * 4) > threshold) continue;

        componentCount++;
        let size = 0;
        stack.push([x, y]);
        while (stack.length > 0) {
          const [cx, cy] = stack.pop()!;
          const cidx = cy * width + cx;
          if (visited[cidx]) continue;
          visited[cidx] = 1;
          size++;

          // Neighbors
          if (cx > 0) stack.push([cx - 1, cy]);
          if (cx < width - 1) stack.push([cx + 1, cy]);
          if (cy > 0) stack.push([cx, cy - 1]);
          if (cy < height - 1) stack.push([cx, cy + 1]);
        }
        totalSize += size;
      }
    }
    return { count: componentCount, avgSize: totalSize / componentCount || 0 };
  }

  // Calculate average slant angle using gradients
  private calculateSlantAngle(sobelData: Uint8ClampedArray, width: number, height: number): number {
    let totalAngle = 0;
    let count = 0;
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        const i = y * width + x;
        if (sobelData[i] > 50) { // Edge pixel
          const gx = sobelData[(y)*width + (x-1)] - sobelData[(y)*width + (x+1)];
          const gy = sobelData[(y-1)*width + (x)] - sobelData[(y+1)*width + (x)];
          if (Math.abs(gx) > 0) {
            const angle = Math.atan(gy / gx) * (180 / Math.PI);
            totalAngle += angle;
            count++;
          }
        }
      }
    }
    return count > 0 ? totalAngle / count : 0;
  }

  // Calculate stroke density distribution (mean and std)
  private calculateStrokeDensityDistribution(imageData: ImageData): { mean: number, std: number } {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    const densities: number[] = [];
    const binSize = 50; // Small bins for local density
    for (let by = 0; by < height; by += binSize) {
      for (let bx = 0; bx < width; bx += binSize) {
        let dark = 0;
        const binArea = binSize * binSize;
        for (let dy = 0; dy < binSize && by + dy < height; dy++) {
          for (let dx = 0; dx < binSize && bx + dx < width; dx++) {
            const i = ((by + dy) * width + (bx + dx)) * 4;
            if (this.getGrayscale(data, i) < 150) dark++;
          }
        }
        densities.push(dark / binArea);
      }
    }
    const mean = densities.reduce((a, b) => a + b, 0) / densities.length;
    const variance = densities.reduce((a, b) => a + (b - mean) ** 2, 0) / densities.length;
    return { mean, std: Math.sqrt(variance) };
  }

  public calculateMetrics(imageData: ImageData): DeltaMetrics {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    const totalPixels = width * height;

    // inkDensity
    let darkPixels = 0;
    for (let i = 0; i < data.length; i += 4) {
      if (this.getGrayscale(data, i) < 150) darkPixels++;
    }
    const inkDensity = darkPixels / totalPixels;

    // edgeTransitions (Sobel)
    const sobelData = this.applySobel(imageData);
    let edgeCount = 0;
    for (let val of sobelData) {
      if (val > 50) edgeCount++;
    }
    const edgeTransitions = edgeCount / totalPixels;

    // gridLineInterference (Horizontal/Vertical projection)
    const horizProj = new Array(height).fill(0);
    const vertProj = new Array(width).fill(0);
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const i = (y * width + x) * 4;
        const gray = this.getGrayscale(data, i);
        if (gray < 200) { // Potential line or ink
          horizProj[y]++;
          vertProj[x]++;
        }
      }
    }
    // Find peaks: count local maxima
    let horizPeaks = 0;
    for (let y = 1; y < height - 1; y++) {
      if (horizProj[y] > horizProj[y-1] && horizProj[y] > horizProj[y+1] && horizProj[y] > width * 0.1) horizPeaks++;
    }
    let vertPeaks = 0;
    for (let x = 1; x < width - 1; x++) {
      if (vertProj[x] > vertProj[x-1] && vertProj[x] > vertProj[x+1] && vertProj[x] > height * 0.1) vertPeaks++;
    }
    const gridLineInterference = (horizPeaks / height + vertPeaks / width) / 2;

    // symbolFrequency (connected components)
    const components = this.findConnectedComponents(imageData, 150);
    const symbolFrequency = components.count / totalPixels;

    // whiteSpaceEntropy (Shannon on white pixel brightness histogram)
    const whiteHist = new Array(256).fill(0);
    let whiteCount = 0;
    for (let i = 0; i < data.length; i += 4) {
      const gray = this.getGrayscale(data, i);
      if (gray > 200) { // White-ish
        whiteHist[Math.floor(gray)]++;
        whiteCount++;
      }
    }
    const whiteSpaceEntropy = this.calculateShannonEntropy(whiteHist, whiteCount);

    // strokeConnectivity (avg component size)
    const strokeConnectivity = components.avgSize;

    // symmetryScore (left-right correlation)
    let symSum = 0;
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width / 2; x++) {
        const left = this.getGrayscale(data, (y * width + x) * 4);
        const right = this.getGrayscale(data, (y * width + (width - 1 - x)) * 4);
        symSum += Math.abs(left - right);
      }
    }
    const maxSym = (width / 2 * height) * 255;
    const symmetryScore = 1 - (symSum / maxSym);

    // verticalAlignment (variance of left margins)
    const leftMargins: number[] = [];
    for (let y = 0; y < height; y++) {
      let margin = 0;
      for (let x = 0; x < width; x++) {
        if (this.getGrayscale(data, (y * width + x) * 4) < 150) break;
        margin++;
      }
      if (margin < width) leftMargins.push(margin);
    }
    if (leftMargins.length === 0) leftMargins.push(0);
    const meanMargin = leftMargins.reduce((a, b) => a + b, 0) / leftMargins.length;
    const varianceMargin = leftMargins.reduce((a, b) => a + (b - meanMargin) ** 2, 0) / leftMargins.length;
    const verticalAlignment = 1 / (1 + Math.sqrt(varianceMargin)); // Normalize

    // colorHistogram (average ink color)
    let rSum = 0, gSum = 0, bSum = 0, inkCount = 0;
    for (let i = 0; i < data.length; i += 4) {
      if (this.getGrayscale(data, i) < 150) {
        rSum += data[i];
        gSum += data[i + 1];
        bSum += data[i + 2];
        inkCount++;
      }
    }
    const colorHistogram = inkCount > 0 ? {
      r: rSum / inkCount,
      g: gSum / inkCount,
      b: bSum / inkCount
    } : { r: 0, g: 0, b: 0 };

    // structuralComplexity (entropy of sobel edges)
    const edgeHist = new Array(256).fill(0);
    for (let val of sobelData) {
      edgeHist[Math.floor(val)]++;
    }
    const structuralComplexity = this.calculateShannonEntropy(edgeHist, totalPixels);

    return {
      inkDensity,
      edgeTransitions,
      gridLineInterference,
      symbolFrequency,
      whiteSpaceEntropy,
      strokeConnectivity,
      symmetryScore,
      verticalAlignment,
      colorHistogram,
      structuralComplexity
    };
  }

  public generateFingerprint(metrics: DeltaMetrics, imageData: ImageData): string {
    // Calculate additional for fingerprint: slant and stroke density dist
    const sobelData = this.applySobel(imageData);
    const slantAngle = this.calculateSlantAngle(sobelData, imageData.width, imageData.height);
    const densityDist = this.calculateStrokeDensityDistribution(imageData);

    // Vector: [slantAngle, density_mean, density_std, inkDensity, edgeTransitions, ... other metrics]
    const vector = [
      slantAngle,
      densityDist.mean,
      densityDist.std,
      metrics.inkDensity,
      metrics.edgeTransitions,
      metrics.gridLineInterference,
      metrics.symbolFrequency,
      metrics.whiteSpaceEntropy,
      metrics.strokeConnectivity,
      metrics.symmetryScore,
      metrics.verticalAlignment,
      metrics.colorHistogram.r,
      metrics.colorHistogram.g,
      metrics.colorHistogram.b,
      metrics.structuralComplexity
    ];
    return JSON.stringify(vector);
  }

  public compareFingerprints(f1: string, f2: string): number {
    const v1 = JSON.parse(f1) as number[];
    const v2 = JSON.parse(f2) as number[];
    if (v1.length !== v2.length) return 0;

    // Cosine similarity
    let dot = 0, mag1 = 0, mag2 = 0;
    for (let i = 0; i < v1.length; i++) {
      dot += v1[i] * v2[i];
      mag1 += v1[i] ** 2;
      mag2 += v2[i] ** 2;
    }
    const similarity = dot / (Math.sqrt(mag1) * Math.sqrt(mag2));
    return isNaN(similarity) ? 0 : similarity;
  }
}

export default DeltaEngine;