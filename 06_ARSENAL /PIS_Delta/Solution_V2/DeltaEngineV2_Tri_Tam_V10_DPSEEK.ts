// 📁 DeltaEngine.ts - VERSION 2.0
// KIẾN TRÚC SƯ TRƯỞNG: TRÍ TÂM V10
// PHƯƠNG PHÁP: TOÁN HỌC THUẦN TÚY - ZERO COST
// TASK: NÂNG CẤP V1 → V2 VỚI TOÁN HỌC THỰC SỰ

// ==================== CẤU TRÚC DỮ LIỆU ====================
export type Language = 'vi' | 'en' | 'zh';
export type GradingMode = 'IDENTITY' | 'BLIND_CODE';
export type MathTopic = 'ALGEBRA' | 'GEOMETRY' | 'COMBINATORICS' | 'MIXED';

export interface DeltaMetrics {
  inkDensity: number;
  edgeTransitions: number;
  gridLineInterference: number;
  symbolFrequency: number;
  whiteSpaceEntropy: number;
  strokeConnectivity: number;
  symmetryScore: number;
  verticalAlignment: number;
  colorHistogram: { r: number, g: number, b: number };
  structuralComplexity: number;
}

export interface WritingFingerprint {
  slantAngle: number;           // Góc nghiêng trung bình (độ)
  strokeDensity: number;        // Mật độ nét (0-1)
  strokeThickness: number;      // Độ dày nét trung bình (pixel)
  slantConsistency: number;     // Độ nhất quán góc nghiêng (0-1)
  baselineDrift: number;        // Độ trôi baseline (pixel)
  writingPressure: number;      // "Áp lực viết" từ biên độ gradient
  fingerprintVector: number[];  // Vector 10 chiều định danh
}

// ==================== ENGINE CHÍNH ====================
export class DeltaEngine {
  private static instance: DeltaEngine;
  
  private constructor() {
    // Private constructor cho singleton
  }
  
  public static getInstance(): DeltaEngine {
    if (!DeltaEngine.instance) {
      DeltaEngine.instance = new DeltaEngine();
    }
    return DeltaEngine.instance;
  }
  
  /**
   * 1. TÍNH TOÁN 10 CHỈ SỐ DELTA TỪ IMAGEDATA
   * Sử dụng toán học thực sự, không dùng mock data
   */
  public calculateMetrics(imageData: ImageData): DeltaMetrics {
    const { data, width, height } = imageData;
    
    // Phân tích cơ bản trước
    const grayscale = this.convertToGrayscale(data);
    const binary = this.applyAdaptiveThreshold(grayscale, width, height);
    
    return {
      inkDensity: this.calculateInkDensity(binary),
      edgeTransitions: this.calculateEdgeTransitions(grayscale, width, height),
      gridLineInterference: this.calculateGridLineInterference(grayscale, width, height),
      symbolFrequency: this.calculateSymbolFrequency(binary, width, height),
      whiteSpaceEntropy: this.calculateWhiteSpaceEntropy(grayscale, width, height),
      strokeConnectivity: this.calculateStrokeConnectivity(binary, width, height),
      symmetryScore: this.calculateSymmetryScore(binary, width, height),
      verticalAlignment: this.calculateVerticalAlignment(binary, width, height),
      colorHistogram: this.calculateColorHistogram(data),
      structuralComplexity: this.calculateStructuralComplexity(binary, width, height)
    };
  }
  
  /**
   * 1.1 ENTROPY SHANNON THỰC SỰ CHO WHITE SPACE
   * Công thức: H = -Σ p(x) * log2(p(x))
   * Ứng dụng: Phát hiện Geometry (nhiều khoảng trắng) vs Algebra (dày đặc công thức)
   */
  private calculateWhiteSpaceEntropy(grayscale: number[], width: number, height: number): number {
    const totalPixels = width * height;
    
    // Bước 1: Lấy phân phối cường độ sáng (0-255)
    const histogram = new Array(256).fill(0);
    for (let i = 0; i < grayscale.length; i++) {
      histogram[grayscale[i]]++;
    }
    
    // Bước 2: Tính xác suất p(x)
    const probabilities = histogram.map(count => count / totalPixels);
    
    // Bước 3: Tính Shannon Entropy
    let entropy = 0;
    for (const p of probabilities) {
      if (p > 0) {
        entropy -= p * Math.log2(p);
      }
    }
    
    // Bước 4: Chuẩn hóa về 0-1
    // Max entropy với 256 bins: log2(256) = 8
    return entropy / 8;
  }
  
  /**
   * 1.2 TÌM GRID LINE INTERFERENCE BẰNG HORIZONTAL/VERTICAL PROJECTION
   * Phương pháp: Chiếu ngang/dọc → FFT → Tìm peak lặp lại
   */
  private calculateGridLineInterference(grayscale: number[], width: number, height: number): number {
    // Bước 1: Tính horizontal projection
    const horizontalProjection = new Array(height).fill(0);
    for (let y = 0; y < height; y++) {
      let rowSum = 0;
      for (let x = 0; x < width; x++) {
        rowSum += grayscale[y * width + x];
      }
      horizontalProjection[y] = rowSum / width;
    }
    
    // Bước 2: Tính vertical projection
    const verticalProjection = new Array(width).fill(0);
    for (let x = 0; x < width; x++) {
      let colSum = 0;
      for (let y = 0; y < height; y++) {
        colSum += grayscale[y * width + x];
      }
      verticalProjection[x] = colSum / height;
    }
    
    // Bước 3: Phát hiện peak lặp lại bằng Auto-correlation
    const horizontalPeriodicity = this.detectPeriodicity(horizontalProjection);
    const verticalPeriodicity = this.detectPeriodicity(verticalProjection);
    
    // Bước 4: Kết hợp hai hướng
    return (horizontalPeriodicity + verticalPeriodicity) / 2;
  }
  
  /**
   * Phát hiện tính tuần hoàn trong mảng bằng auto-correlation
   */
  private detectPeriodicity(signal: number[]): number {
    const n = signal.length;
    const normalizedSignal = this.normalizeArray(signal);
    
    // Tính auto-correlation
    const correlations: number[] = [];
    for (let lag = 1; lag < n / 2; lag++) {
      let correlation = 0;
      for (let i = 0; i < n - lag; i++) {
        correlation += normalizedSignal[i] * normalizedSignal[i + lag];
      }
      correlation /= (n - lag);
      correlations.push(correlation);
    }
    
    // Tìm peak lặp lại (local maxima cách đều)
    const peaks = this.findPeaks(correlations);
    if (peaks.length < 2) return 0;
    
    // Tính độ đều đặn của các peak
    const intervals: number[] = [];
    for (let i = 1; i < peaks.length; i++) {
      intervals.push(peaks[i] - peaks[i - 1]);
    }
    
    if (intervals.length === 0) return 0;
    
    // Tính hệ số biến thiên (CV) - nhỏ hơn → đều hơn
    const mean = intervals.reduce((a, b) => a + b) / intervals.length;
    const variance = intervals.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / intervals.length;
    const cv = Math.sqrt(variance) / mean;
    
    // Chuẩn hóa: CV nhỏ → periodicity cao
    return Math.max(0, 1 - cv);
  }
  
  /**
   * 1.3 SOBEL FILTER THỰC SỰ CHO EDGE TRANSITIONS
   * Kernel Sobel: Gx = [[-1,0,1],[-2,0,2],[-1,0,1]]
   *               Gy = [[-1,-2,-1],[0,0,0],[1,2,1]]
   */
  private calculateEdgeTransitions(grayscale: number[], width: number, height: number): number {
    // Kernel Sobel
    const sobelX = [
      [-1, 0, 1],
      [-2, 0, 2],
      [-1, 0, 1]
    ];
    
    const sobelY = [
      [-1, -2, -1],
      [0, 0, 0],
      [1, 2, 1]
    ];
    
    const gradientMagnitudes: number[] = [];
    
    // Áp dụng convolution (bỏ viền 1 pixel)
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        let gx = 0;
        let gy = 0;
        
        // Tính convolution với kernel 3x3
        for (let ky = -1; ky <= 1; ky++) {
          for (let kx = -1; kx <= 1; kx++) {
            const pixelValue = grayscale[(y + ky) * width + (x + kx)];
            gx += pixelValue * sobelX[ky + 1][kx + 1];
            gy += pixelValue * sobelY[ky + 1][kx + 1];
          }
        }
        
        // Tính độ lớn gradient
        const magnitude = Math.sqrt(gx * gx + gy * gy);
        gradientMagnitudes.push(magnitude);
      }
    }
    
    // Tính giá trị edge transitions (trung bình gradient magnitude)
    if (gradientMagnitudes.length === 0) return 0;
    const sum = gradientMagnitudes.reduce((a, b) => a + b, 0);
    const avgMagnitude = sum / gradientMagnitudes.length;
    
    // Chuẩn hóa về 0-1 (giả định max gradient ~ 1800 với ảnh 8-bit)
    return Math.min(1, avgMagnitude / 1800);
  }
  
  /**
   * 2. GENERATE FINGERPRINT - VECTOR ĐỊNH DANH DUY NHẤT
   * Trích xuất từ góc nghiêng, độ dày nét, mật độ stroke
   * KHÔNG DÙNG PLACEHOLDER - TÍNH TOÁN THỰC SỰ
   */
  public generateFingerprint(metrics: DeltaMetrics, imageData: ImageData): WritingFingerprint {
    const { data, width, height } = imageData;
    const grayscale = this.convertToGrayscale(data);
    
    // Tính các đặc trưng viết tay thực sự
    const slantAngle = this.calculateAverageSlant(grayscale, width, height);
    const strokeDensity = this.calculateStrokeDensity(grayscale, width, height);
    const strokeThickness = this.calculateStrokeThickness(grayscale, width, height);
    const slantConsistency = this.calculateSlantConsistency(grayscale, width, height);
    const baselineDrift = this.calculateBaselineDrift(grayscale, width, height);
    const writingPressure = this.estimateWritingPressure(grayscale, width, height);
    
    // Tạo vector đặc trưng 10 chiều
    const fingerprintVector = [
      slantAngle / 45,                          // Normalized angle (0-1)
      strokeDensity,
      strokeThickness / 5,                      // Normalized (giả định max 5px)
      slantConsistency,
      baselineDrift / 20,                       // Normalized (giả định max 20px drift)
      writingPressure,
      metrics.inkDensity,
      metrics.edgeTransitions,
      metrics.symmetryScore,
      metrics.verticalAlignment
    ];
    
    return {
      slantAngle,
      strokeDensity,
      strokeThickness,
      slantConsistency,
      baselineDrift,
      writingPressure,
      fingerprintVector
    };
  }
  
  /**
   * 2.1 TÍNH GÓC NGHIÊNG TRUNG BÌNH BẰNG GRADIENT
   * Phương pháp: Tính gradient → góc gradient → trung bình có trọng số
   */
  private calculateAverageSlant(grayscale: number[], width: number, height: number): number {
    const angles: number[] = [];
    
    // Dùng Sobel để tính gradient
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        // Tính gradient đơn giản (prewitt)
        const gx = (
          grayscale[(y-1)*width + (x+1)] + grayscale[y*width + (x+1)] + grayscale[(y+1)*width + (x+1)] -
          grayscale[(y-1)*width + (x-1)] - grayscale[y*width + (x-1)] - grayscale[(y+1)*width + (x-1)]
        );
        
        const gy = (
          grayscale[(y+1)*width + (x-1)] + grayscale[(y+1)*width + x] + grayscale[(y+1)*width + (x+1)] -
          grayscale[(y-1)*width + (x-1)] - grayscale[(y-1)*width + x] - grayscale[(y-1)*width + (x+1)]
        );
        
        // Chỉ xét điểm có gradient đủ lớn (có thể là nét)
        const magnitude = Math.sqrt(gx * gx + gy * gy);
        if (magnitude > 10) {  // Ngưỡng
          const angle = Math.atan2(gy, gx) * (180 / Math.PI);
          // Chuyển góc về -90 đến 90 độ (góc nghiêng viết)
          let slantAngle = angle;
          if (slantAngle > 90) slantAngle -= 180;
          if (slantAngle < -90) slantAngle += 180;
          
          angles.push(slantAngle);
        }
      }
    }
    
    if (angles.length === 0) return 0;
    
    // Tính góc trung bình (xử lý góc vòng tròn)
    let sumSin = 0;
    let sumCos = 0;
    
    for (const angle of angles) {
      const rad = angle * (Math.PI / 180);
      sumSin += Math.sin(rad);
      sumCos += Math.cos(rad);
    }
    
    const avgAngle = Math.atan2(sumSin, sumCos) * (180 / Math.PI);
    return avgAngle;
  }
  
  /**
   * 2.2 TÍNH MẬT ĐỘ STROKE (STROKE DENSITY)
   */
  private calculateStrokeDensity(grayscale: number[], width: number, height: number): number {
    const binary = this.applyAdaptiveThreshold(grayscale, width, height);
    let strokePixels = 0;
    
    for (let i = 0; i < binary.length; i++) {
      if (binary[i] === 0) {  // Pixel đen (stroke)
        strokePixels++;
      }
    }
    
    return strokePixels / binary.length;
  }
  
  /**
   * 2.3 TÍNH ĐỘ DÀY NÉT TRUNG BÌNH
   * Phương pháp: Distance Transform đơn giản
   */
  private calculateStrokeThickness(grayscale: number[], width: number, height: number): number {
    const binary = this.applyAdaptiveThreshold(grayscale, width, height);
    const thicknesses: number[] = [];
    
    // Lấy mẫu ngẫu nhiên các điểm stroke
    for (let sample = 0; sample < 100; sample++) {
      const x = Math.floor(Math.random() * (width - 10)) + 5;
      const y = Math.floor(Math.random() * (height - 10)) + 5;
      
      if (binary[y * width + x] === 0) {  // Là điểm stroke
        // Đo độ dày theo hướng vuông góc với gradient
        const thickness = this.measureStrokeThicknessAtPoint(binary, width, height, x, y);
        if (thickness > 0) {
          thicknesses.push(thickness);
        }
      }
    }
    
    if (thicknesses.length === 0) return 1;
    return thicknesses.reduce((a, b) => a + b) / thicknesses.length;
  }
  
  /**
   * 3. SO SÁNH FINGERPRINT - TÍNH ĐỘ TƯƠNG ĐỒNG (0-1)
   * Cosine similarity cho vector đặc trưng
   */
  public compareFingerprints(f1: WritingFingerprint, f2: WritingFingerprint): number {
    const v1 = f1.fingerprintVector;
    const v2 = f2.fingerprintVector;
    
    if (v1.length !== v2.length) {
      throw new Error('Fingerprint vectors must have same length');
    }
    
    // Tính cosine similarity
    let dotProduct = 0;
    let norm1 = 0;
    let norm2 = 0;
    
    for (let i = 0; i < v1.length; i++) {
      dotProduct += v1[i] * v2[i];
      norm1 += v1[i] * v1[i];
      norm2 += v2[i] * v2[i];
    }
    
    if (norm1 === 0 || norm2 === 0) return 0;
    
    const cosineSimilarity = dotProduct / (Math.sqrt(norm1) * Math.sqrt(norm2));
    
    // Chuyển về 0-1 với 1 là giống nhất
    return (cosineSimilarity + 1) / 2;
  }
  
  /**
   * 4. CLUSTERING HỌC SINH DỰA TRÊN FINGERPRINT
   */
  public clusterStudents(
    fingerprints: Array<{studentId: string; fingerprint: WritingFingerprint}>,
    similarityThreshold: number = 0.8
  ): Array<{clusterId: number; students: string[]; centroid: number[]}> {
    
    if (fingerprints.length === 0) return [];
    
    const clusters: Array<{
      clusterId: number;
      students: string[];
      centroid: number[];
      fingerprints: WritingFingerprint[];
    }> = [];
    
    // Bắt đầu với học sinh đầu tiên
    clusters.push({
      clusterId: 0,
      students: [fingerprints[0].studentId],
      centroid: fingerprints[0].fingerprint.fingerprintVector,
      fingerprints: [fingerprints[0].fingerprint]
    });
    
    // Xử lý từng học sinh còn lại
    for (let i = 1; i < fingerprints.length; i++) {
      let assigned = false;
      
      // Tìm cluster gần nhất
      for (const cluster of clusters) {
        const similarity = this.compareFingerprints(
          fingerprints[i].fingerprint,
          { fingerprintVector: cluster.centroid } as WritingFingerprint
        );
        
        if (similarity >= similarityThreshold) {
          // Thêm vào cluster này
          cluster.students.push(fingerprints[i].studentId);
          cluster.fingerprints.push(fingerprints[i].fingerprint);
          
          // Cập nhật centroid
          cluster.centroid = this.updateCentroid(cluster.fingerprints);
          assigned = true;
          break;
        }
      }
      
      // Nếu không tìm được cluster phù hợp, tạo mới
      if (!assigned) {
        clusters.push({
          clusterId: clusters.length,
          students: [fingerprints[i].studentId],
          centroid: fingerprints[i].fingerprint.fingerprintVector,
          fingerprints: [fingerprints[i].fingerprint]
        });
      }
    }
    
    // Chuyển đổi kết quả
    return clusters.map(cluster => ({
      clusterId: cluster.clusterId,
      students: cluster.students,
      centroid: cluster.centroid
    }));
  }
  
  // ==================== UTILITY FUNCTIONS ====================
  
  private convertToGrayscale(data: Uint8ClampedArray): number[] {
    const grayscale: number[] = [];
    
    for (let i = 0; i < data.length; i += 4) {
      const r = data[i];
      const g = data[i + 1];
      const b = data[i + 2];
      // Công thức chuyển grayscale chuẩn
      const gray = 0.299 * r + 0.587 * g + 0.114 * b;
      grayscale.push(gray);
    }
    
    return grayscale;
  }
  
  private applyAdaptiveThreshold(grayscale: number[], width: number, height: number): number[] {
    // Adaptive threshold đơn giản
    const binary: number[] = [];
    const blockSize = 31;
    const C = 10;
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        // Tính giá trị trung bình local
        let sum = 0;
        let count = 0;
        
        for (let dy = -blockSize/2; dy <= blockSize/2; dy++) {
          for (let dx = -blockSize/2; dx <= blockSize/2; dx++) {
            const ny = y + dy;
            const nx = x + dx;
            
            if (ny >= 0 && ny < height && nx >= 0 && nx < width) {
              sum += grayscale[ny * width + nx];
              count++;
            }
          }
        }
        
        const localMean = sum / count;
        const currentPixel = grayscale[y * width + x];
        
        // Ngưỡng adaptive
        binary.push(currentPixel < localMean - C ? 0 : 255);
      }
    }
    
    return binary;
  }
  
  private findPeaks(signal: number[]): number[] {
    const peaks: number[] = [];
    const threshold = 0.5; // Ngưỡng
    
    for (let i = 1; i < signal.length - 1; i++) {
      if (signal[i] > signal[i-1] && signal[i] > signal[i+1] && signal[i] > threshold) {
        peaks.push(i);
      }
    }
    
    return peaks;
  }
  
  private normalizeArray(arr: number[]): number[] {
    const min = Math.min(...arr);
    const max = Math.max(...arr);
    const range = max - min;
    
    if (range === 0) return arr.map(() => 0);
    
    return arr.map(val => (val - min) / range);
  }
  
  private measureStrokeThicknessAtPoint(
    binary: number[], width: number, height: number, x: number, y: number
  ): number {
    // Đo theo 4 hướng
    let thickness = 0;
    
    // Hướng ngang
    let left = 0;
    let right = 0;
    
    // Đếm pixel stroke liên tiếp về bên trái
    for (let dx = 0; x - dx >= 0 && binary[y * width + (x - dx)] === 0; dx++) {
      left++;
    }
    
    // Đếm pixel stroke liên tiếp về bên phải
    for (let dx = 0; x + dx < width && binary[y * width + (x + dx)] === 0; dx++) {
      right++;
    }
    
    thickness = Math.max(thickness, left + right - 1);
    
    // Hướng dọc
    let up = 0;
    let down = 0;
    
    for (let dy = 0; y - dy >= 0 && binary[(y - dy) * width + x] === 0; dy++) {
      up++;
    }
    
    for (let dy = 0; y + dy < height && binary[(y + dy) * width + x] === 0; dy++) {
      down++;
    }
    
    thickness = Math.max(thickness, up + down - 1);
    
    return thickness;
  }
  
  private updateCentroid(fingerprints: WritingFingerprint[]): number[] {
    if (fingerprints.length === 0) return [];
    
    const vectorLength = fingerprints[0].fingerprintVector.length;
    const centroid = new Array(vectorLength).fill(0);
    
    for (const fp of fingerprints) {
      for (let i = 0; i < vectorLength; i++) {
        centroid[i] += fp.fingerprintVector[i];
      }
    }
    
    for (let i = 0; i < vectorLength; i++) {
      centroid[i] /= fingerprints.length;
    }
    
    return centroid;
  }
  
  private calculateInkDensity(binary: number[]): number {
    let inkPixels = 0;
    for (const pixel of binary) {
      if (pixel === 0) inkPixels++;
    }
    return inkPixels / binary.length;
  }
  
  private calculateSymbolFrequency(binary: number[], width: number, height: number): number {
    // Phát hiện connected components (ký hiệu)
    const visited = new Array(binary.length).fill(false);
    const components: number[] = [];
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = y * width + x;
        if (binary[idx] === 0 && !visited[idx]) {
          const size = this.floodFill(binary, visited, width, height, x, y);
          if (size > 2) { // Loại bỏ nhiễu
            components.push(size);
          }
        }
      }
    }
    
    return components.length / (width * height) * 1000; // Normalize
  }
  
  private floodFill(
    binary: number[], visited: boolean[], width: number, height: number,
    x: number, y: number
  ): number {
    const stack = [[x, y]];
    let size = 0;
    
    while (stack.length > 0) {
      const [cx, cy] = stack.pop()!;
      const idx = cy * width + cx;
      
      if (cx < 0 || cx >= width || cy < 0 || cy >= height) continue;
      if (visited[idx] || binary[idx] !== 0) continue;
      
      visited[idx] = true;
      size++;
      
      // 4-direction connectivity
      stack.push([cx + 1, cy]);
      stack.push([cx - 1, cy]);
      stack.push([cx, cy + 1]);
      stack.push([cx, cy - 1]);
    }
    
    return size;
  }
  
  private calculateStrokeConnectivity(binary: number[], width: number, height: number): number {
    const visited = new Array(binary.length).fill(false);
    let totalComponents = 0;
    let totalPixels = 0;
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = y * width + x;
        if (binary[idx] === 0 && !visited[idx]) {
          const size = this.floodFill(binary, visited, width, height, x, y);
          totalComponents++;
          totalPixels += size;
        }
      }
    }
    
    if (totalComponents === 0) return 0;
    return totalPixels / totalComponents; // Average component size
  }
  
  private calculateSymmetryScore(binary: number[], width: number, height: number): number {
    // Kiểm tra đối xứng trục dọc
    let matches = 0;
    let comparisons = 0;
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < Math.floor(width / 2); x++) {
        const leftIdx = y * width + x;
        const rightIdx = y * width + (width - 1 - x);
        
        if (binary[leftIdx] === binary[rightIdx]) {
          matches++;
        }
        comparisons++;
      }
    }
    
    return comparisons > 0 ? matches / comparisons : 0;
  }
  
  private calculateVerticalAlignment(binary: number[], width: number, height: number): number {
    // Tính vertical projection variance
    const verticalProjection = new Array(width).fill(0);
    
    for (let x = 0; x < width; x++) {
      for (let y = 0; y < height; y++) {
        if (binary[y * width + x] === 0) {
          verticalProjection[x]++;
        }
      }
    }
    
    // Tính độ lệch chuẩn (standard deviation)
    const mean = verticalProjection.reduce((a, b) => a + b) / width;
    const variance = verticalProjection.reduce((sum, val) => 
      sum + Math.pow(val - mean, 2), 0) / width;
    
    // Chuẩn hóa: variance nhỏ → căn lề tốt
    const maxVariance = height * 0.5; // Giả định worst case
    return Math.max(0, 1 - Math.sqrt(variance) / maxVariance);
  }
  
  private calculateColorHistogram(data: Uint8ClampedArray): { r: number; g: number; b: number } {
    let totalR = 0, totalG = 0, totalB = 0;
    let count = 0;
    
    for (let i = 0; i < data.length; i += 4) {
      const r = data[i];
      const g = data[i + 1];
      const b = data[i + 2];
      
      // Chỉ lấy pixel tối (mực)
      if (r < 200 || g < 200 || b < 200) {
        totalR += r;
        totalG += g;
        totalB += b;
        count++;
      }
    }
    
    if (count === 0) return { r: 0, g: 0, b: 0 };
    
    return {
      r: totalR / count / 255,
      g: totalG / count / 255,
      b: totalB / count / 255
    };
  }
  
  private calculateStructuralComplexity(binary: number[], width: number, height: number): number {
    // Dùng entropy của binary image
    let blackPixels = 0;
    let whitePixels = 0;
    
    for (const pixel of binary) {
      if (pixel === 0) blackPixels++;
      else whitePixels++;
    }
    
    const total = binary.length;
    const pBlack = blackPixels / total;
    const pWhite = whitePixels / total;
    
    let entropy = 0;
    if (pBlack > 0) entropy -= pBlack * Math.log2(pBlack);
    if (pWhite > 0) entropy -= pWhite * Math.log2(pWhite);
    
    // Normalize (max entropy với 2 bins = 1)
    return entropy;
  }
  
  private calculateSlantConsistency(grayscale: number[], width: number, height: number): number {
    // Tính độ nhất quán góc nghiêng
    const angles = this.collectSlantAngles(grayscale, width, height);
    if (angles.length === 0) return 0;
    
    // Tính standard deviation
    const mean = angles.reduce((a, b) => a + b) / angles.length;
    const variance = angles.reduce((sum, angle) => 
      sum + Math.pow(angle - mean, 2), 0) / angles.length;
    
    // Chuẩn hóa: std nhỏ → nhất quán cao
    const std = Math.sqrt(variance);
    return Math.max(0, 1 - std / 30); // Giả định max std = 30 độ
  }
  
  private calculateBaselineDrift(grayscale: number[], width: number, height: number): number {
    // Tìm baseline từ horizontal projection
    const horizontalProjection = new Array(height).fill(0);
    
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        if (grayscale[y * width + x] < 128) {
          horizontalProjection[y]++;
        }
      }
    }
    
    // Tìm các baseline (local maxima)
    const baselines: number[] = [];
    for (let y = 1; y < height - 1; y++) {
      if (horizontalProjection[y] > horizontalProjection[y-1] && 
          horizontalProjection[y] > horizontalProjection[y+1]) {
        baselines.push(y);
      }
    }
    
    if (baselines.length < 2) return 0;
    
    // Tính độ trôi (sự thay đổi vị trí baseline)
    let totalDrift = 0;
    for (let i = 1; i < baselines.length; i++) {
      totalDrift += Math.abs(baselines[i] - baselines[i-1]);
    }
    
    return totalDrift / (baselines.length - 1);
  }
  
  private estimateWritingPressure(grayscale: number[], width: number, height: number): number {
    // Ước lượng "áp lực viết" từ gradient magnitude
    const sobelValues: number[] = [];
    
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        const gx = (
          grayscale[(y-1)*width + (x+1)] + grayscale[y*width + (x+1)] + grayscale[(y+1)*width + (x+1)] -
          grayscale[(y-1)*width + (x-1)] - grayscale[y*width + (x-1)] - grayscale[(y+1)*width + (x-1)]
        );
        
        const gy = (
          grayscale[(y+1)*width + (x-1)] + grayscale[(y+1)*width + x] + grayscale[(y+1)*width + (x+1)] -
          grayscale[(y-1)*width + (x-1)] - grayscale[(y-1)*width + x] - grayscale[(y-1)*width + (x+1)]
        );
        
        const magnitude = Math.sqrt(gx * gx + gy * gy);
        sobelValues.push(magnitude);
      }
    }
    
    if (sobelValues.length === 0) return 0;
    
    // Trung bình gradient magnitude → ước lượng áp lực
    const avgMagnitude = sobelValues.reduce((a, b) => a + b) / sobelValues.length;
    return Math.min(1, avgMagnitude / 500); // Normalize
  }
  
  private collectSlantAngles(grayscale: number[], width: number, height: number): number[] {
    const angles: number[] = [];
    
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        const gx = (
          grayscale[(y-1)*width + (x+1)] + grayscale[y*width + (x+1)] + grayscale[(y+1)*width + (x+1)] -
          grayscale[(y-1)*width + (x-1)] - grayscale[y*width + (x-1)] - grayscale[(y+1)*width + (x-1)]
        );
        
        const gy = (
          grayscale[(y+1)*width + (x-1)] + grayscale[(y+1)*width + x] + grayscale[(y+1)*width + (x+1)] -
          grayscale[(y-1)*width + (x-1)] - grayscale[(y-1)*width + x] - grayscale[(y-1)*width + (x+1)]
        );
        
        const magnitude = Math.sqrt(gx * gx + gy * gy);
        if (magnitude > 10) {
          const angle = Math.atan2(gy, gx) * (180 / Math.PI);
          let slantAngle = angle;
          if (slantAngle > 90) slantAngle -= 180;
          if (slantAngle < -90) slantAngle += 180;
          angles.push(slantAngle);
        }
      }
    }
    
    return angles;
  }
}

// ==================== EXPORT SINGLETON ====================
export const deltaEngine = DeltaEngine.getInstance();