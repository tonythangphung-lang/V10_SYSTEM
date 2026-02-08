// 📁 DeltaComparisonClustering.tsx
// PHƯƠNG PHÁP: "ĐO CHỈ SỐ GỐC → SO SÁNH SAI LỆCH"

import React, { useState, useRef } from 'react';

// ==================== CÁC CHỈ SỐ QUAN TRỌNG ====================
class PaperMetrics {
  /**
   * 10 CHỈ SỐ CỐT LÕI của mỗi bài viết
   * Mỗi học sinh có "chữ ký số" riêng qua các chỉ số này
   */
  
  static async extractAllMetrics(canvas: HTMLCanvasElement): Promise<PaperSignature> {
    const ctx = canvas.getContext('2d')!;
    const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
    
    return {
      // 1. ĐỘ NGHIÊNG TRUNG BÌNH (tính bằng độ)
      slantAngle: await this.calculateAverageSlant(imageData),
      
      // 2. MẬT ĐỘ CHỮ VIẾT (pixel chữ / pixel trắng)
      textDensity: this.calculateTextDensity(imageData),
      
      // 3. ĐỘ CAO CHỮ TRUNG BÌNH (tính bằng pixel)
      avgCharHeight: await this.estimateAverageCharHeight(imageData),
      
      // 4. KHOẢNG CÁCH DÒNG TRUNG BÌNH
      avgLineSpacing: await this.estimateLineSpacing(imageData),
      
      // 5. MÀU MỰC TRUNG BÌNH (RGB của pixel tối nhất)
      avgInkColor: this.calculateAverageInkColor(imageData),
      
      // 6. ĐỘ TƯƠNG PHẢN (chênh lệch sáng/tối)
      contrastLevel: this.calculateContrastLevel(imageData),
      
      // 7. TỶ LỆ NÉT THANH/ĐẬM
      strokeWeightRatio: await this.calculateStrokeWeightRatio(imageData),
      
      // 8. ĐỘ TRÒN CỦA CHỮ (circle-ness)
      roundnessMetric: await this.calculateRoundnessMetric(imageData),
      
      // 9. SỰ BIẾN THIÊN ĐỘ NGHIÊNG
      slantVariation: await this.calculateSlantVariation(imageData),
      
      // 10. MẪU CHỮ "a", "g", "y" (có đuôi hay không)
      descenderPattern: await this.detectDescenderPattern(imageData)
    };
  }
  
  /**
   * 1. TÍNH ĐỘ NGHIÊNG TRUNG BÌNH
   * Dùng Hough Transform đơn giản
   */
  static async calculateAverageSlant(imageData: ImageData): Promise<number> {
    const data = imageData.data;
    const width = imageData.width;
    const height = imageData.height;
    
    // Phát hiện các đường thẳng nghiêng
    const angles: number[] = [];
    
    // Lấy mẫu tại các vị trí có chữ
    for (let y = 10; y < height - 10; y += 5) {
      for (let x = 10; x < width - 10; x += 5) {
        const idx = (y * width + x) * 4;
        
        if (data[idx] < 150) { // Pixel tối (chữ)
          // Tìm góc nghiêng cục bộ bằng gradient
          const localAngle = this.calculateLocalSlant(imageData, x, y);
          if (localAngle !== null) {
            angles.push(localAngle);
          }
        }
      }
    }
    
    if (angles.length === 0) return 0;
    
    // Tính góc trung bình (độ)
    const sum = angles.reduce((a, b) => a + b, 0);
    return sum / angles.length;
  }
  
  /**
   * 2. MẬT ĐỘ CHỮ VIẾT
   */
  static calculateTextDensity(imageData: ImageData): number {
    const data = imageData.data;
    let darkPixels = 0;
    
    for (let i = 0; i < data.length; i += 4) {
      // Kiểm tra pixel tối (chữ viết)
      if (data[i] < 180 || data[i + 1] < 180 || data[i + 2] < 180) {
        darkPixels++;
      }
    }
    
    return darkPixels / (data.length / 4);
  }
  
  /**
   * 5. MÀU MỰC TRUNG BÌNH
   * Mỗi học sinh có thể dùng bút xanh/dương/đen khác nhau
   */
  static calculateAverageInkColor(imageData: ImageData): [number, number, number] {
    const data = imageData.data;
    let totalR = 0, totalG = 0, totalB = 0;
    let count = 0;
    
    for (let i = 0; i < data.length; i += 4) {
      // Chỉ lấy pixel tối (màu mực)
      const r = data[i];
      const g = data[i + 1];
      const b = data[i + 2];
      
      if (r < 200 && g < 200 && b < 200) {
        totalR += r;
        totalG += g;
        totalB += b;
        count++;
      }
    }
    
    if (count === 0) return [0, 0, 0];
    
    return [
      totalR / count,
      totalG / count,
      totalB / count
    ];
  }
  
  /**
   * 10. PHÁT HIỆN CHỮ CÓ ĐUÔI (descenders)
   * Chữ "g", "y", "p", "q", "j"
   */
  static async detectDescenderPattern(imageData: ImageData): Promise<number> {
    const width = imageData.width;
    const height = imageData.height;
    const data = imageData.data;
    
    let descenderCount = 0;
    let totalLetters = 0;
    
    // Tìm các connected component (ký tự)
    const components = await this.findConnectedComponents(imageData);
    
    components.forEach(comp => {
      if (comp.pixels < 30 || comp.pixels > 300) return; // Bỏ nhiễu và quá lớn
      
      // Kiểm tra nếu component có phần kéo dài xuống dưới baseline
      const bounds = comp.bounds;
      const centerY = (bounds.top + bounds.bottom) / 2;
      const baseline = bounds.bottom - 10; // Ước lượng baseline
      
      // Tìm phần kéo dài xuống dưới baseline
      let belowBaseline = 0;
      for (let y = baseline; y < bounds.bottom; y++) {
        for (let x = bounds.left; x < bounds.right; x++) {
          const idx = (y * width + x) * 4;
          if (data[idx] < 150) belowBaseline++;
        }
      }
      
      // Nếu có phần kéo dài đáng kể xuống dưới
      if (belowBaseline > 5) {
        descenderCount++;
      }
      
      totalLetters++;
    });
    
    return totalLetters > 0 ? descenderCount / totalLetters : 0;
  }
}

// ==================== SO SÁNH "SỰ SAI LỆCH" ====================
class DeltaComparator {
  /**
   * TÍNH DELTA (SỰ SAI LỆCH) GIỮA 2 BÀI VIẾT
   * Quan trọng: So sánh HIỆU SỐ, không so sánh GIÁ TRỊ TUYỆT ĐỐI
   */
  
  static calculateDelta(sigA: PaperSignature, sigB: PaperSignature): number {
    let totalDelta = 0;
    const weights = {
      slantAngle: 0.25,       // Quan trọng nhất
      textDensity: 0.15,
      avgCharHeight: 0.12,
      avgLineSpacing: 0.10,
      avgInkColor: 0.08,
      contrastLevel: 0.07,
      strokeWeightRatio: 0.06,
      roundnessMetric: 0.05,
      slantVariation: 0.07,
      descenderPattern: 0.05
    };
    
    // 1. Độ nghiêng (cho phép sai lệch ±5 độ)
    const slantDelta = Math.min(1, Math.abs(sigA.slantAngle - sigB.slantAngle) / 5);
    totalDelta += slantDelta * weights.slantAngle;
    
    // 2. Mật độ chữ (sai lệch tương đối)
    const densityDelta = Math.abs(sigA.textDensity - sigB.textDensity);
    totalDelta += densityDelta * weights.textDensity;
    
    // 3. Chiều cao chữ (cho phép sai lệch ±20%)
    const heightRatio = sigA.avgCharHeight > 0 ? 
      Math.abs(sigA.avgCharHeight - sigB.avgCharHeight) / sigA.avgCharHeight : 0;
    totalDelta += Math.min(1, heightRatio / 0.2) * weights.avgCharHeight;
    
    // 4. Màu mực (khoảng cách Euclidean trong không gian RGB)
    const colorDelta = this.colorDistance(sigA.avgInkColor, sigB.avgInkColor);
    totalDelta += Math.min(1, colorDelta / 50) * weights.avgInkColor; // Normalize
    
    // 5. Mẫu descender
    const descenderDelta = Math.abs(sigA.descenderPattern - sigB.descenderPattern);
    totalDelta += descenderDelta * weights.descenderPattern;
    
    return totalDelta;
  }
  
  /**
   * Khoảng cách màu sắc (RGB Euclidean distance)
   */
  static colorDistance(colorA: [number, number, number], colorB: [number, number, number]): number {
    const dr = colorA[0] - colorB[0];
    const dg = colorA[1] - colorB[1];
    const db = colorA[2] - colorB[2];
    
    return Math.sqrt(dr * dr + dg * dg + db * db);
  }
  
  /**
   * TÌM "ANCHOR PAPERS" - bài viết đại diện cho mỗi học sinh
   */
  static findAnchorPapers(signatures: PaperSignature[], threshold: number = 0.3): number[] {
    const anchors: number[] = [];
    
    // Bắt đầu với bài đầu tiên
    anchors.push(0);
    
    // Kiểm tra các bài còn lại
    for (let i = 1; i < signatures.length; i++) {
      let isNewAnchor = true;
      
      // So sánh với tất cả anchor hiện có
      for (const anchorIdx of anchors) {
        const delta = this.calculateDelta(signatures[i], signatures[anchorIdx]);
        
        // Nếu giống với anchor nào đó thì không phải anchor mới
        if (delta < threshold) {
          isNewAnchor = false;
          break;
        }
      }
      
      if (isNewAnchor) {
        anchors.push(i);
      }
    }
    
    return anchors;
  }
  
  /**
   * PHÂN NHÓM DỰA TRÊN DELTA
   */
  static clusterByDelta(
    papers: Array<{id: string; signature: PaperSignature}>,
    deltaThreshold: number = 0.3
  ): Array<{anchorId: string; papers: any[]; avgDelta: number}> {
    
    // Tìm các anchor (bài đại diện)
    const signatures = papers.map(p => p.signature);
    const anchorIndices = this.findAnchorPapers(signatures, deltaThreshold);
    
    const clusters = anchorIndices.map(idx => ({
      anchorId: papers[idx].id,
      anchorSignature: signatures[idx],
      papers: [papers[idx]],
      deltas: [0] // Delta với chính nó = 0
    }));
    
    // Phân phối các bài còn lại vào clusters
    for (let i = 0; i < papers.length; i++) {
      // Bỏ qua các anchor đã được thêm
      if (anchorIndices.includes(i)) continue;
      
      let bestClusterIdx = -1;
      let minDelta = Infinity;
      
      // Tìm cluster có delta nhỏ nhất
      for (let c = 0; c < clusters.length; c++) {
        const delta = this.calculateDelta(papers[i].signature, clusters[c].anchorSignature);
        
        if (delta < minDelta) {
          minDelta = delta;
          bestClusterIdx = c;
        }
      }
      
      // Nếu delta đủ nhỏ, thêm vào cluster
      if (minDelta < deltaThreshold) {
        clusters[bestClusterIdx].papers.push(papers[i]);
        clusters[bestClusterIdx].deltas.push(minDelta);
      } else {
        // Nếu không, tạo cluster mới
        clusters.push({
          anchorId: papers[i].id,
          anchorSignature: papers[i].signature,
          papers: [papers[i]],
          deltas: [0]
        });
      }
    }
    
    // Tính delta trung bình cho mỗi cluster
    return clusters.map(cluster => ({
      anchorId: cluster.anchorId,
      papers: cluster.papers,
      avgDelta: cluster.deltas.reduce((a, b) => a + b, 0) / cluster.deltas.length
    }));
  }
}

// ==================== COMPONENT CHÍNH ====================
const DeltaComparisonClustering: React.FC = () => {
  const [papers, setPapers] = useState<Array<{
    id: string;
    url: string;
    signature: PaperSignature | null;
    metrics: {[key: string]: number};
  }>>([]);
  
  const [clusters, setClusters] = useState<any[]>([]);
  const [deltaThreshold, setDeltaThreshold] = useState(0.3);
  const [selectedPaper, setSelectedPaper] = useState<string | null>(null);
  const [comparisonResult, setComparisonResult] = useState<{[key: string]: number} | null>(null);

  // Xử lý upload và trích xuất metrics
  const processImages = async (files: FileList) => {
    const newPapers = [];
    
    for (let i = 0; i < files.length; i++) {
      const file = files[i];
      const url = URL.createObjectURL(file);
      
      // Load image
      const img = await new Promise<HTMLImageElement>((resolve) => {
        const img = new Image();
        img.onload = () => resolve(img);
        img.src = url;
      });
      
      // Tạo canvas và vẽ ảnh
      const canvas = document.createElement('canvas');
      canvas.width = img.width;
      canvas.height = img.height;
      const ctx = canvas.getContext('2d')!;
      ctx.drawImage(img, 0, 0);
      
      // Trích xuất metrics
      const signature = await PaperMetrics.extractAllMetrics(canvas);
      
      // Chuyển signature thành metrics đơn giản để hiển thị
      const metrics = {
        slantAngle: signature.slantAngle.toFixed(1),
        textDensity: (signature.textDensity * 100).toFixed(1),
        avgCharHeight: signature.avgCharHeight?.toFixed(1) || '0',
        avgInkColor: `rgb(${signature.avgInkColor.map(v => Math.round(v)).join(', ')})`,
        contrastLevel: signature.contrastLevel.toFixed(2),
        descenderPattern: (signature.descenderPattern * 100).toFixed(1)
      };
      
      newPapers.push({
        id: `paper_${Date.now()}_${i}`,
        url,
        signature,
        metrics,
        fileName: file.name
      });
    }
    
    setPapers(newPapers);
    
    // Tự động phân cụm
    if (newPapers.length > 0) {
      const papersWithSig = newPapers.filter(p => p.signature !== null) as any[];
      const clusters = DeltaComparator.clusterByDelta(papersWithSig, deltaThreshold);
      setClusters(clusters);
    }
  };
  
  // So sánh 2 bài được chọn
  const compareTwoPapers = (paperId1: string, paperId2: string) => {
    const paper1 = papers.find(p => p.id === paperId1);
    const paper2 = papers.find(p => p.id === paperId2);
    
    if (!paper1?.signature || !paper2?.signature) return;
    
    const delta = DeltaComparator.calculateDelta(paper1.signature, paper2.signature);
    
    // Tính delta chi tiết cho từng metric
    const detailedComparison: {[key: string]: number} = {};
    
    // Độ nghiêng
    const slantDelta = Math.abs(paper1.signature.slantAngle - paper2.signature.slantAngle);
    detailedComparison.slantDelta = slantDelta;
    
    // Mật độ
    const densityDelta = Math.abs(paper1.signature.textDensity - paper2.signature.textDensity);
    detailedComparison.densityDelta = densityDelta;
    
    // Màu mực
    const colorDelta = DeltaComparator.colorDistance(
      paper1.signature.avgInkColor,
      paper2.signature.avgInkColor
    );
    detailedComparison.colorDelta = colorDelta;
    
    setComparisonResult({
      totalDelta: delta,
      ...detailedComparison
    });
  };
  
  // Hiển thị radar chart cho metrics
  const renderMetricsRadar = (paper: any) => {
    if (!paper.signature) return null;
    
    const metrics = [
      { name: 'Độ nghiêng', value: Math.min(1, paper.signature.slantAngle / 30) },
      { name: 'Mật độ', value: paper.signature.textDensity * 5 },
      { name: 'Cao chữ', value: Math.min(1, (paper.signature.avgCharHeight || 0) / 30) },
      { name: 'Tương phản', value: paper.signature.contrastLevel },
      { name: 'Chữ có đuôi', value: paper.signature.descenderPattern }
    ];
    
    return (
      <div className="relative w-32 h-32">
        <svg width="100%" height="100%" viewBox="0 0 100 100">
          {/* Lưới */}
          <polygon points="50,10 74,30 74,70 50,90 26,70 26,30" fill="rgba(59, 130, 246, 0.1)" stroke="rgba(59, 130, 246, 0.3)"/>
          
          {/* Điểm metrics */}
          <polygon
            points={metrics.map((m, i) => {
              const angle = (i * 2 * Math.PI) / metrics.length;
              const radius = 40 * m.value;
              const x = 50 + radius * Math.cos(angle - Math.PI / 2);
              const y = 50 + radius * Math.sin(angle - Math.PI / 2);
              return `${x},${y}`;
            }).join(' ')}
            fill="rgba(59, 130, 246, 0.3)"
            stroke="rgb(59, 130, 246)"
          />
        </svg>
      </div>
    );
  };
  
  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 to-gray-950 text-white p-6">
      <div className="max-w-7xl mx-auto">
        
        {/* Header */}
        <header className="mb-8">
          <h1 className="text-3xl md:text-4xl font-bold mb-2">
            <span className="bg-gradient-to-r from-amber-400 to-orange-500 bg-clip-text text-transparent">
              DELTA COMPARISON METHOD
            </span>
          </h1>
          <p className="text-gray-400">
            Ý tưởng của thầy: "Đo chỉ số gốc → So sánh sai lệch → Tìm điểm chung"
          </p>
        </header>
        
        {/* Upload Section */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6 mb-8">
          <div className="lg:col-span-2 bg-gray-800/50 rounded-xl p-6 border border-gray-700">
            <h2 className="text-xl font-semibold mb-4">📁 Upload Bài Tập</h2>
            <input
              type="file"
              multiple
              accept="image/*"
              onChange={(e) => e.target.files && processImages(e.target.files)}
              className="w-full p-4 bg-gray-900/50 border-2 border-dashed border-gray-700 rounded-lg hover:border-amber-500 transition-colors"
            />
            <div className="mt-4 grid grid-cols-3 gap-4">
              <div className="text-center p-3 bg-amber-900/30 rounded">
                <div className="text-2xl">📐</div>
                <div className="font-bold mt-2">Độ nghiêng</div>
                <div className="text-xs">±5° tolerance</div>
              </div>
              <div className="text-center p-3 bg-amber-900/30 rounded">
                <div className="text-2xl">🎨</div>
                <div className="font-bold mt-2">Màu mực</div>
                <div className="text-xs">RGB distance</div>
              </div>
              <div className="text-center p-3 bg-amber-900/30 rounded">
                <div className="text-2xl">🔤</div>
                <div className="font-bold mt-2">Chữ có đuôi</div>
                <div className="text-xs">g, y, p, q, j</div>
              </div>
            </div>
          </div>
          
          {/* Delta Control */}
          <div className="bg-gray-800/50 rounded-xl p-6 border border-gray-700">
            <h2 className="text-xl font-semibold mb-4">⚖️ Điều Chỉnh Độ Sai Lệch</h2>
            <div className="space-y-6">
              <div>
                <div className="flex justify-between mb-2">
                  <span>Delta Threshold:</span>
                  <span className="font-bold text-2xl">{deltaThreshold.toFixed(2)}</span>
                </div>
                <input
                  type="range"
                  min="0.1"
                  max="0.8"
                  step="0.05"
                  value={deltaThreshold}
                  onChange={(e) => {
                    const newVal = parseFloat(e.target.value);
                    setDeltaThreshold(newVal);
                    
                    // Re-cluster với threshold mới
                    const papersWithSig = papers.filter(p => p.signature !== null) as any[];
                    if (papersWithSig.length > 0) {
                      const newClusters = DeltaComparator.clusterByDelta(papersWithSig, newVal);
                      setClusters(newClusters);
                    }
                  }}
                  className="w-full h-3 bg-gray-700 rounded-lg appearance-none [&::-webkit-slider-thumb]:appearance-none [&::-webkit-slider-thumb]:h-5 [&::-webkit-slider-thumb]:w-5 [&::-webkit-slider-thumb]:rounded-full [&::-webkit-slider-thumb]:bg-gradient-to-r [&::-webkit-slider-thumb]:from-amber-400 [&::-webkit-slider-thumb]:to-orange-500"
                />
                <div className="flex justify-between text-xs text-gray-500 mt-1">
                  <span>Chặt (0.1)</span>
                  <span>Vừa (0.3)</span>
                  <span>Lỏng (0.8)</span>
                </div>
              </div>
              
              <div className="p-4 bg-gray-900/50 rounded-lg">
                <div className="text-sm text-gray-400 mb-2">Công thức tính Delta:</div>
                <div className="text-xs font-mono">
                  Δ = 0.25×|nghiêng| + 0.15×|mật_độ| + 0.12×|cao_chữ| + 0.10×|khoảng_cách| + 0.08×|màu_mực|
                </div>
              </div>
            </div>
          </div>
        </div>
        
        {/* Main Content */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Paper List & Metrics */}
          <div className="lg:col-span-2">
            <div className="bg-gray-800/50 rounded-xl p-6 border border-gray-700 mb-6">
              <h2 className="text-xl font-semibold mb-4">📝 Danh Sách Bài ({papers.length} bài)</h2>
              
              {papers.length === 0 ? (
                <div className="text-center py-12 text-gray-500">
                  <div className="text-6xl mb-4">📄</div>
                  <p>Chưa có bài nào. Hãy upload để phân tích.</p>
                </div>
              ) : (
                <div className="space-y-4 max-h-[500px] overflow-y-auto pr-2">
                  {papers.map((paper) => (
                    <div
                      key={paper.id}
                      className={`p-4 rounded-lg cursor-pointer transition-all ${selectedPaper === paper.id ? 'bg-amber-900/30 border-2 border-amber-500' : 'bg-gray-900/50 border border-gray-700 hover:border-amber-500/50'}`}
                      onClick={() => {
                        setSelectedPaper(paper.id);
                        if (selectedPaper && selectedPaper !== paper.id) {
                          compareTwoPapers(selectedPaper, paper.id);
                        }
                      }}
                    >
                      <div className="flex items-start space-x-4">
                        <img
                          src={paper.url}
                          alt="Paper"
                          className="w-24 h-32 object-cover rounded border border-gray-600"
                        />
                        
                        <div className="flex-1">
                          <div className="flex justify-between items-start mb-3">
                            <div>
                              <h3 className="font-bold">{paper.fileName}</h3>
                              <div className="text-sm text-gray-400">
                                Click để so sánh với bài khác
                              </div>
                            </div>
                            <div className="text-right">
                              {renderMetricsRadar(paper)}
                            </div>
                          </div>
                          
                          <div className="grid grid-cols-3 gap-2 text-sm">
                            <div className="bg-gray-800/50 p-2 rounded">
                              <div className="text-gray-400 text-xs">Độ nghiêng</div>
                              <div className="font-bold">{paper.metrics.slantAngle}°</div>
                            </div>
                            <div className="bg-gray-800/50 p-2 rounded">
                              <div className="text-gray-400 text-xs">Mật độ</div>
                              <div className="font-bold">{paper.metrics.textDensity}%</div>
                            </div>
                            <div className="bg-gray-800/50 p-2 rounded">
                              <div className="text-gray-400 text-xs">Màu mực</div>
                              <div className="font-bold text-xs truncate">{paper.metrics.avgInkColor}</div>
                            </div>
                          </div>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
            
            {/* Clusters */}
            <div className="bg-gray-800/50 rounded-xl p-6 border border-gray-700">
              <h2 className="text-xl font-semibold mb-4">
                🧩 Nhóm Phân Loại ({clusters.length} nhóm)
                <span className="ml-3 text-sm font-normal text-amber-400">
                  Delta trung bình: {clusters.reduce((sum, c) => sum + c.avgDelta, 0) / clusters.length || 0}
                </span>
              </h2>
              
              {clusters.length === 0 ? (
                <div className="text-center py-8 text-gray-500">
                  Chưa có nhóm nào. Hãy điều chỉnh Delta Threshold.
                </div>
              ) : (
                <div className="space-y-6">
                  {clusters.map((cluster, idx) => (
                    <div key={idx} className="bg-gradient-to-r from-amber-900/20 to-orange-900/20 rounded-lg p-5 border border-amber-700/50">
                      <div className="flex justify-between items-center mb-4">
                        <div className="flex items-center space-x-3">
                          <div className="w-10 h-10 rounded-lg bg-amber-500/20 flex items-center justify-center font-bold">
                            {idx + 1}
                          </div>
                          <div>
                            <h3 className="font-bold text-lg">Nhóm {idx + 1}</h3>
                            <div className="flex items-center space-x-2">
                              <span className="text-sm text-amber-300">
                                {cluster.papers.length} bài
                              </span>
                              <span className="px-2 py-1 bg-amber-500/20 text-amber-400 rounded text-xs">
                                Δ avg: {cluster.avgDelta.toFixed(3)}
                              </span>
                            </div>
                          </div>
                        </div>
                        
                        <input
                          type="text"
                          placeholder="Tên học sinh..."
                          className="px-4 py-2 bg-gray-900/50 border border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-amber-500/50"
                        />
                      </div>
                      
                      <div className="flex flex-wrap gap-3 mb-4">
                        {cluster.papers.map((paper: any, pIdx: number) => (
                          <div key={pIdx} className="relative group">
                            <img
                              src={paper.url}
                              alt=""
                              className="w-16 h-20 object-cover rounded border border-amber-700 group-hover:border-amber-500"
                            />
                            <div className="absolute -top-1 -right-1 w-6 h-6 bg-amber-600 rounded-full text-xs flex items-center justify-center">
                              {pIdx + 1}
                            </div>
                            <div className="absolute bottom-0 left-0 right-0 bg-black/80 text-xs p-1 text-center opacity-0 group-hover:opacity-100 transition-opacity">
                              Δ: {cluster.deltas?.[pIdx]?.toFixed(3) || '0.000'}
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
          
          {/* Sidebar: Comparison & Analysis */}
          <div className="space-y-6">
            {/* Comparison Result */}
            {comparisonResult && (
              <div className="bg-gray-800/50 rounded-xl p-6 border border-gray-700">
                <h2 className="text-xl font-semibold mb-4">🔄 Kết Quả So Sánh</h2>
                
                <div className="space-y-4">
                  <div className="text-center p-4 bg-gradient-to-r from-amber-900/30 to-orange-900/30 rounded-lg">
                    <div className="text-4xl font-bold mb-2">
                      Δ = {comparisonResult.totalDelta.toFixed(4)}
                    </div>
                    <div className="text-sm">
                      {comparisonResult.totalDelta < 0.2 ? (
                        <span className="text-green-400">🎯 Rất giống nhau (cùng học sinh)</span>
                      ) : comparisonResult.totalDelta < 0.4 ? (
                        <span className="text-yellow-400">🤔 Khá giống (có thể cùng)</span>
                      ) : (
                        <span className="text-red-400">❌ Khác biệt (khác học sinh)</span>
                      )}
                    </div>
                  </div>
                  
                  <div className="space-y-3">
                    <div>
                      <div className="flex justify-between text-sm mb-1">
                        <span>Độ nghiêng:</span>
                        <span>{comparisonResult.slantDelta?.toFixed(1)}°</span>
                      </div>
                      <div className="h-2 bg-gray-700 rounded-full">
                        <div 
                          className="h-full bg-amber-500 rounded-full"
                          style={{ width: `${Math.min(100, comparisonResult.slantDelta * 20)}%` }}
                        />
                      </div>
                    </div>
                    
                    <div>
                      <div className="flex justify-between text-sm mb-1">
                        <span>Màu mực:</span>
                        <span>{comparisonResult.colorDelta?.toFixed(0)} units</span>
                      </div>
                      <div className="h-2 bg-gray-700 rounded-full">
                        <div 
                          className="h-full bg-blue-500 rounded-full"
                          style={{ width: `${Math.min(100, comparisonResult.colorDelta)}%` }}
                        />
                      </div>
                    </div>
                    
                    <div>
                      <div className="flex justify-between text-sm mb-1">
                        <span>Mật độ:</span>
                        <span>{(comparisonResult.densityDelta * 100).toFixed(1)}%</span>
                      </div>
                      <div className="h-2 bg-gray-700 rounded-full">
                        <div 
                          className="h-full bg-green-500 rounded-full"
                          style={{ width: `${Math.min(100, comparisonResult.densityDelta * 500)}%` }}
                        />
                      </div>
                    </div>
                  </div>
                  
                  <button
                    onClick={() => setComparisonResult(null)}
                    className="w-full py-2 bg-gray-700 hover:bg-gray-600 rounded-lg"
                  >
                    Đóng so sánh
                  </button>
                </div>
              </div>
            )}
            
            {/* Metrics Explanation */}
            <div className="bg-gray-800/50 rounded-xl p-6 border border-gray-700">
              <h2 className="text-xl font-semibold mb-4">🔬 10 Chỉ Số Quan Trọng</h2>
              
              <div className="space-y-3">
                {[
                  { name: '1. Độ nghiêng', desc: 'Góc viết (0° = thẳng, + = nghiêng phải)', weight: '25%' },
                  { name: '2. Mật độ chữ', desc: 'Tỷ lệ pixel chữ/tổng pixel', weight: '15%' },
                  { name: '3. Cao chữ TB', desc: 'Chiều cao trung bình ký tự', weight: '12%' },
                  { name: '4. Khoảng cách dòng', desc: 'Khoảng cách giữa các dòng', weight: '10%' },
                  { name: '5. Màu mực', desc: 'Màu RGB trung bình của mực', weight: '8%' },
                  { name: '6. Tương phản', desc: 'Độ chênh sáng/tối', weight: '7%' },
                  { name: '7. Tỷ lệ nét', desc: 'Thanh/đậm của nét chữ', weight: '6%' },
                  { name: '8. Độ tròn', desc: 'Chữ tròn hay góc cạnh', weight: '5%' },
                  { name: '9. Biến thiên nghiêng', desc: 'Độ ổn định của góc viết', weight: '7%' },
                  { name: '10. Chữ có đuôi', desc: 'Tỷ lệ chữ g, y, p, q, j', weight: '5%' }
                ].map((item, idx) => (
                  <div
                    key={idx}
                    className="p-3 bg-gray-900/30 rounded hover:bg-gray-900/50 cursor-help"
                    title={item.desc}
                  >
                    <div className="flex justify-between items-center">
                      <div className="font-medium">{item.name}</div>
                      <div className="text-amber-400 text-sm">{item.weight}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
            
            {/* Delta Matrix Preview */}
            {papers.length > 1 && (
              <div className="bg-gray-800/50 rounded-xl p-6 border border-gray-700">
                <h2 className="text-xl font-semibold mb-4">📊 Ma Trận Delta</h2>
                <div className="text-sm text-gray-400 mb-3">
                  Delta giữa 3 bài đầu tiên:
                </div>
                
                <div className="overflow-x-auto">
                  <table className="w-full text-xs">
                    <thead>
                      <tr>
                        <th className="p-2">#</th>
                        {papers.slice(0, 3).map((_, idx) => (
                          <th key={idx} className="p-2 text-center">Bài {idx + 1}</th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {papers.slice(0, 3).map((paperA, i) => (
                        <tr key={i}>
                          <td className="p-2 font-bold">Bài {i + 1}</td>
                          {papers.slice(0, 3).map((paperB, j) => {
                            if (!paperA.signature || !paperB.signature) {
                              return <td key={j} className="p-2 text-center">-</td>;
                            }
                            
                            const delta = DeltaComparator.calculateDelta(
                              paperA.signature,
                              paperB.signature
                            );
                            
                            return (
                              <td
                                key={j}
                                className={`p-2 text-center ${delta < 0.2 ? 'bg-green-900/50' : delta < 0.4 ? 'bg-yellow-900/50' : 'bg-red-900/50'}`}
                              >
                                {delta.toFixed(3)}
                              </td>
                            );
                          })}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
                
                <div className="mt-4 text-xs text-gray-500">
                  <div className="flex items-center space-x-2">
                    <div className="w-3 h-3 bg-green-900/50"></div>
                    <span>Δ &lt; 0.2: Rất giống</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <div className="w-3 h-3 bg-yellow-900/50"></div>
                    <span>0.2 ≤ Δ &lt; 0.4: Khá giống</span>
                  </div>
                  <div className="flex items-center space-x-2">
                    <div className="w-3 h-3 bg-red-900/50"></div>
                    <span>Δ ≥ 0.4: Khác biệt</span>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
        
        {/* Footer */}
        <div className="mt-8 pt-6 border-t border-gray-800 text-center text-gray-500">
          <p className="text-amber-400 font-bold">🎯 Ý TƯỞNG CỦA THẦY LÀ CHÌA KHÓA!</p>
          <p className="mt-1">
            "Đo chỉ số gốc → So sánh sai lệch → Tìm điểm chung" - Đây mới là cách tiếp cận ĐÚNG ĐẮN!
          </p>
        </div>
      </div>
    </div>
  );
};

// ==================== TYPES ====================
interface PaperSignature {
  slantAngle: number;           // Độ nghiêng trung bình (độ)
  textDensity: number;          // Mật độ chữ (0-1)
  avgCharHeight: number;        // Chiều cao chữ trung bình (pixel)
  avgLineSpacing: number;       // Khoảng cách dòng trung bình
  avgInkColor: [number, number, number]; // Màu mực trung bình (RGB)
  contrastLevel: number;        // Độ tương phản
  strokeWeightRatio: number;    // Tỷ lệ nét thanh/đậm
  roundnessMetric: number;      // Độ tròn của chữ
  slantVariation: number;       // Biến thiên độ nghiêng
  descenderPattern: number;     // Tỷ lệ chữ có đuôi
}

export default DeltaComparisonClustering;
