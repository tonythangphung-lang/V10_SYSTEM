// Định nghĩa ngôn ngữ và chế độ
export type Language = 'vi' | 'en' | 'zh';
export type GradingMode = 'IDENTITY' | 'BLIND_CODE';
export type MathTopic = 'ALGEBRA' | 'GEOMETRY' | 'COMBINATORICS' | 'MIXED';

// --- 10 CHỈ SỐ VÀNG DELTA (HẠT NHÂN R&D) ---
export interface DeltaMetrics {
  inkDensity: number;           // Mật độ mực
  edgeTransitions: number;      // Độ sắc nét biên (Sobel)
  gridLineInterference: number; // Nhiễu dòng kẻ
  symbolFrequency: number;      // Tần suất ký hiệu toán học
  whiteSpaceEntropy: number;    // Phân phối khoảng trắng
  strokeConnectivity: number;   // Độ liên kết nét
  symmetryScore: number;        // Điểm đối xứng
  verticalAlignment: number;    // Căn lề dọc
  colorHistogram: { r: number, g: number, b: number }; // Màu mực
  structuralComplexity: number; // Độ phức tạp tổng thể
}

// --- CẤU TRÚC FILE VÀ SUBMISSION ---
export interface UploadedFile {
  id: string;
  file: File;
  previewUrl: string;
  metrics?: DeltaMetrics;       // Chỉ số Delta thực tế
  fingerprint?: string;         // Dấu vân tay chữ viết (Vector)
}

export interface StudentSubmission {
  id: string;
  studentInfo: {
    fullName: string;
    className: string;
    studentId: string;
  };
  files: UploadedFile[];
  status: 'pending' | 'processing' | 'completed' | 'error';
  topic?: string;
  grade?: number;
}
