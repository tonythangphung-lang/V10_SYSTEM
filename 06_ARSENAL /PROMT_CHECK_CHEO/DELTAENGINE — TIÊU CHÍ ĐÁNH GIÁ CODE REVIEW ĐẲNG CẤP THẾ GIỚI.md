# 🏆 DELTAENGINE — TIÊU CHÍ ĐÁNH GIÁ CODE REVIEW ĐẲNG CẤP THẾ GIỚI

> **Chuẩn 100 điểm** · Tích hợp Google Engineering Standards + DeltaEngine V3 Requirements  
> Tác giả: Trí Tâm 17 · Chuẩn hóa bởi Claude Sonnet 4.6

---

## 📖 TRIẾT LÝ NỀN TẢNG

> *"Không có code hoàn hảo — chỉ có code tốt hơn."*  
> — Google Code Review Standards

Nhưng **DeltaEngine không chấp nhận triết lý đó ở 3 lĩnh vực sau:**
- **Memory**: Vượt 80MB = fail tuyệt đối, không thương lượng.
- **NaN**: Xuất hiện 1 NaN = fail tuyệt đối.
- **Production crash**: Không có fallback = fail tuyệt đối.

Ở tất cả lĩnh vực khác, tinh thần "better, not perfect" được áp dụng — nhưng với ngưỡng cao hơn bình thường.

---

## 🗂️ CẤU TRÚC ĐIỂM

| Nhóm | Tên | Điểm | Ghi chú |
|------|-----|------|---------|
| **I** | Design & Architecture | 20 | Nền tảng — sai ở đây thì mọi thứ đều sai |
| **II** | Readability & Maintainability | 15 | Code là tài liệu sống |
| **III** | Functionality & Correctness | 20 | Đúng là yêu cầu tối thiểu |
| **IV** | Test Quality | 15 | Test xấu = không có test |
| **V** | Performance (DeltaEngine-specific) | 20 | Đây là lý do DeltaEngine tồn tại |
| **VI** | Security & Robustness | 10 | Production-grade |
| **TỔNG** | | **100** | |

---

## I. DESIGN & ARCHITECTURE — 20 điểm

> **Triết lý:** Code sai vị trí, dù chạy đúng, cũng là nợ kỹ thuật.

### I.A — Single Source of Truth (6 điểm)

| Điểm | Tiêu chí | Bằng chứng cần có |
|------|---------|------------------|
| **6** | `orientMap`, `coherenceMap` chỉ được tính ở M03, chỉ được ĐỌC ở M05/M06. Nexus03Package là `ReadonlyFloat32` branded type. `Object.freeze()` được gọi khi tạo package. Không module nào tính lại dữ liệu đã có. | Grep: không có `computeOrientation` trong M05/M06. Kiểm tra type signature. |
| **4** | Đúng về logic nhưng thiếu branded type hoặc thiếu freeze ở 1 chỗ. | |
| **2** | Có ý thức về SoT nhưng 1-2 module vẫn tính lại. | |
| **0** | Không có khái niệm SoT — mỗi module tự tính theo cách riêng. | **Reject ngay** |

### I.B — Module Placement & Responsibility (5 điểm)

| Điểm | Tiêu chí | Bằng chứng cần có |
|------|---------|------------------|
| **5** | Mỗi function nằm đúng module. M03 = origin engine (không chứa vectorization logic). M05 = transformer (không chứa SAT build). M06 = vectorizer (không chứa healing logic). Data flow một chiều: M03 → M05 → M06. | Kiểm tra import graph — không có circular. |
| **3** | Đúng về lớn nhưng 1-2 function nhỏ đặt sai chỗ (có thể refactor sau). | |
| **1** | Module boundaries mờ, nhiều function cross-module. | |
| **0** | Không có boundary rõ ràng. | |

### I.C — Design Pattern Phù hợp (5 điểm)

| Điểm | Tiêu chí | Bằng chứng cần có |
|------|---------|------------------|
| **5** | BufferPool pattern đúng (acquire/release hoặc length-tracking). Loop specialization 3 zones. Grid dispatch 4 kernels. Fail-safe 4 levels trong vectorization. Tất cả patterns được implement đúng và nhất quán. | Code review từng pattern. |
| **4** | 3/4 pattern đúng, 1 pattern thiếu hoặc implement chưa đầy đủ. | |
| **2** | Pattern được dùng nhưng inconsistent — đôi khi dùng, đôi khi bỏ qua. | |
| **0** | Không có design pattern rõ ràng — ad-hoc code. | |

### I.D — Over-engineering Detection (4 điểm)

| Điểm | Tiêu chí | Bằng chứng cần có |
|------|---------|------------------|
| **4** | Mỗi abstraction có lý do tồn tại rõ ràng. Không có layer thừa. Interface size phù hợp — không quá lớn (vi phạm ISP) cũng không quá nhỏ (quá nhiều file). Optimization chỉ ở nơi có data backing (benchmark). | Đặt câu hỏi: "Xóa class/interface này đi có ảnh hưởng gì không?" |
| **3** | Có 1-2 abstraction thừa nhưng không gây hại. | |
| **1** | Over-engineered rõ rệt — nhiều interface/type không cần thiết, hoặc optimization không có benchmark backing. | |
| **0** | Premature optimization toàn bộ, code khó đọc vì quá "thông minh". | |

---

## II. READABILITY & MAINTAINABILITY — 15 điểm

> **Triết lý:** Code được đọc 10 lần nhiều hơn nó được viết. Người đọc tiếp theo có thể là chính bạn 6 tháng sau.

### II.A — Naming & Intent (4 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **4** | Tên biến/function/type nói lên **ý định** (intent), không chỉ mô tả cơ chế. Ví dụ: `computeOrientWeight()` không phải `calcNum()`. Constants có prefix rõ ràng (`EPS_THOMAS`, `POLY_GA`). Không có tên 1 chữ ngoài loop index và toán học ký hiệu chuẩn. |
| **3** | Naming tốt, 1-2 chỗ có thể cải thiện rõ ràng hơn. |
| **1** | Nhiều tên viết tắt khó hiểu, magic number, hoặc tên không phản ánh ý định. |
| **0** | `tmp`, `data2`, `flag1` — không thể hiểu code mà không hỏi tác giả. |

### II.B — Comment & Documentation (4 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **4** | Comments giải thích **TẠI SAO** (không phải **LÀM GÌ**). File header đầy đủ: changelog, memory budget table, math proof. Mọi constant có comment derivation (ví dụ: `// GA+GB=1, fit tại {0.25,0.5,0.75,1.0}`). Functions có `@complexity`, `@memory`, `@simd`, `@wasm-ready`. Không có comment nói điều hiển nhiên. |
| **3** | Phần lớn đạt nhưng thiếu comment derivation ở 1-2 constant, hoặc thiếu annotation ở 1-2 function. |
| **1** | Comment tồn tại nhưng chủ yếu giải thích **LÀM GÌ** thay vì **TẠI SAO**. Magic number không có giải thích. |
| **0** | Không có comment, không có header, magic number khắp nơi. |

### II.C — Error Messages & Observability (4 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **4** | Error message chứa: tên field, index, giá trị nhận được, giá trị kỳ vọng. Ví dụ: `"[Module05] orientMap[1234] = NaN (expected finite)"`. Telemetry log đầy đủ 11 fields. `assertFinite()` helper được dùng nhất quán. Khi fallback xảy ra, có log để debug. |
| **3** | Error message có nhưng thiếu context (không có index hoặc giá trị). |
| **1** | `throw new Error("invalid input")` — không debug được. |
| **0** | Silent fail — code nuốt lỗi mà không báo. |

### II.D — Code Complexity (3 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **3** | Không có function nào vượt 50 dòng (trừ khi có lý do rõ ràng như kernel optimization). Cyclomatic complexity ≤ 10. Nesting depth ≤ 3. Mỗi function làm đúng 1 việc (Single Responsibility rõ ràng). |
| **2** | 1-2 function hơi dài nhưng vẫn theo dõi được. |
| **1** | Function 100+ dòng làm nhiều việc, nested if sâu 4-5 tầng. |
| **0** | "God function" — 200+ dòng làm mọi thứ. |

---

## III. FUNCTIONALITY & CORRECTNESS — 20 điểm

> **Triết lý:** Đúng là yêu cầu tối thiểu. Đúng trong mọi trường hợp — đó là đẳng cấp.

### III.A — Spec Compliance (5 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **5** | Implement đúng 100% spec: 12-bước pipeline đúng thứ tự, 96 sample points, 4-level fail-safe, quantization công thức đúng. Output ranges đúng: `coherence ∈ [0,1]`, `theta ∈ [0,π)`, `distSqMap ∈ [0,∞)`. |
| **3** | Đúng về chức năng chính, có 1-2 edge case chưa xử lý. |
| **1** | Sai 1 bước quan trọng trong pipeline (ví dụ: thiếu tile cache, thiếu orientation guard). |
| **0** | Pipeline sai thứ tự hoặc thiếu bước. **Reject ngay.** |

### III.B — Numerical Correctness (6 điểm)

| Điểm | Tiêu chí | Ví dụ vi phạm |
|------|---------|--------------|
| **6** | EPS table đầy đủ 6 keys. Mọi phép chia có guard `Math.abs(b) < EPS.X`. Thomas có EPS_THOMAS guard. Newton có MAX_ITER=8 + EPS_NEWTON guard. `bilinearSampleOrientation` dùng complex interpolation `e^{2iθ}`. `unwrapOrientAlongStroke` được gọi trước Hermite fitting. | |
| **4** | 4/6 guards đúng, còn 2 điểm thiếu. | |
| **2** | Chỉ có `isFinite()` tại entry — không có guard trong computation. | NaN vẫn propagate qua Thomas |
| **0** | Không có guard nào — chạy được trên happy path, crash trên production. | **Reject** |

### III.C — Fail-Safe & Robustness (6 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **6** | 4 levels fail-safe đúng: Level 0 (< 4pts → line), Level 1 (Bezier), Level 2 (DeCasteljau split × 3), Level 3 (Hermite), Level 4 (Polyline guaranteed). Không bao giờ return `undefined` hay throw về caller. ADV-01 đến ADV-07 đều pass. |
| **4** | 3/4 levels. Còn 1 path có thể throw unexpected. |
| **2** | Có retry logic nhưng không có fallback cuối — hệ thống có thể output rác. |
| **0** | Không có fail-safe nào. Crash = crash. | **Reject** |

### III.D — Data Integrity (3 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **3** | `resetPoolForStroke()` gọi trước mỗi stroke. `generation++` khi reset. Read pattern đúng: luôn loop đến `pool.len.X`. ADV-08 (dirty pool) pass. SVG output: không có `NaN`, không có `Infinity`. |
| **2** | Hầu hết đúng, 1 path có thể đọc dirty data. |
| **0** | Không reset pool — data từ stroke cũ ảnh hưởng stroke mới. | **Reject** |

---

## IV. TEST QUALITY — 15 điểm

> **Triết lý:** Test xấu còn tệ hơn không có test — nó tạo cảm giác an toàn giả.

### IV.A — Coverage & Completeness (5 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **5** | ≥ 40 TC (18 chuẩn + 12 Sub-5.3 + 10 Adversarial). Mỗi public function có ít nhất 2 TC (happy path + error path). Logic phức tạp (Thomas, Newton, bilinear wrap) có TC riêng biệt. Tất cả 4 levels fail-safe đều được test. |
| **4** | 30-39 TC, coverage đủ về logic chính. |
| **2** | < 20 TC, chỉ test happy path. |
| **0** | < 10 TC hoặc TC không verify được gì có nghĩa. |

### IV.B — Adversarial Cases (5 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **5** | Đủ 10 ADV cases (ADV-01 đến ADV-10). Đặc biệt: ADV-09 (4K × 1000 strokes) được đánh dấu CI/CD regression. ADV-10 (concurrent workers) pass với deterministic output. ADV-06 và ADV-07 verify numerical stability guards. |
| **3** | 6-9 ADV cases. Thiếu ADV-09 hoặc ADV-10. |
| **1** | 1-5 ADV cases — chủ yếu chỉ test happy path bất thường. |
| **0** | Không có adversarial case nào. |

### IV.C — Test Quality & Clarity (5 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **5** | Đọc test hiểu được ý định ngay (không cần đọc implementation). Assertion message rõ ràng: `"centroid x should shift right due to heavier right neighbor"`. Không có test verify sai thứ vẫn tính là đúng (false positive). TC17 exact: `T(0.025) = 0.75` chính xác đến `1e-6`. TC13 wrap-around: result phải `near 0 or π`, không phải `π/2`. Benchmark entry point chạy được ngay bằng `node <file>.ts`. |
| **3** | Test rõ ràng nhưng assertion message thiếu context. 1-2 test có thể false positive. |
| **1** | Test pass nhưng không verify đúng thứ. Ví dụ: check `result !== undefined` thay vì check giá trị cụ thể. |
| **0** | Test không verify gì có nghĩa — chỉ check `!isNaN()` cho mọi thứ. |

---

## V. PERFORMANCE — 20 điểm

> **Triết lý:** Ở DeltaEngine, performance không phải tối ưu hóa — đó là correctness. Vượt 80MB = sai. Chậm hơn 50 MPixel/s = sai.

### V.A — Memory Budget (6 điểm)

| Điểm | Tiêu chí | Hard limit |
|------|---------|-----------|
| **6** | RAM tổng tại 4K < 80MB (đo bằng `heapUsed`). `MAX_STROKE_PTS = 2048` (không phải 4096). Pool Sub-5.3 < 0.25MB. Memory budget table trong header đúng. Border-skip 4px được implement. ADV-09 stable < 80MB sau 1000 strokes. | **< 80MB = PASS. ≥ 80MB = 0 điểm** |
| **4** | 80-85MB — vượt nhưng ít, có lộ trình fix rõ. | |
| **2** | 85-100MB — cần refactor đáng kể. | |
| **0** | > 100MB hoặc không có budget table trong header. | **Reject** |

### V.B — Throughput & Latency (6 điểm)

| Điểm | Đo thực tế | Ghi chú |
|------|-----------|---------|
| **6** | M03 > 50 MPixel/s. M05 > 50 MPixel/s. Sub-5.3 > 50 MPixel/s. Toàn pipeline 4K < 100ms. Benchmark median của 100 iterations. | Đo trên cold cache để worst case |
| **4** | 2/3 phase đạt, 1 phase 40-50 MPixel/s (acceptable với note). | |
| **2** | Throughput 20-40 MPixel/s — cần tối ưu. | |
| **0** | < 20 MPixel/s hoặc không có benchmark. | |

### V.C — Hot-path Optimization (5 điểm)

| Điểm | Tiêu chí | Verify |
|------|---------|--------|
| **5** | Không có `new TypedArray` trong hot-path. Không có `Math.pow`. CORE zone zero branches. Unroll ×4 trong innermost. Row precompute `yN = Math.max(0, y-1) * w` ngoài x-loop. Sliding window SAT (2 reads/px). Tile cache trước bilinear sampling. `fastAtan2Poly` thay `Math.atan2` trong hot-path. | Grep + code read |
| **4** | 6/8 techniques đúng. |  |
| **2** | 3-5 techniques, còn nhiều cơ hội optimization bị bỏ lỡ. | |
| **0** | Không có optimization kỹ thuật nào — code giống naive implementation. | |

### V.D — Parallelization Readiness (3 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **3** | `SharedArrayBuffer` cho read-only data. Per-worker pool (không share). `Transferable` cho output. ADV-10 pass. Hoặc có documented plan rõ ràng với đủ chi tiết technical. |
| **2** | Architecture ready (no shared mutable state) nhưng chưa implement workers. |
| **1** | Single-thread nhưng code sẽ khó parallelize (global state, shared mutation). |
| **0** | Global mutable state — không thể parallelize. |

---

## VI. SECURITY & ROBUSTNESS — 10 điểm

> **Triết lý:** DeltaEngine xử lý image data từ user. Data không tin tưởng = mọi thứ.

### VI.A — Input Validation (4 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **4** | `isFinite()` tại entry của mọi public function. Size validation (`width > 0`, `height > 0`). Array size mismatch detection với message rõ ràng. Không có array out-of-bounds có thể xảy ra với valid (nhưng extreme) input. |
| **3** | Validation đủ nhưng thiếu 1 case (ví dụ: không check size mismatch). |
| **1** | Chỉ check `null/undefined` — không check giá trị. |
| **0** | Không có validation. Crash với bất kỳ input ngoài happy path. |

### VI.B — Data Immutability (3 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **3** | `Nexus03PackageImmutable` với branded type. `Object.freeze()`. `ReadonlyProxy` trong DEBUG mode. Nexus03Package không bị modify bởi bất kỳ code nào sau M03. |
| **2** | `Object.freeze()` được dùng nhưng không có branded type protection. |
| **1** | Comment nói "không được sửa" nhưng không có cơ chế enforce. |
| **0** | Package có thể bị modify bất kỳ lúc nào. |

### VI.C — No Silent Failure (3 điểm)

| Điểm | Tiêu chí |
|------|---------|
| **3** | Mọi error path đều có: log vào telemetry, fallback rõ ràng, và return giá trị hợp lệ (không return `undefined` hay `null`). `assertFinite()` được dùng nhất quán. Thomas EPS clamp log vào `telemetry.thomasClamps`. Newton break log vào `telemetry.newtonBreaks`. |
| **2** | Hầu hết error có log, 1-2 path có silent fail. |
| **0** | Silent fail — lỗi bị nuốt, không có trace. |

---

## 📊 BẢNG ĐIỂM TỔNG HỢP

```
Reviewer: _______________________  Ngày: __________

┌─────────────────────────────────┬───────┬───────┐
│ Nhóm                            │ Max   │ Đạt   │
├─────────────────────────────────┼───────┼───────┤
│ I.   Design & Architecture      │  20   │       │
│  ├── I.A  Single Source of Truth│   6   │       │
│  ├── I.B  Module Placement      │   5   │       │
│  ├── I.C  Design Patterns       │   5   │       │
│  └── I.D  No Over-engineering   │   4   │       │
├─────────────────────────────────┼───────┼───────┤
│ II.  Readability & Maintain.    │  15   │       │
│  ├── II.A Naming & Intent       │   4   │       │
│  ├── II.B Comment & Docs        │   4   │       │
│  ├── II.C Error Messages        │   4   │       │
│  └── II.D Code Complexity       │   3   │       │
├─────────────────────────────────┼───────┼───────┤
│ III. Functionality & Correct.   │  20   │       │
│  ├── III.A Spec Compliance      │   5   │       │
│  ├── III.B Numerical Correct.   │   6   │       │
│  ├── III.C Fail-Safe 4 Levels   │   6   │       │
│  └── III.D Data Integrity       │   3   │       │
├─────────────────────────────────┼───────┼───────┤
│ IV.  Test Quality               │  15   │       │
│  ├── IV.A  Coverage & Complete. │   5   │       │
│  ├── IV.B  Adversarial Cases    │   5   │       │
│  └── IV.C  Test Clarity         │   5   │       │
├─────────────────────────────────┼───────┼───────┤
│ V.   Performance                │  20   │       │
│  ├── V.A   Memory Budget        │   6   │       │
│  ├── V.B   Throughput/Latency   │   6   │       │
│  ├── V.C   Hot-path Optim.      │   5   │       │
│  └── V.D   Parallelization      │   3   │       │
├─────────────────────────────────┼───────┼───────┤
│ VI.  Security & Robustness      │  10   │       │
│  ├── VI.A  Input Validation     │   4   │       │
│  ├── VI.B  Data Immutability    │   3   │       │
│  └── VI.C  No Silent Failure    │   3   │       │
├─────────────────────────────────┼───────┼───────┤
│ TỔNG                            │ 100   │       │
└─────────────────────────────────┴───────┴───────┘
```

---

## 🚦 THANG XẾP LOẠI

| Điểm | Xếp loại | Ý nghĩa | Hành động |
|------|---------|---------|----------|
| **95–100** | 🏆 **World-Class** | Đây là chuẩn tốt nhất có thể. | Merge + document làm chuẩn tham chiếu |
| **85–94** | ✅ **Production-Grade** | Đạt chuẩn production thực tế. | Merge sau khi fix minor issues |
| **70–84** | ⚠️ **Acceptable** | Tốt nhưng còn cải thiện được. | Merge với tech-debt ticket rõ ràng |
| **55–69** | 🔶 **Needs Work** | Không đủ chất lượng để deploy. | Reject + review lại sau 1 iteration |
| **< 55** | ❌ **Reject** | Không đạt yêu cầu cơ bản. | Reject + pair programming session |

> **Trường hợp REJECT ngay lập tức (dù điểm cao):**  
> ① RAM ≥ 80MB tại 4K  
> ② Bất kỳ NaN nào trong output  
> ③ Không có fail-safe — hệ thống crash với adversarial input  
> ④ `orientMap`/`coherenceMap` bị tính lại trong M05/M06  

---

## 💬 CHUẨN MỰC COMMENT KHI REVIEW

> Dựa trên Google Code Review Standards: comments phải xây dựng, không phán xét.

### 4 loại comment — dùng đúng loại đúng lúc

**🔴 BLOCKER** — Phải fix trước khi merge:
```
[BLOCKER] RAM usage tại 4K đo được 83.2MB, vượt hard limit 80MB.
Fix: Giảm MAX_STROKE_PTS từ 4096 → 2048. Pool.pts sẽ giảm 32KB.
Tham chiếu: DELTAENGINE_IMPL_GUIDE.md §Memory Budget.
```

**🟡 IMPORTANT** — Nên fix trong PR này:
```
[IMPORTANT] hermiteInterpolate tại line 247 hardcode L = 50.
Vấn đề: L phải scale theo dist(p0,p1) — L = 0.4 × dist.
Nếu không, stroke ngắn sẽ bị overshoot tangent.
TC: BONUS05 verify điều này.
```

**🔵 SUGGESTION** — Optional, có thể làm sau:
```
[SUGGESTION] EPS_CURVATURE có thể được expose ra config thay vì hardcode.
Lợi ích: dễ tune khi test với skeleton noise khác nhau.
Không block PR này — có thể làm trong iteration sau.
```

**✅ APPRECIATION** — Ghi nhận điểm tốt (quan trọng như criticism):
```
[✅] Row precompute pattern tại line 89 rất clean.
yN = Math.max(0, y-1) * w ngoài x-loop — đúng chuẩn V3.
Tiết kiệm ~524K multiplications ở 512×512.
```

### Công thức comment hiệu quả

```
[Loại] Mô tả vấn đề cụ thể (WHAT)
       Giải thích tại sao nó quan trọng (WHY)
       Đề xuất cách fix hoặc hướng đi (HOW)
       [Optional] Tham chiếu tài liệu hoặc TC (WHERE)
```

---

## ⏱️ CHUẨN MỰC VỀ QUY TRÌNH

> Dựa trên bài viết: "Thường thì 1 ngày là thời gian tối đa cần có để review."

### Timeline

| Loại PR | Thời gian tối đa | Ghi chú |
|---------|----------------|---------|
| Small (< 100 LOC) | 4 giờ | Ưu tiên high — unblock người khác |
| Medium (100-500 LOC) | 1 ngày | Standard DeltaEngine PR |
| Large (> 500 LOC) | Nên tách nhỏ | Request tách trước khi review |
| Hotfix | 2 giờ | Emergency track |

### Quy trình 3 bước (từ bài viết, áp dụng cho DeltaEngine)

```
BƯỚC 1: Nhìn tổng quan (5-10 phút)
  → Đọc PR description + spec link
  → Verify scope đúng — không scope creep
  → Check memory budget table trong header ngay
  → Nếu spec sai → reject ngay, không đọc tiếp

BƯỚC 2: Review "main" files kỹ (bulk of time)
  → Ưu tiên: pipeline core, Thomas, Newton, fail-safe
  → Run tests locally: node <file>.ts
  → Đo benchmark thực tế (không tin số trong PR description)
  → Check adversarial cases quan trọng: ADV-06, ADV-07, ADV-09

BƯỚC 3: Review phần còn lại
  → Đọc test files — verify test quality
  → Check constants file — derivation comments
  → Check telemetry integration
  → Final: điền bảng điểm, viết summary comment
```

### Một session review không quá 60 phút
Nếu PR quá lớn → request tách nhỏ là quyết định đúng, không phải yếu đuối.

---

## 🎯 MỤC TIÊU THỰC TẾ — LỘ TRÌNH ĐẠT 100 ĐIỂM

| Iteration | Mục tiêu điểm | Focus |
|-----------|--------------|-------|
| Sprint 1 (MVP) | 55-65 | Correctness + Basic Tests. Tất cả TC chuẩn pass. |
| Sprint 2 | 70-80 | Performance targets. Memory budget đúng. ADV cases. |
| Sprint 3 | 85-90 | Documentation đầy đủ. Parallelization. Telemetry. |
| Sprint 4 | 95-100 | Edge cases. Adversarial hardening. Code review chính mình. |

> **Insight quan trọng:** Nhảy từ 85 lên 100 khó hơn nhiều so với nhảy từ 0 lên 85.  
> Sự khác biệt giữa 85 và 100 thường nằm ở **độ nhất quán** — không phải thêm tính năng mới,  
> mà là mọi thứ hiện có đều được làm đúng, ở mọi nơi, trong mọi trường hợp.

---

## 📌 QUICK REFERENCE — 10 CÂU HỎI REVIEWER NÊN HỎI NGAY

```
1. Memory budget table trong header: tổng bao nhiêu MB?
2. Chạy test suite: bao nhiêu TC pass / fail?
3. Benchmark 512×512: bao nhiêu MPixel/s?
4. grep "Math.pow" src/ → bao nhiêu kết quả? (mục tiêu: 0)
5. grep "new Float32Array" hot-path → bao nhiêu kết quả? (mục tiêu: 0)
6. orientMap có bị tính lại trong M05/M06 không?
7. resetPoolForStroke() có được gọi trước mỗi stroke không?
8. Fail-safe có đủ 4 levels không? Level 4 (polyline) luôn return valid không?
9. ADV-09 (4K × 1000 strokes) có trong CI/CD không?
10. Khi fallback xảy ra, có log vào telemetry không?
```

---

*DeltaEngine V∞ · Code Review Rubric · Trí Tâm 17 · Claude Sonnet 4.6 · v3 FINAL*
