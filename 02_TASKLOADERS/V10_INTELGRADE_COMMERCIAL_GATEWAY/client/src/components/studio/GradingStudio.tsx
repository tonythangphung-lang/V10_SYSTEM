import React, { useState, useRef } from 'react';
import { 
  UploadCloud, 
  Cpu, 
  Zap, 
  ShieldCheck, 
  Server, 
  ArrowRight, 
  Code, 
  Activity,
  FileJson,
  CheckCircle2,
  AlertTriangle,
  Loader2
} from 'lucide-react';

// --- 1. TYPES & INTERFACES ---

type ProcessingTier = 'T1_MILITIA' | 'T2_REGULAR' | 'T3_GEMINI' | null;
type PipelineStep = 'idle' | 'uploading' | 'signal_gate' | 'processing' | 'complete' | 'error';

interface GradingResult {
  student_id: string;
  score: number;
  confidence: number; // 0.0 - 1.0
  tier_used: ProcessingTier;
  processing_time_ms: number;
  raw_data: any; // JSON trả về từ server
  feedback: string;
}

// --- 2. COMPONENT: TIER BADGE (Hiển thị cấp độ xử lý) ---
const TierBadge = ({ tier }: { tier: ProcessingTier }) => {
  if (!tier) return null;
  
  const styles = {
    'T1_MILITIA': 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30', // Nhanh, rẻ
    'T2_REGULAR': 'bg-blue-500/10 text-blue-400 border-blue-500/30',       // Cân bằng
    'T3_GEMINI': 'bg-purple-500/10 text-purple-400 border-purple-500/30',   // Thông minh nhất
  };

  const labels = {
    'T1_MILITIA': 'T1: LOCAL OCR',
    'T2_REGULAR': 'T2: HYBRID',
    'T3_GEMINI': 'T3: GEMINI ULTRA',
  };

  return (
    <span className={`px-3 py-1 rounded-full text-xs font-tech font-bold border ${styles[tier]} flex items-center gap-2 shadow-[0_0_10px_rgba(0,0,0,0.2)]`}>
      {tier === 'T3_GEMINI' && <Zap size={12} className="animate-pulse" />}
      {labels[tier]}
    </span>
  );
};

// --- 3. MAIN COMPONENT: GRADING STUDIO ---

const GradingStudio: React.FC = () => {
  // State
  const [file, setFile] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [step, setStep] = useState<PipelineStep>('idle');
  const [result, setResult] = useState<GradingResult | null>(null);
  const [logs, setLogs] = useState<string[]>([]); // Nhật ký hệ thống

  // Refs
  const fileInputRef = useRef<HTMLInputElement>(null);

  // Helper: Thêm log
  const addLog = (msg: string) => setLogs(prev => [`[${new Date().toLocaleTimeString()}] ${msg}`, ...prev]);

  // --- LOGIC KẾT NỐI BACKEND (CORE) ---
  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFile = e.target.files?.[0];
    if (!selectedFile) return;

    // 1. Setup UI
    setFile(selectedFile);
    setPreviewUrl(URL.createObjectURL(selectedFile));
    setStep('idle');
    setResult(null);
    setLogs([]);
    addLog(`File loaded: ${selectedFile.name} (${(selectedFile.size / 1024).toFixed(2)} KB)`);
  };

  const startGradingProcess = async () => {
    if (!file) return;

    try {
      // Giai đoạn 1: Upload & Signal Gate
      setStep('uploading');
      addLog("Initiating secure upload...");
      
      const formData = new FormData();
      formData.append('file', file);

      // Giả lập độ trễ mạng một chút để UI mượt hơn
      await new Promise(r => setTimeout(r, 800)); 
      
      setStep('signal_gate');
      addLog("Signal Gate: Analyzing complexity...");
      
      // Giai đoạn 2: Gọi API thực tế
      setStep('processing');
      
      // --- KẾT NỐI API THỰC TẾ ---
      // Lưu ý: Nếu chưa chạy Backend, đoạn này sẽ nhảy vào catch (Simulation Mode)
      const response = await fetch('http://localhost:8000/api/grade', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) throw new Error(`Server Error: ${response.status}`);

      const data = await response.json();
      
      // Giai đoạn 3: Hoàn tất
      setResult({
        student_id: data.student_id || "UNKNOWN",
        score: data.score || 0,
        confidence: data.confidence || 0,
        tier_used: data.tier || 'T2_REGULAR',
        processing_time_ms: data.time || 0,
        raw_data: data,
        feedback: data.feedback || "No feedback provided."
      });
      
      setStep('complete');
      addLog(`Success: Processed via ${data.tier}`);

    } catch (error) {
      console.error("API Error:", error);
      addLog("⚠️ Connection failed. Switching to SIMULATION MODE.");
      
      // --- CHẾ ĐỘ GIẢ LẬP (FALLBACK) ---
      // Để bạn test UI khi chưa bật Python Backend
      setTimeout(() => {
        setResult({
          student_id: "STD-2024-001",
          score: 8.75,
          confidence: 0.94,
          tier_used: 'T3_GEMINI', // Giả lập bài khó cần Gemini
          processing_time_ms: 1450,
          raw_data: { 
            details: "Simulation Data", 
            ocr_text: "2x + 5 = 15 => 2x = 10 => x = 5" 
          },
          feedback: "Bài làm tốt, logic giải phương trình chính xác. Chữ viết hơi mờ ở dòng 2."
        });
        setStep('complete');
      }, 2000);
    }
  };

  return (
    <div className="h-full flex flex-col gap-6 animate-fade-in p-2">
      
      {/* --- 1. PIPELINE VISUALIZER (ORCHESTRATOR UI) --- */}
      <div className="w-full bg-slate-900/80 border border-white/10 rounded-xl p-4 relative overflow-hidden">
        {/* Background Grid Effect */}
        <div className="absolute inset-0 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] opacity-10"></div>
        
        <div className="relative z-10 flex items-center justify-between px-8">
          
          {/* Node 1: Input */}
          <div className={`flex flex-col items-center gap-2 transition-opacity ${step === 'idle' || step === 'uploading' ? 'opacity-100' : 'opacity-50'}`}>
            <div className={`w-10 h-10 rounded-full flex items-center justify-center border ${step === 'uploading' ? 'border-blue-400 bg-blue-500/20 animate-pulse' : 'border-slate-600 bg-slate-800'}`}>
              <UploadCloud size={18} className="text-blue-400" />
            </div>
            <span className="text-[10px] font-tech uppercase tracking-wider text-slate-400">Input</span>
          </div>

          <ArrowRight size={16} className="text-slate-600" />

          {/* Node 2: Signal Gate (Router) */}
          <div className={`flex flex-col items-center gap-2 transition-opacity ${step === 'signal_gate' ? 'opacity-100 scale-110' : 'opacity-50'}`}>
            <div className={`w-12 h-12 rounded-full flex items-center justify-center border-2 ${step === 'signal_gate' ? 'border-amber-400 bg-amber-500/20 shadow-[0_0_15px_rgba(251,191,36,0.4)]' : 'border-slate-600 bg-slate-800'}`}>
              <Server size={20} className={step === 'signal_gate' ? 'text-amber-400 animate-spin-slow' : 'text-slate-500'} />
            </div>
            <span className="text-[10px] font-tech uppercase tracking-wider text-amber-400 font-bold">Signal Gate</span>
          </div>

          <ArrowRight size={16} className="text-slate-600" />

          {/* Node 3: Processing Tiers */}
          <div className={`flex flex-col items-center gap-2 transition-opacity ${step === 'processing' ? 'opacity-100' : 'opacity-50'}`}>
            <div className="flex gap-2">
              {/* T1 Node */}
              <div className={`w-3 h-3 rounded-full ${result?.tier_used === 'T1_MILITIA' ? 'bg-emerald-500 shadow-[0_0_8px_#10b981]' : 'bg-slate-700'}`} />
              {/* T2 Node */}
              <div className={`w-3 h-3 rounded-full ${result?.tier_used === 'T2_REGULAR' ? 'bg-blue-500 shadow-[0_0_8px_#3b82f6]' : 'bg-slate-700'}`} />
              {/* T3 Node */}
              <div className={`w-3 h-3 rounded-full ${result?.tier_used === 'T3_GEMINI' ? 'bg-purple-500 shadow-[0_0_8px_#a855f7]' : 'bg-slate-700'}`} />
            </div>
            <span className="text-[10px] font-tech uppercase tracking-wider text-slate-400">AI Core</span>
          </div>

          <ArrowRight size={16} className="text-slate-600" />

          {/* Node 4: Output */}
          <div className={`flex flex-col items-center gap-2 transition-opacity ${step === 'complete' ? 'opacity-100' : 'opacity-50'}`}>
            <div className={`w-10 h-10 rounded-full flex items-center justify-center border ${step === 'complete' ? 'border-emerald-400 bg-emerald-500/20' : 'border-slate-600 bg-slate-800'}`}>
              <CheckCircle2 size={18} className="text-emerald-400" />
            </div>
            <span className="text-[10px] font-tech uppercase tracking-wider text-slate-400">Result</span>
          </div>

        </div>
      </div>

      {/* --- 2. WORKSPACE (SPLIT VIEW) --- */}
      <div className="flex-1 grid grid-cols-12 gap-6 min-h-[500px]">
        
        {/* LEFT: INPUT ZONE */}
        <div className="col-span-5 flex flex-col gap-4">
          <div 
            className={`flex-1 border-2 border-dashed rounded-xl relative overflow-hidden transition-all group
              ${file ? 'border-slate-600 bg-slate-900' : 'border-slate-600 hover:border-blue-500 hover:bg-slate-800/50 cursor-pointer'}
            `}
            onClick={() => !file && fileInputRef.current?.click()}
          >
            {previewUrl ? (
              <>
                <img src={previewUrl} alt="Upload" className="w-full h-full object-contain p-2" />
                <button 
                  onClick={(e) => { e.stopPropagation(); setFile(null); setPreviewUrl(null); setResult(null); setStep('idle'); }}
                  className="absolute top-4 right-4 bg-black/60 hover:bg-red-500/80 text-white p-2 rounded-lg backdrop-blur transition-colors"
                >
                  <AlertTriangle size={16} />
                </button>
              </>
            ) : (
              <div className="absolute inset-0 flex flex-col items-center justify-center text-slate-500">
                <UploadCloud size={48} className="mb-4 opacity-50 group-hover:text-blue-400 transition-colors" />
                <p className="font-main font-bold">Kéo thả hoặc Click để tải ảnh</p>
                <p className="text-xs mt-2 opacity-60">Hỗ trợ JPG, PNG (Max 5MB)</p>
              </div>
            )}
            <input ref={fileInputRef} type="file" className="hidden" onChange={handleFileUpload} accept="image/*" />
          </div>

          {/* Action Button */}
          <button 
            onClick={startGradingProcess}
            disabled={!file || step === 'processing'}
            className={`
              w-full py-4 rounded-xl font-tech font-bold text-lg uppercase tracking-widest transition-all shadow-lg
              ${!file 
                ? 'bg-slate-800 text-slate-600 cursor-not-allowed' 
                : step === 'processing'
                  ? 'bg-amber-600/20 text-amber-400 border border-amber-500/30 cursor-wait'
                  : 'bg-blue-600 hover:bg-blue-500 text-white shadow-blue-900/30 hover:shadow-blue-500/40'}
            `}
          >
            {step === 'processing' ? (
              <span className="flex items-center justify-center gap-2">
                <Loader2 className="animate-spin" /> Processing...
              </span>
            ) : "Start Analysis Engine"}
          </button>
        </div>

        {/* RIGHT: RESULT & DATA ZONE */}
        <div className="col-span-7 flex flex-col gap-4">
          
          {/* Top Stats Bar */}
          <div className="grid grid-cols-3 gap-4">
            <div className="bg-slate-800/50 border border-white/5 p-4 rounded-xl">
              <p className="text-[10px] text-slate-400 uppercase font-bold">Confidence Score</p>
              <div className="flex items-end gap-2">
                <span className="text-2xl font-tech font-bold text-white">
                  {result ? `${(result.confidence * 100).toFixed(1)}%` : '--'}
                </span>
                {result && (
                  <div className="h-1.5 w-16 bg-slate-700 rounded-full mb-1.5 overflow-hidden">
                    <div className="h-full bg-emerald-500" style={{ width: `${result.confidence * 100}%` }} />
                  </div>
                )}
              </div>
            </div>

            <div className="bg-slate-800/50 border border-white/5 p-4 rounded-xl">
              <p className="text-[10px] text-slate-400 uppercase font-bold">Processing Tier</p>
              <div className="mt-1">
                {result ? <TierBadge tier={result.tier_used} /> : <span className="text-slate-600 font-tech">WAITING...</span>}
              </div>
            </div>

            <div className="bg-slate-800/50 border border-white/5 p-4 rounded-xl">
              <p className="text-[10px] text-slate-400 uppercase font-bold">Latency</p>
              <span className="text-2xl font-tech font-bold text-white">
                {result ? `${result.processing_time_ms}ms` : '--'}
              </span>
            </div>
          </div>

          {/* Main Data View (Tabs) */}
          <div className="flex-1 bg-slate-900/80 border border-white/10 rounded-xl overflow-hidden flex flex-col">
            <div className="flex border-b border-white/5 bg-slate-900">
              <button className="px-6 py-3 text-sm font-bold text-blue-400 border-b-2 border-blue-500 bg-blue-500/5">
                <FileJson size={14} className="inline mr-2" />
                Analysis Result
              </button>
              <button className="px-6 py-3 text-sm font-bold text-slate-500 hover:text-slate-300 transition-colors">
                <Activity size={14} className="inline mr-2" />
                System Logs
              </button>
            </div>

            <div className="flex-1 p-4 overflow-auto font-mono text-xs relative custom-scrollbar">
              {result ? (
                <>
                  {/* Feedback Section */}
                  <div className="mb-4 p-3 bg-emerald-900/20 border border-emerald-500/20 rounded text-emerald-300">
                    <strong className="block mb-1 uppercase text-[10px] tracking-wider opacity-70">AI Feedback:</strong>
                    {result.feedback}
                  </div>
                  
                  {/* Raw JSON */}
                  <pre className="text-slate-300 leading-relaxed">
                    {JSON.stringify(result.raw_data, null, 2)}
                  </pre>
                </>
              ) : (
                <div className="h-full flex flex-col items-center justify-center text-slate-600 gap-3">
                  <Code size={32} className="opacity-20" />
                  <p>Waiting for data stream...</p>
                  {logs.length > 0 && (
                    <div className="w-full max-w-md mt-4 text-left bg-black/30 p-3 rounded border border-white/5">
                      {logs.map((log, i) => (
                        <div key={i} className="text-slate-500 border-b border-white/5 last:border-0 py-1">{log}</div>
                      ))}
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>

        </div>
      </div>
    </div>
  );
};

export default GradingStudio;
