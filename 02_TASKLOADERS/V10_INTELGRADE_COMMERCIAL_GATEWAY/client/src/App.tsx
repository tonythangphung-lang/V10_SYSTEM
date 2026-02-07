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

// --- KẾT NỐI COMPONENT STUDIO ---
import GradingStudio from './components/studio/GradingStudio.tsx';

// --- GIAO DIỆN TẠM THỜI CHO CÁC PHÒNG CHƯA XÂY ---
const PagePlaceholder = ({ title, desc }: { title: string; desc: string }) => (
  <div className="p-8 animate-fade-in">
    <h2 className="text-3xl font-bold text-white mb-4">{title}</h2>
    <p className="text-slate-400 text-lg">{desc}</p>
    <div className="mt-8 p-12 rounded-2xl border-2 border-dashed border-slate-700 bg-slate-800/20 flex items-center justify-center text-slate-500 italic">
      Hệ thống đang thiết lập hạ tầng kỹ thuật...
    </div>
  </div>
);

// --- SIDEBAR NAVIGATION ---
const Sidebar = () => {
  const location = useLocation();
  const menus = [
    { id: 'dashboard', label: 'Tổng quan', path: '/', icon: LayoutDashboard },
    { id: 'grading', label: 'AI Grading Central', path: '/grading', icon: BrainCircuit },
    { id: 'math', label: 'Math Philosophy', path: '/math', icon: Sigma },
    { id: 'content', label: 'Content Creator', path: '/content', icon: PenTool },
    { id: 'studio', label: 'Virtual Teacher', path: '/virtual-studio', icon: Video },
    { id: 'market', label: 'Global Market', path: '/billing', icon: Globe },
  ];

  return (
    <aside className="w-72 h-screen fixed left-0 top-0 bg-[#0F172A] border-r border-white/10 flex flex-col z-50">
      <div className="h-20 flex items-center px-8 border-b border-white/5 bg-blue-600/5">
        <div className="w-8 h-8 rounded bg-blue-600 mr-3 flex items-center justify-center font-bold text-white">IG</div>
        <span className="text-xl font-bold text-white tracking-tight">IntelGrade <span className="text-blue-500 text-xs">V10</span></span>
      </div>
      <nav className="flex-1 p-4 space-y-2">
        {menus.map((item) => {
          const active = location.pathname === item.path;
          return (
            <Link key={item.id} to={item.path} className={`flex items-center gap-4 px-4 py-3 rounded-xl transition-all ${active ? 'bg-blue-600 text-white shadow-lg shadow-blue-900/40' : 'text-slate-400 hover:bg-white/5 hover:text-white'}`}>
              <item.icon size={20} />
              <span className="font-medium text-sm">{item.label}</span>
            </Link>
          );
        })}
      </nav>
    </aside>
  );
};

// --- MAIN APP ---
function App() {
  return (
    <Router>
      <div className="min-h-screen bg-[#0B0F1A] text-slate-200">
        <Sidebar />
        
        <main className="pl-72 pt-4">
          {/* Header Bar */}
          <header className="h-20 px-8 flex items-center justify-between border-b border-white/5">
            <div className="text-sm text-slate-400 italic">"Logic Boole là nền móng, AI Human là linh hồn."</div>
            <div className="flex items-center gap-4">
              <div className="bg-slate-800 px-4 py-1.5 rounded-full border border-white/10 flex items-center gap-2">
                <Wallet size={16} className="text-amber-400" />
                <span className="text-white font-mono font-bold">15,250,000 ₫</span>
              </div>
              <UserCircle size={32} className="text-slate-500" />
            </div>
          </header>

          <div className="p-4">
            <Routes>
              <Route path="/" element={<PagePlaceholder title="Dashboard" desc="Trung tâm điều hành tổng quát." />} />
              
              {/* KẾT NỐI THÀNH CÔNG KHOANG LÁI CHẤM ĐIỂM */}
              <Route path="/grading" element={<GradingStudio />} />
              
              <Route path="/math" element={<PagePlaceholder title="Math Philosophy" desc="Logic học & Giải toán." />} />
              <Route path="/content" element={<PagePlaceholder title="Content Creator" desc="Trợ lý soạn giảng AI." />} />
              <Route path="/virtual-studio" element={<PagePlaceholder title="Virtual Teacher" desc="Nhân bản AI Human." />} />
              <Route path="/billing" element={<PagePlaceholder title="Global Market" desc="Quản lý gói cước." />} />
            </Routes>
          </div>
        </main>
      </div>
    </Router>
  );
}

export default App;
