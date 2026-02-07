import React, { useState, useEffect, useRef } from 'react';
import { 
  Cpu, Zap, Server, Activity, FileJson, CheckCircle2, 
  AlertTriangle, Loader2, Layers, BrainCircuit, FileDigit, 
  Users, Play, Pause, Settings, Globe, ScanLine, BarChart3,
  ChevronRight, ChevronDown, Microscope, ArrowRight, UploadCloud,
  Terminal
} from 'lucide-react';

// --- IMPORT TYPES TỪ CLASSROOM MANAGER (Hoặc định nghĩa lại để độc lập) ---
// Để đảm bảo file này chạy ngay lập tức, tôi định nghĩa lại Interface tương thích.
import { StudentSubmission, DeltaMetrics, Language, MathTopic } from './ClassroomManager';

// ==========================================
// 1. DEEP TOPIC MATRIX (MA TRẬN CHUYÊN ĐỀ SÂU)
// ==========================================

const TOPIC_MATRIX = {
  ALGEBRA: {
    label: { vi: 'Đại số', en: 'Algebra', zh: '代数' },
    subs: {
      INEQUALITY: { label: { vi: 'Bất đẳng thức (AM-GM)', en: 'Inequalities', zh: '不等式' } },
      EQUATION: { label: { vi: 'Phương trình / HPT', en: 'Equations', zh: '方程' } },
      FUNCTION: { label: { vi: 'Hàm số & Đồ thị', en: 'Functions', zh: '函数' } }
    }
  },
  GEOMETRY: {
    label: { vi: 'Hình học', en: 'Geometry', zh: '几何' },
    subs: {
      SPACE: { label: { vi: 'Hình học không gian', en: 'Solid Geometry', zh: '立体几何' } },
      PLANE: { label: { vi: 'Hình học phẳng', en: 'Plane Geometry', zh: '平面几何' } },
      VECTOR: { label: { vi: 'Vectơ & Tọa độ', en: 'Vectors', zh: '向量' } }
    }
  },
  CALCULUS: {
    label: { vi: 'Giải tích', en: 'Calculus', zh: '微积分' },
    subs: {
      DERIVATIVE: { label: { vi: 'Đạo hàm', en: 'Derivatives', zh: '导数' } },
      INTEGRAL: { label: { vi: 'Tích phân', en: 'Integrals', zh: '积分' } }
    }
  }
};

// ==========================================
// 2. ATOMIC PROMPT ROUTING (LOGIC ĐIỀU HƯỚNG AI)
// ==========================================

const generateSystemPrompt = (topic: string, subTopic: string, lang: Language): string => {
  const timestamp = new Date().toISOString();
  let prompt = `[SYSTEM_INIT ${timestamp}] ROLE: Senior Math Grader. MODE: Strict. LANG: ${lang.toUpperCase()}.\n`;
  
  // 1. Cultural Context Injection
  if (lang === 'zh') {
    prompt += ">> STANDARD: GAOKAO (高考). Deduct points for missing '解:' (Solution) or '证明:' (Proof). Check for logical leaps.\n";
  } else if (lang === 'vi') {
    prompt += ">> STANDARD: MOET VIETNAM. Check for 'Điều kiện xác định' (Domain). Deduct 0.25 for missing units.\n";
  } else {
    prompt += ">> STANDARD: INTERNATIONAL (SAT/IB). Focus on logical flow and final accuracy.\n";
  }

  // 2. Atomic Topic Logic
  prompt += `>> CONTEXT: ${topic} > ${subTopic}.\n`;
  
  if (topic === 'ALGEBRA') {
    if (subTopic === 'INEQUALITY') prompt += ">> INSTRUCTION: Verify equality conditions (Dấu bằng). Check for circular reasoning in proofs.";
    if (subTopic === 'EQUATION') prompt += ">> INSTRUCTION: Check for extraneous roots (Nghiệm ngoại lai) when squaring both sides.";
  } else if (topic === 'GEOMETRY') {
    if (subTopic === 'SPACE') prompt += ">> INSTRUCTION: Verify 3D projection logic. Ensure lines are proven parallel/perpendicular before use.";
  } else if (topic === 'CALCULUS') {
    prompt += ">> INSTRUCTION: Check limit notation and continuity conditions.";
  }

  return prompt;
};

// ==========================================
// 3. UI SUB-COMPONENTS
// ==========================================

const TierBadge = ({ tier }: { tier: string }) => {
  const styles: any = {
    'FLASH': 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30',
    'PRO': 'bg-blue-500/10 text-blue-400 border-blue-500/30',
    'ULTRA': 'bg-purple-500/10 text-purple-400 border-purple-500/30',
  };
  return (
    <span className={`px-3 py-1 rounded-full text-[10px] font-tech font-bold border ${styles[tier] || styles['PRO']} flex items-center gap-2 shadow-[0_0_10px_rgba(0,0,0,0.2)]`}>
      {tier === 'ULTRA' && <Zap size={12} className="animate-pulse" />}
      TIER: {tier}
    </span>
  );
};

// ==========================================
// 4. MAIN COMPONENT: GRADING STUDIO
// ==========================================

interface GradingStudioProps {
  inputQueue?: StudentSubmission[];
}

const GradingStudio: React.FC<GradingStudioProps> = ({ inputQueue = [] }) => {
  // --- STATE MANAGEMENT ---
  const [queue, setQueue] = useState<StudentSubmission[]>(inputQueue);
  const [activeIdx, setActiveIdx] = useState<number>(-1);
  const [isRunning, setIsRunning] = useState(false);
  
  // Configuration
  const [lang, setLang] = useState<Language>('vi');
  const [domain, setDomain] = useState('ALGEBRA');
  const [subTopic, setSubTopic] = useState('INEQUALITY');
  
  // Telemetry
  const [logs, setLogs] = useState<string[]>([]);
  const [step, setStep] = useState<'idle' | 'scanning' | 'analyzing' | 'grading' | 'complete'>('idle');

  const addLog = (msg: string) => setLogs(prev => [`[${new Date().toLocaleTimeString()}] ${msg}`, ...prev]);
  const activeItem = activeIdx >= 0 ? queue[activeIdx] : null;

  // --- INDUSTRIAL EXECUTION LOOP (THE ENGINE) ---
  useEffect(() => {
    if (!isRunning) return;
    
    const processNext = async () => {
      // 1. Find next item
      const nextIdx = queue.findIndex(i => i.status === 'ready');
      if (nextIdx === -1) { 
        setIsRunning(false); 
        setStep('idle');
        addLog(">>> BATCH SEQUENCE COMPLETED. ENGINE STANDBY."); 
        return; 
      }
      
      setActiveIdx(nextIdx);
      const item = queue[nextIdx];
      const metrics = item.files[0].metrics; // Lấy chỉ số Delta thực tế từ file

      // --- PHASE 1: DELTA SCANNING ---
      setStep('scanning');
      addLog(`[${item.studentInfo.studentId}] Initiating Delta Scan...`);
      // Giả lập thời gian quét dựa trên độ phức tạp file (nếu có metrics)
      const scanTime = metrics ? metrics.structuralComplexity * 1000 + 500 : 1000;
      await new Promise(r => setTimeout(r, scanTime));

      // --- PHASE 2: PROMPT INJECTION ---
      setStep('analyzing');
      const prompt = generateSystemPrompt(domain, subTopic, lang);
      addLog(`[AI KERNEL] Injecting Context: ${domain}::${subTopic}`);
      addLog(`[PROMPT] "${prompt.substring(0, 60)}..."`);
      await new Promise(r => setTimeout(r, 800));

      // --- PHASE 3: GRADING EXECUTION (SIMULATION BASED ON REAL METRICS) ---
      setStep('grading');
      
      // Tính điểm dựa trên chỉ số Delta (Logic giả lập nhưng có cơ sở)
      // InkDensity thấp (< 0.05) => Bài làm sơ sài => Điểm thấp
      // StructuralComplexity cao => Bài làm chi tiết => Điểm cao
      let calculatedScore = 0;
      let feedback = "";
      let tier = "PRO";

      if (metrics) {
        const base = metrics.inkDensity * 100; // Ví dụ: 0.08 -> 8.0
        const bonus = metrics.structuralComplexity * 2;
        calculatedScore = Math.min(10, Math.max(2, base + bonus));
        
        if (metrics.inkDensity < 0.03) {
          feedback = lang === 'vi' ? "Bài làm quá sơ sài. Thiếu các bước giải chi tiết." : "Submission too brief. Missing detailed steps.";
          tier = "FLASH";
        } else if (metrics.structuralComplexity > 0.7) {
          feedback = lang === 'vi' ? "Trình bày xuất sắc. Lập luận chặt chẽ." : "Excellent presentation. Rigorous reasoning.";
          tier = "ULTRA";
        } else {
          feedback = lang === 'vi' ? "Bài làm đạt yêu cầu. Cần chú ý trình bày sạch sẽ hơn." : "Satisfactory submission. Improve handwriting clarity.";
        }
      } else {
        // Fallback nếu không có metrics
        calculatedScore = 7.5;
        feedback = "Data processed via fallback mode.";
      }

      const confidence = metrics ? 0.8 + (metrics.inkDensity * 0.2) : 0.85;

      // Update Queue
      setQueue(prev => prev.map((q, i) => i === nextIdx ? { 
        ...q, 
        status: 'locked', // Mark as done
        // @ts-ignore: Mở rộng type StudentSubmission tạm thời cho kết quả
        result: { 
            score: calculatedScore.toFixed(2),
            confidence: confidence,
            tier: tier,
            feedback: feedback,
            promptUsed: prompt
        }
      } : q));
      
      setStep('complete');
      addLog(`[RESULT] ${item.studentInfo.fullName}: ${calculatedScore.toFixed(2)} / 10.0`);
      
      // Next Loop
      setTimeout(processNext, 1000);
    };

    processNext();
  }, [isRunning, queue, domain, subTopic, lang]);

  // --- RENDER ---
  return (
    <div className="h-full flex flex-col bg-[#0F172A] text-slate-200 font-sans animate-fade-in">
      
      {/* 1. COMMAND BAR (HEADER) */}
      <div className="h-16 bg-[#1E293B] border-b border-slate-700 flex items-center justify-between px-6 shadow-xl z-20">
        <div className="flex items-center gap-6">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-gradient-to-br from-cyan-500 to-blue-600 rounded-lg flex items-center justify-center shadow-lg shadow-cyan-500/20">
              <Cpu size={18} className="text-white" />
            </div>
            <div>
              <h1 className="font-main font-bold text-white leading-none tracking-wide">INTELGRADE <span className="text-cyan-400">V10</span></h1>
              <span className="text-[10px] font-tech text-slate-400 tracking-widest">CORE V27+ INDUSTRIAL</span>
            </div>
          </div>

          {/* Language Switch */}
          <div className="flex bg-slate-900 rounded p-1 border border-slate-700">
            {(['vi', 'en', 'zh'] as Language[]).map((l) => (
              <button key={l} onClick={() => setLang(l)} className={`px-3 py-1 text-xs font-bold rounded uppercase transition-colors ${lang === l ? 'bg-slate-700 text-white shadow' : 'text-slate-500 hover:text-slate-300'}`}>
                {l}
              </button>
            ))}
          </div>
        </div>

        <div className="flex items-center gap-3">
          {/* Topic Selector */}
          <div className="flex items-center gap-2 bg-slate-900 border border-slate-600 px-3 py-1.5 rounded shadow-inner">
            <BrainCircuit size={14} className="text-cyan-400"/>
            <select value={domain} onChange={(e)=>setDomain(e.target.value)} className="bg-transparent text-xs font-bold outline-none text-slate-200 cursor-pointer">
              {Object.keys(TOPIC_MATRIX).map(k => <option key={k} value={k}>{k}</option>)}
            </select>
            <ChevronRight size={12} className="text-slate-600"/>
            <select value={subTopic} onChange={(e)=>setSubTopic(e.target.value)} className="bg-transparent text-xs font-bold outline-none text-cyan-300 cursor-pointer">
              {/* @ts-ignore */}
              {Object.keys(TOPIC_MATRIX[domain].subs).map(k => <option key={k} value={k}>{k}</option>)}
            </select>
          </div>

          {/* Action Button */}
          <button 
            onClick={() => setIsRunning(!isRunning)} 
            disabled={queue.length === 0} 
            className={`px-6 py-2 rounded font-bold text-sm flex items-center gap-2 shadow-lg transition-all ${isRunning ? 'bg-red-600 hover:bg-red-500 shadow-red-900/20' : 'bg-cyan-600 hover:bg-cyan-500 shadow-cyan-900/20'} disabled:opacity-50 disabled:cursor-not-allowed`}
          >
            {isRunning ? <Pause size={16} /> : <Play size={16} />} 
            {isRunning ? 'HALT ENGINE' : 'START BATCH'}
          </button>
        </div>
      </div>

      {/* 2. PIPELINE VISUALIZER (TOP BAR) */}
      <div className="w-full bg-slate-900/80 border-b border-white/5 p-4 relative overflow-hidden">
        <div className="absolute inset-0 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] opacity-5"></div>
        <div className="relative z-10 flex items-center justify-center gap-12">
          
          {/* Step 1 */}
          <div className={`flex flex-col items-center gap-2 transition-all duration-500 ${step === 'scanning' ? 'opacity-100 scale-110' : 'opacity-40 grayscale'}`}>
            <div className={`w-10 h-10 rounded-full flex items-center justify-center border ${step === 'scanning' ? 'border-blue-400 bg-blue-500/20 animate-pulse' : 'border-slate-600 bg-slate-800'}`}>
              <ScanLine size={18} className="text-blue-400" />
            </div>
            <span className="text-[10px] font-tech uppercase tracking-wider text-blue-300">Delta Scan</span>
          </div>
          
          <div className={`h-0.5 w-16 ${step === 'scanning' ? 'bg-blue-500' : 'bg-slate-800'}`} />

          {/* Step 2 */}
          <div className={`flex flex-col items-center gap-2 transition-all duration-500 ${step === 'analyzing' ? 'opacity-100 scale-110' : 'opacity-40 grayscale'}`}>
            <div className={`w-12 h-12 rounded-full flex items-center justify-center border-2 ${step === 'analyzing' ? 'border-purple-400 bg-purple-500/20 shadow-[0_0_15px_currentColor]' : 'border-slate-600 bg-slate-800'}`}>
              <Server size={20} className={step === 'analyzing' ? 'text-purple-400 animate-spin-slow' : 'text-slate-500'} />
            </div>
            <span className="text-[10px] font-tech uppercase tracking-wider font-bold text-purple-400">Prompt Inject</span>
          </div>

          <div className={`h-0.5 w-16 ${step === 'analyzing' ? 'bg-purple-500' : 'bg-slate-800'}`} />

          {/* Step 3 */}
          <div className={`flex flex-col items-center gap-2 transition-all duration-500 ${step === 'grading' ? 'opacity-100 scale-110' : 'opacity-40 grayscale'}`}>
            <div className={`w-10 h-10 rounded-full flex items-center justify-center border ${step === 'grading' ? 'border-emerald-400 bg-emerald-500/20' : 'border-slate-600 bg-slate-800'}`}>
              <CheckCircle2 size={18} className="text-emerald-400" />
            </div>
            <span className="text-[10px] font-tech uppercase tracking-wider text-emerald-300">Grading</span>
          </div>
        </div>
      </div>

      {/* 3. MAIN WORKSPACE (3-COLUMN GRID) */}
      <div className="flex-1 grid grid-cols-12 gap-0 overflow-hidden">
        
        {/* LEFT: BATCH QUEUE */}
        <div className="col-span-3 bg-[#131524] border-r border-slate-700 flex flex-col">
          <div className="p-3 border-b border-slate-700 bg-slate-900/50 flex justify-between items-center">
            <span className="text-xs font-bold text-slate-400 uppercase tracking-wider">Processing Queue</span>
            <span className="text-[10px] bg-slate-800 px-2 py-0.5 rounded text-slate-500">{queue.length} items</span>
          </div>
          <div className="flex-1 overflow-y-auto p-2 space-y-1 custom-scrollbar">
            {queue.map((item, idx) => (
              <div 
                key={item.id} 
                onClick={() => setActiveIdx(idx)} 
                className={`p-3 rounded border cursor-pointer transition-all relative overflow-hidden group 
                  ${idx === activeIdx ? 'bg-blue-900/20 border-cyan-500/50 shadow-[inset_0_0_10px_rgba(6,182,212,0.1)]' : 'bg-slate-800/30 border-slate-700 hover:border-slate-600'}
                `}
              >
                <div className="relative flex justify-between items-center z-10">
                  <div>
                    <div className="font-bold text-xs text-slate-200 group-hover:text-white">{item.studentInfo.fullName}</div>
                    <div className="text-[10px] font-mono text-slate-500 flex items-center gap-1 mt-1">
                      {item.status === 'locked' ? <CheckCircle2 size={10} className="text-emerald-500" /> : <Loader2 size={10} className={item.status === 'ready' ? 'hidden' : 'animate-spin'} />}
                      {item.status.toUpperCase()}
                    </div>
                  </div>
                  {/* @ts-ignore */}
                  {item.result && (
                    <div className="text-right">
                      <div className="text-sm font-tech font-bold text-emerald-400">{item.result.score}</div>
                      <div className="text-[8px] text-slate-500">SCORE</div>
                    </div>
                  )}
                </div>
                {/* Progress Bar Background */}
                {idx === activeIdx && isRunning && (
                  <div className="absolute bottom-0 left-0 h-0.5 bg-cyan-500 animate-[load_2s_ease-in-out_infinite]" style={{width: '100%'}} />
                )}
              </div>
            ))}
          </div>
        </div>

        {/* CENTER: ACTIVE IMAGE & VISUALIZATION */}
        <div className="col-span-6 bg-[#0F172A] relative flex flex-col">
          {/* Status Bar */}
          <div className="h-8 border-b border-slate-700 flex items-center px-4 gap-4 bg-slate-900/30 justify-between">
            <div className="flex items-center gap-2 text-[10px] text-slate-400">
              <ScanLine size={12} />
              <span>DELTA SENSORY: {activeItem?.files[0].metrics ? 'ACTIVE' : 'IDLE'}</span>
            </div>
            <div className="text-[10px] font-mono text-slate-500">ID: {activeItem?.id || 'NULL'}</div>
          </div>

          {/* Image Canvas */}
          <div className="flex-1 relative flex items-center justify-center p-8 overflow-hidden bg-slate-950">
            {/* Grid Background */}
            <div className="absolute inset-0 bg-[linear-gradient(rgba(30,41,59,0.3)_1px,transparent_1px),linear-gradient(90deg,rgba(30,41,59,0.3)_1px,transparent_1px)] bg-[size:20px_20px] pointer-events-none" />
            
            {activeItem ? (
              <div className="relative shadow-2xl shadow-black/80 group transition-all duration-500">
                <img 
                  src={activeItem.files[0].previewUrl} 
                  className={`max-h-[600px] object-contain rounded border border-slate-600 transition-all duration-500 ${step === 'scanning' ? 'opacity-60 grayscale blur-[1px]' : 'opacity-100'}`} 
                />
                
                {/* Scanning Laser Effect */}
                {step === 'scanning' && (
                  <div className="absolute top-0 left-0 w-full h-1 bg-cyan-400 shadow-[0_0_20px_rgba(34,211,238,1)] animate-[scan_1.5s_ease-in-out_infinite] z-20" />
                )}

                {/* Delta Metrics Overlay (HUD) */}
                {activeItem.files[0].metrics && step !== 'scanning' && (
                  <>
                    <div className="absolute top-4 right-4 bg-black/80 backdrop-blur-md p-3 rounded border border-cyan-500/30 text-[10px] font-mono text-cyan-300 shadow-lg">
                      <div className="flex justify-between gap-4 mb-1"><span>INK DENSITY:</span> <span className="font-bold text-white">{(activeItem.files[0].metrics.inkDensity * 100).toFixed(1)}%</span></div>
                      <div className="w-24 h-1 bg-slate-700 rounded-full overflow-hidden"><div className="h-full bg-cyan-500" style={{width: `${activeItem.files[0].metrics.inkDensity * 100}%`}}/></div>
                    </div>
                    
                    <div className="absolute bottom-4 left-4 bg-black/80 backdrop-blur-md p-3 rounded border border-purple-500/30 text-[10px] font-mono text-purple-300 shadow-lg">
                      <div className="flex justify-between gap-4 mb-1"><span>ENTROPY:</span> <span className="font-bold text-white">{activeItem.files[0].metrics.whiteSpaceEntropy.toFixed(2)}</span></div>
                      <div className="w-24 h-1 bg-slate-700 rounded-full overflow-hidden"><div className="h-full bg-purple-500" style={{width: `${activeItem.files[0].metrics.whiteSpaceEntropy * 100}%`}}/></div>
                    </div>
                  </>
                )}
              </div>
            ) : (
              <div className="text-slate-600 flex flex-col items-center animate-pulse">
                <Microscope size={64} className="opacity-20 mb-4" />
                <p className="font-tech text-sm tracking-widest">AWAITING INPUT STREAM</p>
              </div>
            )}
          </div>
        </div>

        {/* RIGHT: INTELLIGENCE PANEL */}
        <div className="col-span-3 bg-[#131524] border-l border-slate-700 flex flex-col">
          
          {/* 1. Delta Indicators Chart */}
          <div className="p-4 border-b border-slate-700">
            <h3 className="text-xs font-bold text-cyan-400 uppercase mb-3 flex items-center gap-2">
              <Activity size={14} /> Delta Indicators
            </h3>
            {activeItem?.files[0].metrics ? (
              <div className="space-y-3">
                {[
                  { label: 'Ink Density', val: activeItem.files[0].metrics.inkDensity, color: 'bg-cyan-500' },
                  { label: 'Edge Sharpness', val: activeItem.files[0].metrics.edgeTransitions, color: 'bg-blue-500' },
                  { label: 'Structure', val: activeItem.files[0].metrics.structuralComplexity, color: 'bg-purple-500' },
                  { label: 'Symmetry', val: activeItem.files[0].metrics.symmetryScore, color: 'bg-emerald-500' },
                ].map((m) => (
                  <div key={m.label}>
                    <div className="flex justify-between text-[9px] text-slate-400 mb-1">
                      <span>{m.label}</span>
                      <span className="font-mono text-white">{(m.val * 100).toFixed(0)}%</span>
                    </div>
                    <div className="h-1.5 bg-slate-800 rounded-full overflow-hidden">
                      <div className={`h-full ${m.color} transition-all duration-500`} style={{ width: `${m.val * 100}%` }} />
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="h-32 flex items-center justify-center text-[10px] text-slate-600 italic border border-dashed border-slate-700 rounded bg-slate-900/50">
                No Data Available
              </div>
            )}
          </div>

          {/* 2. AI Assessment Result */}
          <div className="p-4 border-b border-slate-700 bg-slate-900/30">
            <h3 className="text-xs font-bold text-emerald-400 uppercase mb-2 flex items-center gap-2">
              <FileJson size={14} /> AI Assessment
            </h3>
            {/* @ts-ignore */}
            {activeItem?.result ? (
              <div className="bg-slate-800 rounded p-3 border border-slate-700 shadow-lg">
                <div className="flex justify-between items-end mb-2">
                  <span className="text-[10px] text-slate-400">FINAL SCORE</span>
                  <span className="text-3xl font-tech font-bold text-white">{activeItem.result.score}</span>
                </div>
                <div className="text-[10px] text-slate-300 italic border-t border-slate-700 pt-2 mb-2">
                  "{activeItem.result.feedback}"
                </div>
                <div className="flex gap-2">
                  <span className="px-1.5 py-0.5 bg-slate-700 rounded text-[8px] text-slate-400 font-bold border border-slate-600">
                    CONF: {(activeItem.result.confidence * 100).toFixed(0)}%
                  </span>
                  <TierBadge tier={activeItem.result.tier} />
                </div>
              </div>
            ) : (
              <div className="text-[10px] text-slate-500 flex items-center gap-2">
                <Loader2 size={10} className="animate-spin" /> Waiting for grading engine...
              </div>
            )}
          </div>

          {/* 3. System Telemetry Logs */}
          <div className="flex-1 flex flex-col overflow-hidden">
            <div className="px-4 py-2 bg-slate-900 border-b border-slate-800 flex justify-between items-center">
              <span className="text-[10px] font-bold text-slate-500 uppercase flex items-center gap-2"><Terminal size={10}/> System Telemetry</span>
              <span className="text-[9px] text-slate-600 font-mono">LIVE</span>
            </div>
            <div className="flex-1 overflow-y-auto p-3 font-mono text-[9px] space-y-1 text-slate-400 custom-scrollbar bg-[#0a0a16]">
              {logs.map((log, i) => (
                <div key={i} className="border-b border-slate-800/50 pb-0.5 mb-0.5 last:border-0 break-words hover:text-slate-200 transition-colors">
                  <span className="text-slate-600 mr-2">{log.split(']')[0]}]</span>
                  {log.split(']')[1]}
                </div>
              ))}
              {logs.length === 0 && <span className="text-slate-600 italic">System logs will appear here...</span>}
            </div>
          </div>

        </div>
      </div>
    </div>
  );
};

export default GradingStudio;
