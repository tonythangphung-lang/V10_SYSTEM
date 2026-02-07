import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link, useLocation } from 'react-router-dom';
import { 
  LayoutDashboard, 
  BrainCircuit, 
  Sigma, 
  PenTool, 
  Video, 
  Globe, 
  Wallet, 
  Bell, 
  UserCircle 
} from 'lucide-react';

// --- IMPORT COMPONENT CHUYÊN BIỆT ---
import GradingStudio from './components/studio/GradingStudio';

// --- 1. CẤU TRÚC DỮ LIỆU & LOGIC ---
interface MenuItem {
  id: string;
  label: string;
  path: string;
  icon: React.ElementType;
  description: string;
}

const MENU_ITEMS: MenuItem[] = [
  { id: 'dashboard', label: 'Tổng quan', path: '/dashboard', icon: LayoutDashboard, description: 'Trung tâm điều hành' },
  { id: 'grading', label: 'AI Grading Central', path: '/grading', icon: BrainCircuit, description: 'Hệ thống chấm điểm V12' },
  { id: 'math', label: 'Math Philosophy', path: '/math', icon: Sigma, description: 'Logic học & Giải toán' },
  { id: 'content', label: 'Content Creator', path: '/content', icon: PenTool, description: 'Trợ lý soạn giảng AI' },
  { id: 'studio', label: 'Virtual Teacher', path: '/virtual-studio', icon: Video, description: 'Nhân bản AI Human' },
  { id: 'market', label: 'Global Market', path: '/billing', icon: Globe, description: 'Ví điện tử & Gói cước' },
];

// --- 2. CÁC COMPONENT GIAO DIỆN PHỤ TRỢ ---

const PagePlaceholder: React.FC<{ title: string; desc: string }> = ({ title, desc }) => (
  <div className="p-8 animate-fade-in">
    <h2 className="text-3xl font-main font-bold text-white mb-4">{title}</h2>
    <p className="text-slate-400 font-sans text-lg">{desc}</p>
    <div className="mt-8 p-6 rounded-xl border border-dashed border-slate-700 bg-slate-800/30 h-64 flex items-center justify-center text-slate-500">
      Khu vực đang được quy hoạch module chi tiết...
    </div>
  </div>
);

const Sidebar = () => {
  const location = useLocation();
  return (
    <aside className="w-72 h-screen fixed left-0 top-0 bg-[#0F172A]/95 backdrop-blur-xl border-r border-white/10 flex flex-col z-50 shadow-2xl">
      <div className="h-20 flex items-center px-8 border-b border-white/5">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-blue-600 to-indigo-600 flex items-center justify-center shadow-lg shadow-blue-500/20">
            <span className="font-tech font-bold text-xl text-white">IG</span>
          </div>
          <div>
            <h1 className="font-main font-bold text-xl text-white tracking-wide">IntelGrade</h1>
            <span className="text-xs text-blue-400 font-tech tracking-widest">GLOBAL V10</span>
          </div>
        </div>
      </div>
      <nav className="flex-1 py-8 px-4 space-y-2 overflow-y-auto">
        {MENU_ITEMS.map((item) => {
          const isActive = location.pathname === item.path || (item.id === 'dashboard' && location.pathname === '/');
          return (
            <Link key={item.id} to={item.path} className={`group flex items-center gap-4 px-4 py-3.5 rounded-xl transition-all duration-300 ${isActive ? 'bg-blue-600/10 border border-blue-500/30 text-white shadow-lg shadow-blue-900/20' : 'text-slate-400 hover:bg-white/5 hover:text-white border border-transparent'}`}>
              <item.icon size={22} className={`transition-colors duration-300 ${isActive ? 'text-blue-400' : 'text-slate-500 group-hover:text-blue-300'}`} />
              <span className={`font-main text-sm font-medium ${isActive ? 'text-blue-100' : ''}`}>{item.label}</span>
              {isActive && <div className="ml-auto w-1.5 h-1.5 rounded-full bg-blue-400 shadow-[0_0_8px_rgba(96,165,250,0.8)]" />}
            </Link>
          );
        })}
      </nav>
      <div className="p-4 border-t border-white/5">
        <div className="bg-gradient-to-r from-slate-800 to-slate-900 rounded-xl p-4 border border-white/5">
          <div className="flex items-center gap-2">
            <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
            <span className="text-xs text-emerald-400 font-tech font-bold uppercase">System Active</span>
          </div>
        </div>
      </div>
    </aside>
  );
};

const Header = () => (
  <header className="h-20 fixed top-0 right-0 left-72 bg-[#0F172A]/80 backdrop-blur-md border-b border-white/10 z-40 px-8 flex items-center justify-between">
    <div>
      <h2 className="text-white font-main text-lg">Chào mừng trở lại, <span className="text-blue-400 font-bold">KTS Trưởng</span></h2>
      <p className="text-slate-400 text-xs font-sans italic">"Logic Boole là nền móng, AI Human là linh hồn."</p>
    </div>
    <div className="flex items-center gap-6">
      <div className="flex items-center gap-3 bg-slate-800/50 px-4 py-2 rounded-full border border-white/5">
        <Wallet size={18} className="text-amber-400" />
        <span className="text-white font-tech font-bold text-lg">15,250,000 ₫</span>
      </div>
      <button className="relative p-2 text-slate-400 hover:text-white"><Bell size={20} /><span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full" /></button>
      <div className="w-10 h-10 rounded-full bg-gradient-to-tr from-blue-500 to-purple-600 p-[2px] cursor-pointer">
        <div className="w-full h-full rounded-full bg-[#0F172A] flex items-center justify-center"><UserCircle size={32} className="text-slate-300" /></div>
      </div>
    </div>
  </header>
);

// --- 3. MAIN APP ORCHESTRATOR ---
const App: React.FC = () => {
  return (
    <Router>
      <div className="min-h-screen bg-[#0F172A] text-slate-200 font-sans">
        <Sidebar />
        <div className="pl-72 pt-20 min-h-screen transition-all duration-300">
          <Header />
          <main className="p-8 max-w-7xl mx-auto">
            <Routes>
              {/* Trang chủ mặc định */}
              <Route path="/" element={<PagePlaceholder title="Dashboard Tổng Quan" desc="Thống kê hiệu suất hệ thống V12." />} />
              <Route path="/dashboard" element={<PagePlaceholder title="Dashboard Tổng Quan" desc="Thống kê hiệu suất hệ thống V12." />} />
              
              {/* PHÂN KHU CHIẾN LƯỢC CỐT LÕI - ĐÃ KẾT NỐI KHOANG LÁI */}
              <Route path="/grading" element={<GradingStudio />} />
              
              {/* CÁC PHÂN KHU ĐANG QUY HOẠCH */}
              <Route path="/math" element={<PagePlaceholder title="Mathematical Philosophy" desc="Logic học & Giải toán đa bước." />} />
              <Route path="/content" element={<PagePlaceholder title="Content Creator" desc="AI hỗ trợ soạn giáo án và bài giảng số." />} />
              <Route path="/virtual-studio" element={<PagePlaceholder title="Virtual Teacher Studio" desc="Phòng thu ảo & Nhân bản AI Human." />} />
              <Route path="/billing" element={<PagePlaceholder title="Global Marketplace" desc="Quản lý ví và gói cước quốc tế." />} />
            </Routes>
          </main>
        </div>
      </div>
    </Router>
  );
};

export default App;
