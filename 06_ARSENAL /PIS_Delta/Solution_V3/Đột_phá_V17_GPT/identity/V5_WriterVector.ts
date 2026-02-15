// identity/V5_WriterVector.ts
import { WriterVector } from './IdentityTypes';

export class WriterVectorExtractor {
  extract(strokeGraph: any): WriterVector {
    // Góc nghiêng trung bình + phân bố độ dày nét
    const slant = strokeGraph.avgSlantAngle();
    const thickness = strokeGraph.strokeWidthHistogram();
    return [...thickness, slant];
  }
}
