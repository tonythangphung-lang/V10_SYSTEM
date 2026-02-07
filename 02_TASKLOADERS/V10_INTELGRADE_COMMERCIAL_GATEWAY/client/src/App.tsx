import React, { Component, ReactNode, ErrorInfo } from 'react';
import { createRoot } from 'react-dom/client';
import App from './App';

// --- ĐỊNH NGHĨA TYPES CHO ERROR BOUNDARY ---
interface ErrorBoundaryProps {
  children: ReactNode;
}

interface ErrorBoundaryState {
  hasError: boolean;
}

/**
 * Lớp bảo vệ ErrorBoundary
 * Nhiệm vụ: Bắt các lỗi JavaScript trong component con, ghi log lỗi,
 * và hiển thị giao diện dự phòng thay vì làm sập toàn bộ ứng dụng.
 */
class ErrorBoundary extends Component<ErrorBoundaryProps, ErrorBoundaryState> {
  constructor(props: ErrorBoundaryProps) {
    super(props);
    this.state = { hasError: false };
  }

  // Cập nhật state khi có lỗi xảy ra để hiển thị UI dự phòng
  static getDerivedStateFromError(_: Error): ErrorBoundaryState {
    return { hasError: true };
  }

  // Ghi lại thông tin lỗi (có thể mở rộng để gửi về server log như Sentry)
  componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error("IntelGrade System Error:", error, errorInfo);
  }

  // Hàm xử lý khi người dùng nhấn nút tải lại
  handleReload = () => {
    window.location.reload();
  };

  render() {
    if (this.state.hasError) {
      // Giao diện hiển thị khi có lỗi (Sử dụng Tailwind CSS & Font đã cấu hình)
      return (
        <div className="min-h-screen flex flex-col items-center justify-center bg-[#0F172A] text-white p-4 text-center">
          <div className="max-w-md w-full bg-slate-800/50 p-8 rounded-xl border border-slate-700 shadow-2xl backdrop-blur-sm">
            {/* Icon cảnh báo */}
            <div className="mb-4 text-red-500">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-16 w-16 mx-auto" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
              </svg>
            </div>
            
            {/* Tiêu đề lỗi - Font Exo 2 */}
            <h1 className="text-2xl font-bold font-main mb-2 text-slate-100">
              Gián đoạn hệ thống
            </h1>
            
            {/* Thông báo chi tiết */}
            <p className="text-slate-400 mb-8 font-sans">
              Hệ thống đang được bảo trì kỹ thuật hoặc đã xảy ra lỗi không mong muốn.
            </p>
            
            {/* Nút tải lại - Font Rajdhani cho cảm giác kỹ thuật */}
            <button
              onClick={this.handleReload}
              className="px-6 py-3 bg-blue-600 hover:bg-blue-500 text-white font-tech font-bold uppercase tracking-wider rounded transition-all duration-200 shadow-lg hover:shadow-blue-500/30"
            >
              Vui lòng nhấn Tải lại
            </button>
          </div>
        </div>
      );
    }

    return this.props.children;
  }
}

// --- KHỞI TẠO ỨNG DỤNG (ENTRY POINT) ---

// 1. Tìm phần tử gốc trong DOM
const container = document.getElementById('root');

// 2. Kiểm tra an toàn để đảm bảo TypeScript không báo lỗi null
if (!container) {
  throw new Error("Không tìm thấy phần tử 'root'. Vui lòng kiểm tra file index.html");
}

// 3. Tạo root React 18
const root = createRoot(container);

// 4. Render ứng dụng
root.render(
  // StrictMode: Giúp phát hiện các side-effects không mong muốn trong quá trình dev
  <React.StrictMode>
    {/* Bao bọc App bằng ErrorBoundary để bắt lỗi toàn cục */}
    <ErrorBoundary>
      <App />
    </ErrorBoundary>
  </React.StrictMode>
);
