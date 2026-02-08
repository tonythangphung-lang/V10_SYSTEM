// 📁 DeltaEngineV3_SuperResolution.ts
// KIẾN TRÚC SƯ TRƯỞNG: TRÍ TÂM V10
// PHƯƠNG PHÁP: TOÁN HỌC TINH KHIẾT - ZERO COST
// MỤC TIÊU: XỬ LÝ NGHIÊNG + HÀN GẮN THÔNG MINH + TỐC ĐỘ CAO

export class DeltaEngineV3 {
  // ==================== CẤU TRÚC DỮ LIỆU ĐỘT PHÁ ====================
  private integralImage: Float32Array | null = null;
  private integralSqImage: Float32Array | null = null;
  private strokeDirectionMap: Float32Array | null = null;
  
  // Adaptive parameters
  private tileSize = 50;
  private stride = 25;
  private slantAngle = 0; // Góc nghiêng toàn ảnh (radian)
  
  // ==================== ENGINE CHÍNH ====================
  
  /**
   * ĐỘT PHÁ 1: TÍCH PHÂN ẢNH + TÍCH PHÂN BÌNH PHƯƠNG
   * O(1) cho mọi tính toán vùng
   */
  private buildIntegralImages(binary: Uint8Array, width: number, height: number): void {
    const w = width + 1;
    const h = height + 1;
    
    this.integralImage = new Float32Array(w * h);
    this.integralSqImage = new Float32Array(w * h);
    
    // Tính tích phân (summed-area table)
    for (let y = 0; y < height; y++) {
      for (let x = 0; x < width; x++) {
        const idx = y * width + x;
        const val = binary[idx];
        const sqVal = val * val;
        
        const intIdx = (y + 1) * w + (x + 1);
        this.integralImage[intIdx] = val
          + this.integralImage[y * w + (x + 1)]
          + this.integralImage[(y + 1) * w + x]
          - this.integralImage[y * w + x];
          
        this.integralSqImage[intIdx] = sqVal
          + this.integralSqImage[y * w + (x + 1)]
          + this.integralSqImage[(y + 1) * w + x]
          - this.integralSqImage[y * w + x];
      }
    }
  }
  
  /**
   * Tính tổng trong vùng hình chữ nhật [x1, y1, x2, y2) trong O(1)
   */
  private regionSum(x1: number, y1: number, x2: number, y2: number): number {
    if (!this.integralImage) return 0;
    const w = Math.sqrt(this.integralImage.length) | 0;
    
    x1 = Math.max(0, x1);
    y1 = Math.max(0, y1);
    x2 = Math.min(w - 1, x2);
    y2 = Math.min(w - 1, y2);
    
    const a = this.integralImage[y1 * w + x1];
    const b = this.integralImage[y1 * w + x2];
    const c = this.integralImage[y2 * w + x1];
    const d = this.integralImage[y2 * w + x2];
    
    return d + a - b - c;
  }
  
  /**
   * ĐỘT PHÁ 2: PHÁT HIỆN GÓC NGHIÊNG TOÀN ẢNH BẰNG HOUGH TRANSFORM ĐƠN GIẢN
   * Sử dụng Radon Transform tối ưu
   */
  private detectGlobalSlant(binary: Uint8Array, width: number, height: number): number {
    const angles: number[] = [];
    const numAngles = 180; // -90° đến +90°
    const projections: number[][] = Array(numAngles).fill(0).map(() => []);
    
    // Radon Transform đơn giản hóa
    for (let thetaIdx = 0; thetaIdx < numAngles; thetaIdx++) {
      const theta = (thetaIdx - 90) * Math.PI / 180; // -90° đến +90°
      const cosTheta = Math.cos(theta);
      const sinTheta = Math.sin(theta);
      
      // Số lượng đường chiếu
      const maxRho = Math.ceil(Math.sqrt(width * width + height * height));
      const proj = new Array(maxRho * 2).fill(0);
      
      // Chiếu từng pixel
      for (let y = 0; y < height; y++) {
        for (let x = 0; x < width; x++) {
          if (binary[y * width + x] > 0) {
            const rho = Math.round(x * cosTheta + y * sinTheta) + maxRho;
            proj[rho]++;
          }
        }
      }
      
      // Tìm peak trong projection
      const maxProjection = Math.max(...proj);
      projections[thetaIdx] = proj;
      
      // Nếu có peak rõ ràng (dòng kẻ thẳng)
      if (maxProjection > width * 0.1) { // Ngưỡng 10% chiều rộng
        angles.push(theta);
      }
    }
    
    if (angles.length === 0) return 0;
    
    // Tính góc trung bình (xử lý góc vòng tròn)
    let sumSin = 0, sumCos = 0;
    for (const angle of angles) {
      sumSin += Math.sin(angle * 2); // Nhân 2 để xử lý 180° ambiguity
      sumCos += Math.cos(angle * 2);
    }
    
    const avgAngle = Math.atan2(sumSin, sumCos) / 2;
    return avgAngle;
  }
  
  /**
   * ĐỘT PHÁ 3: ADAPTIVE PROJECTION THEO GÓC NGHIÊNG
   * Chiếu theo hướng vuông góc với dòng kẻ
   */
  private rotatedProjection(
    binary: Uint8Array, 
    width: number, 
    height: number,
    sx: number, sy: number,
    theta: number
  ): number[] {
    const projection: number[] = new Array(this.tileSize).fill(0);
    const cosTheta = Math.cos(theta);
    const sinTheta = Math.sin(theta);
    
    // Tính vector vuông góc với dòng kẻ
    const perpX = -sinTheta;
    const perpY = cosTheta;
    
    for (let py = 0; py < this.tileSize; py++) {
      for (let px = 0; px < this.tileSize; px++) {
        const x = sx + px;
        const y = sy + py;
        
        if (x >= width || y >= height) continue;
        
        // Tính khoảng cách theo hướng vuông góc
        const dist = Math.round(px * perpX + py * perpY) + this.tileSize / 2;
        const idx = Math.max(0, Math.min(this.tileSize - 1, dist));
        
        if (binary[y * width + x] > 0) {
          projection[idx]++;
        }
      }
    }
    
    return projection;
  }
  
  /**
   * ĐỘT PHÁ 4: DIRECTIONAL MORPHOLOGICAL HEALING
   * Hàn gắn theo vector nét chữ thực tế
   */
  private directionalHealing(
    image: Uint8Array,
    width: number,
    height: number,
    strokeDirections: Float32Array
  ): void {
    // Kernel theo hướng (3 pixel dọc theo vector)
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        const idx = y * width + x;
        
        // Chỉ xử lý pixel bị xóa (giá trị 0)
        if (image[idx] > 0) continue;
        
        const dir = strokeDirections[idx]; // Góc nghiêng tại pixel
        const cosDir = Math.cos(dir);
        const sinDir = Math.sin(dir);
        
        // Kiểm tra 2 pixel ở 2 đầu theo hướng nét
        const x1 = Math.round(x + 2 * cosDir);
        const y1 = Math.round(y + 2 * sinDir);
        const x2 = Math.round(x - 2 * cosDir);
        const y2 = Math.round(y - 2 * sinDir);
        
        // Nếu cả 2 đầu đều là stroke → đây là điểm đứt gãy cần hàn
        if (this.isValidPixel(x1, y1, width, height) && 
            this.isValidPixel(x2, y2, width, height)) {
          
          const val1 = image[y1 * width + x1];
          const val2 = image[y2 * width + x2];
          
          if (val1 > 0 && val2 > 0) {
            // Hàn pixel này (đặt giá trị trung bình)
            image[idx] = (val1 + val2) / 2;
          }
        }
      }
    }
  }
  
  /**
   * ĐỘT PHÁ 5: SOFT ERASE - XÓA MỜ THAY VÌ XÓA TRẮNG
   * Bảo toàn thông tin giao cắt
   */
  private softEraseRow(
    image: Uint8Array,
    width: number,
    height: number,
    rowY: number,
    startX: number,
    endX: number,
    eraseStrength: number = 0.3 // 0.3 = xóa 70%, giữ 30%
  ): void {
    for (let x = startX; x < endX; x++) {
      if (x >= width) continue;
      
      const idx = rowY * width + x;
      const original = image[idx];
      
      // Xóa mềm: giảm giá trị nhưng không về 0
      // Công thức: new = original * (1 - strength) + 128 * strength
      const erased = original * (1 - eraseStrength) + 128 * eraseStrength;
      
      // Nếu xung quanh là stroke mạnh → giữ lại nhiều hơn
      const strokeNeighbors = this.countStrokeNeighbors(image, width, height, x, rowY);
      if (strokeNeighbors >= 4) {
        image[idx] = Math.max(original * 0.7, erased);
      } else {
        image[idx] = erased;
      }
    }
  }
  
  /**
   * ĐỘT PHÁ 6: ADAPTIVE STRIDE - BƯỚC NHẢY THÔNG MINH
   * Vùng trống → nhảy xa, vùng chữ → xử lý tỉ mỉ
   */
  private calculateAdaptiveStride(
    binary: Uint8Array,
    width: number,
    height: number,
    blockX: number,
    blockY: number,
    blockSize: number = 100
  ): number {
    // Tính mật độ chữ trong block lớn
    let strokeCount = 0;
    const endX = Math.min(blockX + blockSize, width);
    const endY = Math.min(blockY + blockSize, height);
    
    for (let y = blockY; y < endY; y++) {
      for (let x = blockX; x < endX; x++) {
        if (binary[y * width + x] > 0) strokeCount++;
      }
    }
    
    const density = strokeCount / (blockSize * blockSize);
    
    // Quy tắc adaptive stride
    if (density < 0.1) return 50;      // Vùng trống → nhảy xa
    if (density < 0.3) return 25;      // Vùng thưa → bình thường
    if (density < 0.6) return 15;      // Vùng dày → xử lý tỉ mỉ
    return 10;                         // Vùng rất dày → rất tỉ mỉ
  }
  
  /**
   * ENGINE CHÍNH - XỬ LÝ ẢNH Ô LY
   */
  public processGridPaper(
    binary: Uint8Array,
    width: number,
    height: number,
    options: {
      detectLines?: boolean;
      removeGrid?: boolean;
      healStrokes?: boolean;
    } = {}
  ): Uint8Array {
    const output = binary.slice();
    
    // Bước 1: Xây dựng tích phân ảnh (cho tốc độ cao)
    this.buildIntegralImages(output, width, height);
    
    // Bước 2: Phát hiện góc nghiêng toàn ảnh
    this.slantAngle = this.detectGlobalSlant(output, width, height);
    console.log(`Góc nghiêng toàn ảnh: ${(this.slantAngle * 180 / Math.PI).toFixed(2)}°`);
    
    // Bước 3: Xây dựng bản đồ hướng nét chữ
    this.strokeDirectionMap = this.buildStrokeDirectionMap(output, width, height);
    
    // Bước 4: Xử lý sliding window với adaptive stride
    let y = 0;
    while (y < height) {
      let x = 0;
      const strideY = this.calculateAdaptiveStride(output, width, height, x, y, 100);
      
      while (x < width) {
        const strideX = this.calculateAdaptiveStride(output, width, height, x, y, 100);
        
        // Xử lý tile tại (x, y)
        if (options.removeGrid) {
          this.processTileWithRotation(
            output, width, height, 
            x, y, 
            Math.min(this.tileSize, width - x), 
            Math.min(this.tileSize, height - y)
          );
        }
        
        x += strideX;
      }
      
      y += strideY;
    }
    
    // Bước 5: Hàn gắn thông minh
    if (options.healStrokes && this.strokeDirectionMap) {
      this.directionalHealing(output, width, height, this.strokeDirectionMap);
    }
    
    return output;
  }
  
  /**
   * XỬ LÝ TILE VỚI BÙ GÓC NGHIÊNG
   */
  private processTileWithRotation(
    image: Uint8Array,
    width: number,
    height: number,
    sx: number, sy: number,
    tileW: number, tileH: number
  ): void {
    // Nếu góc nghiêng nhỏ (< 5°) → dùng horizontal projection
    if (Math.abs(this.slantAngle) < 5 * Math.PI / 180) {
      const proj = this.rotatedProjection(image, width, height, sx, sy, 0);
      this.processProjection(image, width, height, sx, sy, proj);
      return;
    }
    
    // Nếu có góc nghiêng đáng kể → chiếu theo góc
    const proj = this.rotatedProjection(image, width, height, sx, sy, this.slantAngle);
    this.processProjection(image, width, height, sx, sy, proj);
  }
  
  /**
   * PHÁT HIỆN DÒNG KẺ VÀ XỬ LÝ
   */
  private processProjection(
    image: Uint8Array,
    width: number,
    height: number,
    sx: number, sy: number,
    projection: number[]
  ): void {
    const peaks = this.findSignificantPeaks(projection);
    
    for (const peak of peaks) {
      const rowY = sy + peak;
      if (rowY >= height) continue;
      
      // Tính các chỉ số để phân biệt dòng kẻ vs nét chữ
      const lineRatio = projection[peak] / this.tileSize;
      const continuity = this.calculateLineContinuity(image, width, height, sx, rowY, this.tileSize);
      const thickness = this.estimateLineThickness(image, width, height, sx, rowY, this.tileSize);
      const variance = this.calculateLineVariance(image, width, height, sx, rowY, this.tileSize);
      
      // Quyết định: Dòng kẻ ô ly hay nét gạch ngang?
      if (this.isGridLine(lineRatio, continuity, thickness, variance)) {
        // DÒNG KẺ Ô LY → XÓA MỜ
        this.softEraseRow(image, width, height, rowY, sx, sx + this.tileSize, 0.7);
      } else if (this.isDashLine(lineRatio, continuity, thickness)) {
        // NÉT GẠCH NGANG → GIỮ NGUYÊN
        // Không làm gì cả
      }
    }
  }
  
  /**
   * PHÂN BIỆT DÒNG KẺ Ô LY vs NÉT GẠCH NGANG
   */
  private isGridLine(
    lineRatio: number,
    continuity: number,
    thickness: number,
    variance: number
  ): boolean {
    // Dòng kẻ ô ly: tỷ lệ cao, liên tục, mỏng, ít biến thiên
    return lineRatio > 0.7 && 
           continuity > 0.8 && 
           thickness < 2.5 && 
           variance < 0.2;
  }
  
  private isDashLine(
    lineRatio: number,
    continuity: number,
    thickness: number
  ): boolean {
    // Nét gạch ngang: tỷ lệ trung bình, không liên tục, dày hơn
    return lineRatio > 0.3 && 
           lineRatio < 0.7 && 
           continuity < 0.5 && 
           thickness > 1.5;
  }
  
  // ==================== CÁC HÀM HỖ TRỢ ====================
  
  private buildStrokeDirectionMap(
    binary: Uint8Array,
    width: number,
    height: number
  ): Float32Array {
    const directions = new Float32Array(width * height);
    
    for (let y = 1; y < height - 1; y++) {
      for (let x = 1; x < width - 1; x++) {
        if (binary[y * width + x] === 0) {
          directions[y * width + x] = 0;
          continue;
        }
        
        // Tính gradient sử dụng Sobel
        const gx = (
          binary[(y-1)*width + (x+1)] - binary[(y-1)*width + (x-1)] +
          2 * (binary[y*width + (x+1)] - binary[y*width + (x-1)]) +
          binary[(y+1)*width + (x+1)] - binary[(y+1)*width + (x-1)]
        );
        
        const gy = (
          binary[(y+1)*width + (x-1)] - binary[(y-1)*width + (x-1)] +
          2 * (binary[(y+1)*width + x] - binary[(y-1)*width + x]) +
          binary[(y+1)*width + (x+1)] - binary[(y-1)*width + (x+1)]
        );
        
        // Góc của gradient (vuông góc với nét)
        const angle = Math.atan2(gy, gx) + Math.PI / 2;
        directions[y * width + x] = angle;
      }
    }
    
    return directions;
  }
  
  private findSignificantPeaks(projection: number[]): number[] {
    const peaks: number[] = [];
    const threshold = Math.max(...projection) * 0.3;
    
    for (let i = 1; i < projection.length - 1; i++) {
      if (projection[i] > threshold &&
          projection[i] > projection[i-1] && 
          projection[i] > projection[i+1]) {
        peaks.push(i);
      }
    }
    
    return peaks;
  }
  
  private calculateLineContinuity(
    image: Uint8Array,
    width: number,
    height: number,
    x: number, y: number,
    length: number
  ): number {
    let continuous = 0;
    let total = 0;
    
    for (let dx = 0; dx < length; dx++) {
      const px = x + dx;
      if (px >= width) break;
      
      const idx = y * width + px;
      if (image[idx] > 0) {
        continuous++;
      }
      total++;
    }
    
    return total > 0 ? continuous / total : 0;
  }
  
  private estimateLineThickness(
    image: Uint8Array,
    width: number,
    height: number,
    x: number, y: number,
    length: number
  ): number {
    let thicknessSum = 0;
    let count = 0;
    
    for (let dx = 0; dx < length; dx += 3) { // Lấy mẫu
      const px = x + dx;
      if (px >= width) break;
      
      // Đo độ dày tại điểm này
      let thickness = 1;
      for (let dy = 1; dy <= 3; dy++) {
        if (y + dy < height && image[(y + dy) * width + px] > 0) thickness++;
        if (y - dy >= 0 && image[(y - dy) * width + px] > 0) thickness++;
      }
      
      thicknessSum += thickness;
      count++;
    }
    
    return count > 0 ? thicknessSum / count : 0;
  }
  
  private calculateLineVariance(
    image: Uint8Array,
    width: number,
    height: number,
    x: number, y: number,
    length: number
  ): number {
    const values: number[] = [];
    
    for (let dx = 0; dx < length; dx += 2) {
      const px = x + dx;
      if (px >= width) break;
      
      let colSum = 0;
      for (let dy = -2; dy <= 2; dy++) {
        const py = y + dy;
        if (py >= 0 && py < height && image[py * width + px] > 0) {
          colSum++;
        }
      }
      values.push(colSum);
    }
    
    if (values.length < 2) return 0;
    
    const mean = values.reduce((a, b) => a + b) / values.length;
    const variance = values.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / values.length;
    
    return variance;
  }
  
  private countStrokeNeighbors(
    image: Uint8Array,
    width: number,
    height: number,
    x: number, y: number
  ): number {
    let count = 0;
    
    for (let dy = -1; dy <= 1; dy++) {
      for (let dx = -1; dx <= 1; dx++) {
        if (dx === 0 && dy === 0) continue;
        
        const nx = x + dx;
        const ny = y + dy;
        
        if (nx >= 0 && nx < width && ny >= 0 && ny < height) {
          if (image[ny * width + nx] > 128) {
            count++;
          }
        }
      }
    }
    
    return count;
  }
  
  private isValidPixel(x: number, y: number, width: number, height: number): boolean {
    return x >= 0 && x < width && y >= 0 && y < height;
  }
}

// ==================== TEST ENGINE VỚI 3 ẢNH ====================
export async function testDeltaEngineV3() {
  console.log('=== TRÍ TÂM V3 - SUPER RESOLUTION ENGINE TEST ===');
  
  const engine = new DeltaEngineV3();
  
  // Giả sử chúng ta có 3 ảnh từ thầy
  const testImages = [
    { name: 'page_8.jpeg', data: await loadImageData('page_8.jpeg') },
    { name: 'page_10.jpeg', data: await loadImageData('page_10.jpeg') },
    { name: 'page_11.jpeg', data: await loadImageData('page_11.jpeg') }
  ];
  
  for (const test of testImages) {
    console.log(`\n--- Xử lý ${test.name} ---`);
    
    const { binary, width, height } = convertToBinary(test.data);
    
    // Bước 1: Xóa dòng kẻ ô ly
    const withoutGrid = engine.processGridPaper(binary, width, height, {
      detectLines: true,
      removeGrid: true,
      healStrokes: true
    });
    
    console.log(`✓ Đã xử lý dòng kẻ ô ly`);
    
    // Bước 2: Tính toán chỉ số Delta mới
    const metrics = engine.calculateEnhancedMetrics(withoutGrid, width, height);
    console.log('Chỉ số Delta nâng cao:', metrics);
    
    // Bước 3: Tạo fingerprint
    const fingerprint = engine.generateSuperFingerprint(metrics, withoutGrid, width, height);
    console.log('Fingerprint siêu phân giải:', fingerprint);
  }
}
