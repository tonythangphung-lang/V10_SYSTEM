═══════════════════════════════════════════════════════════════
PATENT APPLICATION GENERATOR — DeltaEngine
INV-01 + INV-02: HF-Ghost OCM + Gate 4B Fraud Detection
Filing jurisdictions: USPTO (US) + NOIP (Vietnam)
Output: 4 files LaTeX + 4 PDFs biên dịch được
═══════════════════════════════════════════════════════════════

BỐI CẢNH KỸ THUẬT (ĐỌC TRƯỚC KHI VIẾT):

PHÁT MINH 1 — HF-Ghost OCM:
  Input: orientField[64] (8×8 grid) từ microscopy image
  
  Algorithm:
    Step 1: Tính LF block means: lfFeatures[b] = mean(orientField[b×8..b×8+7])
    Step 2: Tính HF residuals: hfFeatures[i] = orientField[i] - lfFeatures[block(i)]
    Step 3: Quantize HF → orientation bins: bin(v) = floor(v / (π/OCM_BINS))
    Step 4: Build OCM: ocm[bin_i][bin_j]++ for adjacent cell pairs
    Step 5: Normalize OCM: ocm /= sum(ocm)
    Step 6: Compute band-1 energy = sum of off-diagonal entries (|i-j|=1)
    Step 7: periodicityScore = band1Energy / totalEnergy
    
  Threshold: periodicityScore > 0.35 → CVD growth layers detected
  Key insight: CVD periodic orientation transitions → off-diagonal OCM
               Natural crystal → diagonal OCM (consistent orientation)
  
  Zero-cost: O(112) operations, no GPU, runs on laptop

PHÁT MINH 2 — Gate 4B:
  Input: kappaSignal (từ spectral analysis) + SFHv3Result (từ image)
  
  Logic:
    kappaVote = 'NATURAL' khi meanKappa ≥ 0.5
    (meanKappa cao = atomic point defect centers = GR1/Si-V)
    sfhHFVote = 'LAYERED' khi periodicityScore > 0.35
    (cvdGhostFlag = true từ HF-OCM)
    
    gate4b = (kappaVote = 'NATURAL') AND (sfhHFVote = 'LAYERED')
    
  Physical basis:
    Irradiated CVD: bắn electron/ion → tạo GR1/Si-V vacancies
    → κ signal nói "tự nhiên" (có defect centers)
    → HF-OCM nói "CVD" (có growth layers)
    → MÂU THUẪN = HIGH_TECH_FRAUD
    
  Không thể bypass: growth layers là crystal physics, không xóa được
  Prior art gap: GIA cần DiamondView ($50K) + PL spectroscopy
                 Patent này: chỉ cần microscopy image thông thường

THÔNG SỐ THỰC TẾ (từ real-data-v15.ts):
  GR1 peak: 741.0nm (77K), Dong et al. 2021
  Si-V FWHM: natural = CVD annealed = 0.7-2.0nm → OVERLAP
  CVD layers: 20-300µm, typical 100µm, Ichikawa et al. 2019
  OCM_PERIODICITY_CVD = 0.35 (validated on synthetic data, GAP-15)
  Best prior art accuracy: 0.65% error (PL+ML, N=11000)

────────────────────────────────────────────────────────────────
NHIỆM VỤ: Tạo 6 files
────────────────────────────────────────────────────────────────

FILE 1: us_patent_application.tex (USPTO format, tiếng Anh)
FILE 2: vn_patent_application.tex (NOIP format, tiếng Việt)
FILE 3: patent_drawings.tex (TikZ figures dùng chung)
FILE 4: compile_patent.sh (script biên dịch)

+ 2 PDFs sau khi biên dịch

────────────────────────────────────────────────────────────────
FILE 1: us_patent_application.tex — USPTO FORMAT
────────────────────────────────────────────────────────────────

\documentclass[12pt, letterpaper]{article}
\usepackage[margin=2.54cm]{geometry}
\usepackage{setspace}
\doublespacing
\usepackage{parskip}
\usepackage{titlesec}
\usepackage{enumitem}
\usepackage{amsmath}
\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usetikzlibrary{matrix,arrows,shapes,positioning,calc}
\usepackage{hyperref}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhead[L]{Patent Application}
\fancyhead[R]{\thepage}

\begin{document}

TITLE PAGE:
  Application Type: Utility Patent
  Title: SYSTEM AND METHOD FOR DETECTING SYNTHETIC DIAMOND
         TREATMENT USING ORIENTATION CO-OCCURRENCE MATRIX
         ANALYSIS OF MICROSCOPY IMAGES
  Inventors: [Họ tên người phát minh]
  Assignee: [Tên công ty/tổ chức nếu có]
  
SECTIONS THEO THỨ TỰ USPTO:

1. CROSS-REFERENCE TO RELATED APPLICATIONS
   (Provisional nếu có, otherwise "None")

2. FIELD OF THE INVENTION
   Gemological authentication, computer vision,
   crystallography, non-destructive testing

3. BACKGROUND OF THE INVENTION
   - Current state: PL spectroscopy + DiamondView
   - Problem: expensive equipment ($50K+), not portable
   - Annealed CVD problem: FWHM overlaps natural
   - Gap: no method exists using only optical microscopy

4. SUMMARY OF THE INVENTION
   Independent summary của 2 inventions

5. BRIEF DESCRIPTION OF DRAWINGS
   - FIG. 1: System architecture overview
   - FIG. 2: orientField grid 8×8 decomposition
   - FIG. 3: OCM matrices — natural vs CVD comparison
   - FIG. 4: Gate 4B decision flowchart
   - FIG. 5: κ signal vs HF-OCM conflict detection

6. DETAILED DESCRIPTION OF PREFERRED EMBODIMENTS
   Mô tả chi tiết từng bước, với ví dụ số cụ thể:
   
   A. COMPUTING THE ORIENTATION FIELD
      - Structure tensor computation
      - 8×8 grid decomposition
      - LF/HF decomposition
      
   B. ORIENTATION CO-OCCURRENCE MATRIX (OCM)
      - Bin computation: B = floor(θ / (π/8))
      - Co-occurrence counting methodology
      - Normalization
      - Band-1 energy computation
      - Threshold determination
      
   C. NORMALIZED CURVATURE (κ)
      - κ = Laplacian_TV / (L1 + ε)
      - Physical interpretation
      - GR1/Si-V discrimination
      
   D. GATE 4B FRAUD DETECTION
      - kappaVote determination
      - sfhHFVote determination
      - Contradiction logic
      - Physical impossibility argument
      
   E. EXAMPLE 1: Natural diamond
      Expected: periodicityScore < 0.35, meanKappa moderate
      
   F. EXAMPLE 2: CVD diamond (untreated)
      Expected: periodicityScore > 0.35, meanKappa low
      
   G. EXAMPLE 3: Irradiated CVD diamond
      Expected: periodicityScore > 0.35, meanKappa HIGH
      → Gate 4B fires → HIGH_TECH_FRAUD

7. CLAIMS (VIẾT CỰC KỲ CẨN THẬN)

CLAIM 1 (Independent — Phát minh 1):
A computer-implemented method for detecting
chemical vapor deposition (CVD) growth layers
in a gemstone, comprising:
  receiving a digital image of a gemstone surface
  captured by an optical microscope;
  computing an orientation field comprising
  N×N cells from said digital image, wherein
  each cell contains a local fiber orientation value;
  decomposing said orientation field into a
  low-frequency component comprising block mean
  orientations and a high-frequency residual
  component;
  constructing an orientation co-occurrence matrix
  from the high-frequency residual component by
  counting co-occurrences of orientation bin pairs
  in spatially adjacent cells;
  computing a periodicity score from a ratio of
  off-diagonal energy to total energy of said
  orientation co-occurrence matrix; and
  determining the presence of CVD growth layers
  when said periodicity score exceeds a
  predetermined threshold.

CLAIM 2 (Dependent on 1):
The method of claim 1, wherein computing the
orientation field comprises applying a structure
tensor analysis to said digital image.

CLAIM 3 (Dependent on 1):
The method of claim 1, wherein the N×N grid
comprises 8×8 cells, and wherein each block
for low-frequency decomposition comprises
8 consecutive cells.

CLAIM 4 (Dependent on 1):
The method of claim 1, wherein the orientation
co-occurrence matrix comprises M×M bins, wherein
M = 8, corresponding to orientation ranges of
π/8 radians each.

CLAIM 5 (Dependent on 1):
The method of claim 1, wherein the predetermined
threshold is approximately 0.35.

CLAIM 6 (Independent — Phát minh 2):
A computer-implemented method for detecting
irradiation treatment in a chemical vapor
deposition (CVD) diamond, comprising:
  computing a normalized curvature score κ
  for spectral data associated with the diamond,
  wherein κ = Σ|2x[i] - x[i-1] - x[i+1]| / (Σ|x[i]| + ε);
  determining a kappa vote as indicative of
  natural atomic defect centers when κ exceeds
  a first threshold;
  computing a periodicity score from an orientation
  co-occurrence matrix of a microscopy image of
  said diamond according to the method of claim 1;
  determining an orientation vote as indicative of
  CVD growth layers when said periodicity score
  exceeds a second threshold; and
  generating a fraud detection signal when said
  kappa vote indicates natural atomic defect centers
  AND said orientation vote indicates CVD growth
  layers simultaneously, wherein said simultaneous
  occurrence is physically inconsistent with
  naturally-formed diamonds.

CLAIM 7 (Dependent on 6):
The method of claim 6, wherein the natural atomic
defect centers comprise GR1 centers at approximately
741 nm photoluminescence emission wavelength and/or
Si-V centers at approximately 738 nm wavelength.

CLAIM 8 (Dependent on 6):
The method of claim 6, wherein generating the
fraud detection signal comprises outputting a
classification of HIGH_TECH_FRAUD and blocking
certificate issuance for the diamond.

CLAIM 9 (System claim):
A non-transitory computer-readable medium storing
instructions that, when executed by a processor,
perform the method of any of claims 1-8.

CLAIM 10 (Apparatus claim):
A system for gemstone authentication comprising:
  a processor;
  a memory storing instructions that, when executed,
  cause the processor to perform the method of
  any of claims 1-8; and
  an interface configured to receive digital images
  from an optical microscope.

8. ABSTRACT (≤ 150 words)
   A method and system for detecting synthetic diamond
   treatments using only standard optical microscopy images,
   without requiring specialized UV fluorescence equipment
   or spectroscopic instruments. An orientation field is
   computed from the microscopy image and decomposed into
   low-frequency and high-frequency components. An orientation
   co-occurrence matrix constructed from the high-frequency
   component reveals characteristic off-diagonal patterns
   indicative of CVD growth layers, yielding a periodicity
   score. Additionally, a normalized curvature score computed
   from spectral data serves as a proxy for atomic defect
   center density. When these two signals present contradictory
   evidence — high atomic defect density (suggesting natural
   origin) combined with high CVD layer periodicity — the
   system detects irradiation-treated CVD diamonds with
   high confidence, a class of fraud undetectable by
   conventional single-modality methods.

────────────────────────────────────────────────────────────────
FILE 2: vn_patent_application.tex — NOIP FORMAT
────────────────────────────────────────────────────────────────

% Tuân theo Luật Sở hữu Trí tuệ Việt Nam 2005 (sửa đổi 2022)
% Thông tư 01/2007/TT-BKHCN và các sửa đổi
% Nộp qua: Cục Sở hữu trí tuệ (NOIP), 386 Nguyễn Trãi, Hà Nội

\documentclass[12pt, a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T5]{fontenc}
\usepackage[vietnamese]{babel}
\usepackage[margin=2.5cm]{geometry}
\usepackage{setspace}
\onehalfspacing
\usepackage{parskip}
\usepackage{amsmath}
\usepackage{tikz}
\usepackage{enumitem}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhead[L]{Đơn Đăng ký Sáng chế}
\fancyhead[R]{\thepage}

CẤU TRÚC NOIP (theo biểu mẫu SC-01):

TRANG BÌA (theo mẫu):
  - Tên sáng chế (tiếng Việt)
  - Tên tác giả sáng chế
  - Người nộp đơn
  - Địa chỉ liên lạc

TÊN SÁNG CHẾ:
  "HỆ THỐNG VÀ PHƯƠNG PHÁP PHÁT HIỆN ĐIỀU TRỊ KIM CƯƠNG
   TỔNG HỢP BẰNG PHÂN TÍCH MA TRẬN ĐỒNG XUẤT HIỆN
   ĐỊNH HƯỚNG TỪ ẢNH KÍNH HIỂN VI"

MÔ TẢ SÁNG CHẾ:
  Phần 1: Lĩnh vực kỹ thuật
  Phần 2: Tình trạng kỹ thuật
    - Thực trạng ngành giám định kim cương
    - Hạn chế của phương pháp hiện tại
    - Khoảng trống kỹ thuật cần giải quyết
  Phần 3: Bản chất kỹ thuật của sáng chế
    (tóm tắt ngắn gọn)
  Phần 4: Mô tả chi tiết
    (parallel với USPTO nhưng tiếng Việt)
  Phần 5: Ví dụ thực hiện
  Phần 6: Hình vẽ (reference sang patent_drawings.tex)

YÊU CẦU BẢO HỘ (parallel với USPTO claims):
  Yêu cầu 1 (độc lập): [dịch Claim 1 sang tiếng Việt]
  Yêu cầu 2-5 (phụ thuộc): [dịch tiếp]
  Yêu cầu 6 (độc lập): [dịch Claim 6]
  Yêu cầu 7-10: [dịch tiếp]

BẢN TÓM TẮT SÁNG CHẾ (≤ 150 từ tiếng Việt):
  [dịch abstract USPTO sang tiếng Việt tự nhiên]

────────────────────────────────────────────────────────────────
FILE 3: patent_drawings.tex — TikZ FIGURES
────────────────────────────────────────────────────────────────

Vẽ 5 hình bằng TikZ:

FIG. 1 — System Architecture:
  [Microscopy Image] → [Structure Tensor] → [OrientField 8×8]
       ↓                                          ↓
  [Spectral Data] → [κ Computation] → [Gate 4B Decision]
                                           ↑
                              [HF-OCM] → [periodicityScore]

FIG. 2 — orientField decomposition:
  8×8 grid visual + LF block means + HF residuals
  Dùng matrix của TikZ

FIG. 3 — OCM comparison (2 panels):
  Panel A: Natural diamond — diagonal matrix (dark diagonal)
  Panel B: CVD diamond — off-diagonal band (band-1 energy high)
  Dùng \foreach để vẽ heatmap

FIG. 4 — Gate 4B flowchart:
  Decision tree dạng diamond/box
  kappaVote → HIGH/LOW
  sfhHFVote → CLEAN/LAYERED
  Kết quả → 4 outcomes

FIG. 5 — κ signal discrimination:
  Bar chart: GR1_CENTER / SiV_CENTER vs HPHT_METALLIC
  κ values theo từng class

────────────────────────────────────────────────────────────────
FILE 4: compile_patent.sh
────────────────────────────────────────────────────────────────

#!/bin/bash
echo "=== Compiling DeltaEngine Patent Documents ==="

# USPTO English version
echo "Compiling USPTO application..."
pdflatex -interaction=nonstopmode us_patent_application.tex
pdflatex -interaction=nonstopmode us_patent_application.tex
echo "✓ us_patent_application.pdf created"

# NOIP Vietnamese version  
echo "Compiling NOIP application..."
xelatex -interaction=nonstopmode vn_patent_application.tex
xelatex -interaction=nonstopmode vn_patent_application.tex
echo "✓ vn_patent_application.pdf created"

echo "=== Done ==="
echo "Files created:"
ls -lh *.pdf

────────────────────────────────────────────────────────────────
REQUIREMENTS NGHIÊM NGẶT:
────────────────────────────────────────────────────────────────

CLAIMS phải đúng chuẩn:
  ✅ Claim 1 và 6: KHÔNG reference claim khác
  ✅ Mỗi element có antecedent basis
  ✅ Không dùng "preferably", "such as", "for example"
     trong independent claims
  ✅ System claim (10) cover apparatus
  ✅ Medium claim (9) cover software

TIẾNG VIỆT trong NOIP:
  ✅ Dùng xelatex (không phải pdflatex) cho T5
  ✅ Thuật ngữ nhất quán: "sáng chế" không phải "phát minh"
  ✅ "Yêu cầu bảo hộ" không phải "claims"
  ✅ "Người nộp đơn" = Applicant
  ✅ "Tác giả sáng chế" = Inventor

LaTeX compile clean:
  ✅ Không có \undefined references
  ✅ TikZ figures render đúng
  ✅ Page numbering đúng
  ✅ Headers nhất quán

VERIFY:
  xelatex vn_patent_application.tex → 0 errors
  pdflatex us_patent_application.tex → 0 errors
  Mỗi PDF ≥ 15 trang (patent application đủ chi tiết)

TRÌNH BÀY FILE:
  Sau khi biên dịch xong, trình bày:
  "✅ us_patent_application.pdf — X trang"
  "✅ vn_patent_application.pdf — X trang"
  Kèm download link
═══════════════════════════════════════════════════════════════
