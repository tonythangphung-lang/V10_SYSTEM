// 📁 DeltaEngine.ts
// PURE VANILLA TS - NO MOCK - NO PLACEHOLDER - REAL MATH

export class DeltaEngine {
  private static instance: DeltaEngine;
  
  private constructor() {
    // Private constructor for singleton
  }
  
  static getInstance(): DeltaEngine {
    if (!DeltaEngine.instance) {
      DeltaEngine.instance = new DeltaEngine();
    }
    return DeltaEngine.instance;
  }

  // ==================== CORE 1: REAL SHANNON ENTROPY ====================
  /**
   * Tính Shannon Entropy thực sự cho whiteSpace
   * Entropy cao = Algebra (công thức phức tạp, ít khoảng trắng đều)
   * Entropy thấp = Geometry (nhiều khoảng trắng đều)
   */
  private calculateWhiteSpaceEntropy(imageData: ImageData): number {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // 1. Tạo histogram cho pixel trắng (grayscale > 200)
    const histogram = new Array(256).fill(0);
    let totalWhitePixels = 0;
    
    for (let i = 0; i < data.length; i += 4) {
      const r = data[i];
      const g = data[i + 1];
      const b = data[i + 2];
      
      // Chuyển sang grayscale
      const gray = 0.299 * r + 0.587 * g + 0.114 * b;
      
      // Chỉ tính pixel trắng (background)
      if (gray > 200) {
        const bin = Math.floor(gray);
        histogram[bin]++;
        totalWhitePixels++;
      }
    }
    
    if (totalWhitePixels === 0) return 0;
    
    // 2. Tính Shannon Entropy: H = -Σ(p_i * log2(p_i))
    let entropy = 0;
    
    for (let i = 200; i < 256; i++) {
      if (histogram[i] > 0) {
        const probability = histogram[i] / totalWhitePixels;
        entropy -= probability * Math.log2(probability);
      }
    }
    
    // Normalize về 0-1
    const maxEntropy = Math.log2(56); // log2(256-200)
    return entropy / maxEntropy;
  }

  // ==================== CORE 2: HORIZONTAL/VERTICAL PROJECTION REAL ====================
  /**
   * Phát hiện đường kẻ giấy bằng projection
   * Grid lines tạo ra peaks đều đặn trong projection
   */
  private calculateGridLineInterference(imageData: ImageData): number {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // 1. Tạo binary image (đen/trắng)
    const binary = new Uint8Array(width * height);
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = (y * width + x) * 4;
        const gray = 0.299 * data[idx] + 0.587 * data[idx + 1] + 0.114 * data[idx + 2];
        binary[y * width + x] = gray < 150 ? 1 : 0; // 1 = chữ, 0 = nền
      }
    }
    
    // 2. Horizontal Projection
    const horizontalProj = new Array(height).fill(0);
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        horizontalProj[y] += binary[y * width + x];
      }
    }
    
    // 3. Vertical Projection
    const verticalProj = new Array(width).fill(0);
    for (let x = 0; x < width; x++) {
      for (let y = 0; y < height; y++) {
        verticalProj[x] += binary[y * width + x];
      }
    }
    
    // 4. Tìm peaks trong projection (đường kẻ)
    const findPeaks = (proj: number[], minDistance = 5): number[] => {
      const peaks: number[] = [];
      
      for (let i = 1; i < proj.length - 1; i++) {
        // Peak phải cao hơn 2 bên và vượt ngưỡng
        if (proj[i] > proj[i-1] && proj[i] > proj[i+1] && proj[i] < proj[i] * 0.7) {
          // Kiểm tra khoảng cách với peak trước
          if (peaks.length === 0 || i - peaks[peaks.length-1] > minDistance) {
            peaks.push(i);
          }
        }
      }
      
      return peaks;
    };
    
    const hPeaks = findPeaks(horizontalProj);
    const vPeaks = findPeaks(verticalProj);
    
    // 5. Tính độ nhiễu từ grid lines
    // Nhiều peaks đều đặn = có grid lines rõ
    const calculateRegularity = (peaks: number[]): number => {
      if (peaks.length < 3) return 0;
      
      const intervals: number[] = [];
      for (let i = 1; i < peaks.length; i++) {
        intervals.push(peaks[i] - peaks[i-1]);
      }
      
      // Tính độ lệch chuẩn của intervals
      const mean = intervals.reduce((a, b) => a + b) / intervals.length;
      const variance = intervals.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / intervals.length;
      const stdDev = Math.sqrt(variance);
      
      // Regularity score: độ đều đặn càng cao -> có grid lines
      const regularity = 1 / (1 + stdDev / mean);
      return regularity;
    };
    
    const hRegularity = calculateRegularity(hPeaks);
    const vRegularity = calculateRegularity(vPeaks);
    
    // Grid interference = độ đều đặn của grid lines
    return (hRegularity + vRegularity) / 2;
  }

  // ==================== CORE 3: SOBEL EDGE DETECTION REAL ====================
  /**
   * Implement Sobel filter thực sự để phát hiện biên nét chữ
   */
  private calculateEdgeTransitions(imageData: ImageData): number {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // Sobel kernels
    const kernelX = [
      [-1, 0, 1],
      [-2, 0, 2],
      [-1, 0, 1]
    ];
    
    const kernelY = [
      [-1, -2, -1],
      [0, 0, 0],
      [1, 2, 1]
    ];
    
    // Grayscale image
    const gray = new Float32Array(width * height);
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = (y * width + x) * 4;
        gray[y * width + x] = 0.299 * data[idx] + 0.587 * data[idx + 1] + 0.114 * data[idx + 2];
      }
    }
    
    // Apply Sobel
    const magnitude = new Float32Array(width * height);
    let maxMagnitude = 0;
    
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        let gx = 0, gy = 0;
        
        // Convolution với kernel 3x3
        for (let ky = -1; ky <= 1; ky++) {
          for (let kx = -1; kx <= 1; kx++) {
            const pixel = gray[(y + ky) * width + (x + kx)];
            gx += pixel * kernelX[ky + 1][kx + 1];
            gy += pixel * kernelY[ky + 1][kx + 1];
          }
        }
        
        // Tính magnitude
        const mag = Math.sqrt(gx * gx + gy * gy);
        magnitude[y * width + x] = mag;
        if (mag > maxMagnitude) maxMagnitude = mag;
      }
    }
    
    // Normalize và tính trung bình
    let totalMagnitude = 0;
    let edgeCount = 0;
    
    if (maxMagnitude > 0) {
      for (let i = 0; i < magnitude.length; i++) {
        const normalized = magnitude[i] / maxMagnitude;
        if (normalized > 0.1) { // Ngưỡng edge
          totalMagnitude += normalized;
          edgeCount++;
        }
      }
    }
    
    return edgeCount > 0 ? totalMagnitude / edgeCount : 0;
  }

  // ==================== CORE 4: FINGERPRINT VECTOR REAL ====================
  /**
   * Trích xuất vector định danh duy nhất từ chữ viết
   * Vector gồm: [góc nghiêng, độ dày nét, độ đồng đều, ...]
   */
  public generateFingerprint(imageData: ImageData): string {
    // 1. Tính slant angle thực (dùng Hough Transform đơn giản)
    const slantAngle = this.calculateSlantAngle(imageData);
    
    // 2. Tính stroke density distribution
    const strokeDensity = this.calculateStrokeDensityDistribution(imageData);
    
    // 3. Tạo vector 8 chiều
    const vector = [
      slantAngle,                            // 0: Góc nghiêng trung bình
      strokeDensity.mean,                    // 1: Độ dày nét trung bình
      strokeDensity.stdDev,                  // 2: Độ biến thiên nét
      this.calculateInkDensity(imageData),   // 3: Mật độ mực
      this.calculateVerticalAlignment(imageData), // 4: Căn lề dọc
      this.calculateSymbolFrequency(imageData),  // 5: Tần suất ký hiệu
      this.calculateSymmetryScore(imageData),    // 6: Điểm đối xứng
      this.calculateStructuralComplexity(imageData) // 7: Độ phức tạp
    ];
    
    // 4. Mã hóa vector thành string (base64)
    const vectorStr = vector.map(v => v.toFixed(4)).join('|');
    return btoa(vectorStr);
  }

  // ==================== CORE 5: REAL MATH IMPLEMENTATIONS ====================
  
  private calculateSlantAngle(imageData: ImageData): number {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // Tìm các cạnh dọc và tính góc nghiêng
    const angles: number[] = [];
    
    for (let y = 0; y < height; y += 2) {
      for (let x = 0; x < width; x += 2) {
        const idx = (y * width + x) * 4;
        
        if (data[idx] < 150) { // Pixel tối (chữ)
          // Tìm điểm bắt đầu và kết thúc của nét dọc
          let startY = y;
          let endY = y;
          
          // Tìm lên trên
          for (let dy = 1; dy < 20 && y - dy >= 0; dy++) {
            const idx2 = ((y - dy) * width + x) * 4;
            if (data[idx2] < 150) {
              startY = y - dy;
            } else break;
          }
          
          // Tìm xuống dưới
          for (let dy = 1; dy < 20 && y + dy < height; dy++) {
            const idx2 = ((y + dy) * width + x) * 4;
            if (data[idx2] < 150) {
              endY = y + dy;
            } else break;
          }
          
          // Tính góc nếu có độ dài đủ
          if (endY - startY > 5) {
            // Tìm tọa độ x tương ứng
            let startX = x;
            let endX = x;
            
            // Quét ngang để tìm độ lệch
            for (let dx = 1; dx < 10; dx++) {
              if (x - dx >= 0) {
                const idxStart = (startY * width + (x - dx)) * 4;
                if (data[idxStart] < 150) startX = x - dx;
              }
              if (x + dx < width) {
                const idxEnd = (endY * width + (x + dx)) * 4;
                if (data[idxEnd] < 150) endX = x + dx;
              }
            }
            
            const deltaX = endX - startX;
            const deltaY = endY - startY;
            
            if (deltaY > 0) {
              const angle = Math.atan2(deltaX, deltaY) * (180 / Math.PI);
              angles.push(angle);
            }
          }
        }
      }
    }
    
    // Lọc outliers và tính trung bình
    if (angles.length === 0) return 0;
    
    // Tính median để tránh outliers
    angles.sort((a, b) => a - b);
    const median = angles[Math.floor(angles.length / 2)];
    
    // Lọc angles gần median (±15 độ)
    const filtered = angles.filter(a => Math.abs(a - median) < 15);
    
    return filtered.length > 0 
      ? filtered.reduce((a, b) => a + b, 0) / filtered.length
      : median;
  }

  private calculateStrokeDensityDistribution(imageData: ImageData): {
    mean: number;
    stdDev: number;
  } {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // Chia ảnh thành grid 8x8
    const gridSize = 8;
    const cellWidth = Math.floor(width / gridSize);
    const cellHeight = Math.floor(height / gridSize);
    
    const densities: number[] = [];
    
    for (let gy = 0; gy < gridSize; gy++) {
      for (let gx = 0; gx < gridSize; gx++) {
        let darkPixels = 0;
        let totalPixels = 0;
        
        // Đếm pixel trong ô
        for (let y = gy * cellHeight; y < (gy + 1) * cellHeight && y < height; y++) {
          for (let x = gx * cellWidth; x < (gx + 1) * cellWidth && x < width; x++) {
            const idx = (y * width + x) * 4;
            if (data[idx] < 150) darkPixels++;
            totalPixels++;
          }
        }
        
        if (totalPixels > 0) {
          densities.push(darkPixels / totalPixels);
        }
      }
    }
    
    // Tính mean và stdDev
    if (densities.length === 0) return { mean: 0, stdDev: 0 };
    
    const mean = densities.reduce((a, b) => a + b, 0) / densities.length;
    const variance = densities.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / densities.length;
    const stdDev = Math.sqrt(variance);
    
    return { mean, stdDev };
  }

  private calculateInkDensity(imageData: ImageData): number {
    const data = imageData.data;
    let darkPixels = 0;
    
    for (let i = 0; i < data.length; i += 4) {
      const gray = 0.299 * data[i] + 0.587 * data[i + 1] + 0.114 * data[i + 2];
      if (gray < 150) darkPixels++;
    }
    
    return darkPixels / (data.length / 4);
  }

  private calculateVerticalAlignment(imageData: ImageData): number {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // Tìm center of mass của chữ theo chiều ngang
    let totalMass = 0;
    let weightedX = 0;
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = (y * width + x) * 4;
        const gray = 0.299 * data[idx] + 0.587 * data[idx + 1] + 0.114 * data[idx + 2];
        
        if (gray < 150) {
          const darkness = 1 - (gray / 150);
          weightedX += x * darkness;
          totalMass += darkness;
        }
      }
    }
    
    if (totalMass === 0) return 0.5;
    
    const centerX = weightedX / totalMass;
    
    // Tính độ lệch so với trung tâm (normalize 0-1)
    const normalizedDeviation = Math.abs(centerX - width / 2) / (width / 2);
    
    // Alignment score: 1 = perfect center, 0 = lệch hoàn toàn
    return 1 - normalizedDeviation;
  }

  private calculateSymbolFrequency(imageData: ImageData): number {
    // Phát hiện các ký hiệu toán học dựa trên pattern
    // Tạm thời dùng heuristic: đếm các component có tỷ lệ đặc biệt
    
    const components = this.findConnectedComponents(imageData);
    let symbolCount = 0;
    
    components.forEach(comp => {
      const width = comp.bounds.right - comp.bounds.left;
      const height = comp.bounds.bottom - comp.bounds.top;
      
      // Ký hiệu toán học thường có tỷ lệ đặc biệt
      const ratio = width / height;
      
      // Phát hiện: √, ∫, Σ, ∑, π, θ, ...
      if ((ratio > 0.8 && ratio < 1.2) || // Hình vuông/vuông dẹt
          (height > width * 2) || // Cao/dài (dấu tích phân)
          (width > height * 2)) { // Dài/cao (dấu ngang)
        symbolCount++;
      }
    });
    
    return symbolCount / (components.length || 1);
  }

  private calculateSymmetryScore(imageData: ImageData): number {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // Tính symmetry bằng cách so sánh nửa trái và nửa phải
    let leftPixels = 0;
    let rightPixels = 0;
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < Math.floor(width / 2); x++) {
        const idxLeft = (y * width + x) * 4;
        const idxRight = (y * width + (width - x - 1)) * 4;
        
        const grayLeft = 0.299 * data[idxLeft] + 0.587 * data[idxLeft + 1] + 0.114 * data[idxLeft + 2];
        const grayRight = 0.299 * data[idxRight] + 0.587 * data[idxRight + 1] + 0.114 * data[idxRight + 2];
        
        if (grayLeft < 150) leftPixels++;
        if (grayRight < 150) rightPixels++;
      }
    }
    
    if (leftPixels + rightPixels === 0) return 1;
    
    // Tính độ tương đồng (1 = hoàn hảo, 0 = khác biệt)
    const min = Math.min(leftPixels, rightPixels);
    const max = Math.max(leftPixels, rightPixels);
    
    return min / max;
  }

  private calculateStructuralComplexity(imageData: ImageData): number {
    // Tính fractal dimension đơn giản bằng box counting
    const boxes = this.boxCountingComplexity(imageData);
    
    // Normalize 0-1 (giả sử max complexity ~ 1.5)
    return Math.min(boxes / 1.5, 1);
  }

  private boxCountingComplexity(imageData: ImageData): number {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    // Box counting ở 4 scales
    const scales = [1, 2, 4, 8];
    const counts: number[] = [];
    
    for (const scale of scales) {
      let boxCount = 0;
      const boxSize = Math.floor(Math.min(width, height) / scale);
      
      if (boxSize < 2) continue;
      
      for (let y = 0; y < height; y += boxSize) {
        for (let x = 0; x < width; x += boxSize) {
          let hasInk = false;
          
          // Kiểm tra trong box
          for (let by = 0; by < boxSize && y + by < height; by++) {
            for (let bx = 0; bx < boxSize && x + bx < width; bx++) {
              const idx = ((y + by) * width + (x + bx)) * 4;
              const gray = 0.299 * data[idx] + 0.587 * data[idx + 1] + 0.114 * data[idx + 2];
              
              if (gray < 150) {
                hasInk = true;
                break;
              }
            }
            if (hasInk) break;
          }
          
          if (hasInk) boxCount++;
        }
      }
      
      counts.push(boxCount);
    }
    
    // Tính fractal dimension từ slope của log-log plot
    if (counts.length < 2) return 1;
    
    const logCounts = counts.map(c => Math.log(c));
    const logScales = scales.slice(0, counts.length).map(s => Math.log(1/s));
    
    // Linear regression đơn giản
    const n = counts.length;
    let sumXY = 0, sumX = 0, sumY = 0, sumX2 = 0;
    
    for (let i = 0; i < n; i++) {
      sumXY += logScales[i] * logCounts[i];
      sumX += logScales[i];
      sumY += logCounts[i];
      sumX2 += logScales[i] * logScales[i];
    }
    
    const slope = (n * sumXY - sumX * sumY) / (n * sumX2 - sumX * sumX);
    
    // Fractal dimension = |slope|
    return Math.abs(slope);
  }

  private findConnectedComponents(imageData: ImageData): Array<{
    pixels: number;
    bounds: { top: number; bottom: number; left: number; right: number };
  }> {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    const visited = new Uint8Array(width * height);
    const components: Array<{
      pixels: number;
      bounds: { top: number; bottom: number; left: number; right: number };
    }> = [];
    
    const isDarkPixel = (x: number, y: number): boolean => {
      const idx = (y * width + x) * 4;
      const gray = 0.299 * data[idx] + 0.587 * data[idx + 1] + 0.114 * data[idx + 2];
      return gray < 150;
    };
    
    const floodFill = (startX: number, startY: number) => {
      const stack = [[startX, startY]];
      const pixels: [number, number][] = [];
      let minX = startX, maxX = startX;
      let minY = startY, maxY = startY;
      
      while (stack.length > 0) {
        const [x, y] = stack.pop()!;
        const idx = y * width + x;
        
        if (x < 0 || x >= width || y < 0 || y >= height) continue;
        if (visited[idx]) continue;
        if (!isDarkPixel(x, y)) continue;
        
        visited[idx] = 1;
        pixels.push([x, y]);
        
        // Update bounds
        minX = Math.min(minX, x);
        maxX = Math.max(maxX, x);
        minY = Math.min(minY, y);
        maxY = Math.max(maxY, y);
        
        // 8-direction flood fill
        for (let dy = -1; dy <= 1; dy++) {
          for (let dx = -1; dx <= 1; dx++) {
            if (dx === 0 && dy === 0) continue;
            stack.push([x + dx, y + dy]);
          }
        }
      }
      
      return { pixels, bounds: { left: minX, right: maxX, top: minY, bottom: maxY } };
    };
    
    // Scan image
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = y * width + x;
        
        if (!visited[idx] && isDarkPixel(x, y)) {
          const component = floodFill(x, y);
          
          // Filter noise and too large components
          if (component.pixels.length >= 10 && component.pixels.length <= 500) {
            components.push({
              pixels: component.pixels.length,
              bounds: component.bounds
            });
          }
        }
      }
    }
    
    return components;
  }

  // ==================== CORE 6: COMPARE FINGERPRINTS ====================
  /**
   * So sánh 2 fingerprints bằng cosine similarity
   * Returns: 0-1 (1 = identical, 0 = completely different)
   */
  public compareFingerprints(f1: string, f2: string): number {
    try {
      // Decode base64 strings
      const vec1Str = atob(f1);
      const vec2Str = atob(f2);
      
      // Parse to arrays
      const vec1 = vec1Str.split('|').map(parseFloat);
      const vec2 = vec2Str.split('|').map(parseFloat);
      
      if (vec1.length !== vec2.length || vec1.length === 0) {
        return 0;
      }
      
      // Cosine similarity
      let dotProduct = 0;
      let norm1 = 0;
      let norm2 = 0;
      
      for (let i = 0; i < vec1.length; i++) {
        dotProduct += vec1[i] * vec2[i];
        norm1 += vec1[i] * vec1[i];
        norm2 += vec2[i] * vec2[i];
      }
      
      norm1 = Math.sqrt(norm1);
      norm2 = Math.sqrt(norm2);
      
      if (norm1 === 0 || norm2 === 0) return 0;
      
      const similarity = dotProduct / (norm1 * norm2);
      
      // Ensure 0-1 range (cosine similarity can be negative)
      return Math.max(0, similarity);
      
    } catch (error) {
      console.error('Error comparing fingerprints:', error);
      return 0;
    }
  }

  // ==================== CORE 7: MAIN CALCULATE METRICS ====================
  /**
   * Tính toán tất cả 10 chỉ số Delta Metrics
   */
  public calculateMetrics(imageData: ImageData): DeltaMetrics {
    return {
      inkDensity: this.calculateInkDensity(imageData),
      edgeTransitions: this.calculateEdgeTransitions(imageData),
      gridLineInterference: this.calculateGridLineInterference(imageData),
      symbolFrequency: this.calculateSymbolFrequency(imageData),
      whiteSpaceEntropy: this.calculateWhiteSpaceEntropy(imageData),
      strokeConnectivity: this.calculateStrokeConnectivity(imageData),
      symmetryScore: this.calculateSymmetryScore(imageData),
      verticalAlignment: this.calculateVerticalAlignment(imageData),
      colorHistogram: this.calculateColorHistogram(imageData),
      structuralComplexity: this.calculateStructuralComplexity(imageData)
    };
  }

  // ==================== SUPPORTING METHODS ====================
  
  private calculateStrokeConnectivity(imageData: ImageData): number {
    const components = this.findConnectedComponents(imageData);
    
    if (components.length === 0) return 0;
    
    // Tính connectivity dựa trên số lượng component và kích thước
    const avgPixels = components.reduce((sum, c) => sum + c.pixels, 0) / components.length;
    const maxPixels = Math.max(...components.map(c => c.pixels));
    
    // Connectivity score: các component lớn và ít -> connectivity cao
    return Math.min(1, avgPixels / 100) * Math.min(1, 10 / components.length);
  }

  private calculateColorHistogram(imageData: ImageData): { r: number, g: number, b: number } {
    const data = imageData.data;
    let totalR = 0, totalG = 0, totalB = 0;
    let count = 0;
    
    for (let i = 0; i < data.length; i += 4) {
      // Chỉ lấy pixel mực (tối)
      if (data[i] < 200 || data[i + 1] < 200 || data[i + 2] < 200) {
        totalR += data[i];
        totalG += data[i + 1];
        totalB += data[i + 2];
        count++;
      }
    }
    
    if (count === 0) {
      return { r: 0, g: 0, b: 0 };
    }
    
    return {
      r: totalR / count,
      g: totalG / count,
      b: totalB / count
    };
  }
}

// ==================== EXPORT SINGLETON ====================
export const deltaEngine = DeltaEngine.getInstance();