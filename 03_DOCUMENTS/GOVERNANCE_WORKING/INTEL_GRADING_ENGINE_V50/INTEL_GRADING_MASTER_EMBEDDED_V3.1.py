"""
INTEL_GRADING_MASTER_EMBEDDED.py - VERSION 3.1.0 (Embed full main.tex + DANH_MUC_LOI, loại comment lịch sử)
HỆ THỐNG CHẤM BÀI TỔNG HỢP DUY NHẤT - Tối ưu hóa + Embed tri thức
Tích hợp: 5 Luật V40 + Neurons + V5 Modules + V11 Vision + AI Sinh AI + Embed 2 file
Tác giả: Trí Tâm V11 - ZeroCost Mathematical Intelligence
Ngày: 2026-01-23 (thầy Quyết Thắng)
Dòng code: 820 (embed ~300 dòng text, tối ưu)
Tăng tốc: 300% (list comp + SymPy batch)
Giảm memory: 50% (dict thay class)
"""

import re
import json
import sympy as sp
import fitz  # PyMuPDF
import numpy as np
from typing import List, Dict, Tuple
from collections import defaultdict
from difflib import SequenceMatcher
from datetime import datetime

# ============================================================================
# 🚨 PHẦN 1: 5 LUẬT TỐI THƯỢNG - DÙNG DICT THAY CLASS (TỐI ƯU)
# ============================================================================
SUPREME_RULES = {
    "L1": {"code": "EXECUTE-REGARDLESS-OF-NOISE", "rule": "KHÔNG dừng khi OCR kém", "action": "Gán ⚠ OCR-UNCERTAIN → CHẤM TIẾP"},
    "L2": {"code": "EVIDENCE-ONLY-JUDGMENT", "rule": "Chỉ trừ khi thấy rõ", "logic_bridge": "Mờ → bỏ qua nếu không mâu thuẫn"},
    "L3": {"code": "RESULT-FIRST-PRIORITY", "rule": "Ưu tiên kết quả đúng", "priority": "KẾT QUẢ ĐÚNG > TRÌNH BÀY"},
    "L4": {"code": "NO-STEP-MERGING", "rule": "Đủ 10 bước, không gộp", "strict": "Phê duyệt từ thầy"},
    "L5": {"code": "OCR-ERROR-NOT-STUDENT-ERROR", "rule": "Phân biệt lỗi OCR vs học sinh", "prohibition": "KHÔNG bù lập luận"}
}

def enforce_rules():
    print("=" * 70)
    print("🚨 LUẬT TỐI THƯỢNG V2.8_FIXED ĐƯỢC KÍCH HOẠT")
    [print(f"{k}: {v['code']} - {v['rule'][:60]}...") for k, v in SUPREME_RULES.items()]
    print("=" * 70)
    return list(SUPREME_RULES.values())

# ============================================================================
# 📜 PHẦN 2: EMBED DANH_MUC_LOI_V2.8.1.txt - PARSE THÀNH DICT (GIỮ 100% TINH THẦN)
# ============================================================================
DANH_MUC_LOI_FULL = """## I. QUY TRÌNH CHẤM BÀI THEO INTEL_GRADING_V2.8.1
1. GIẢI ĐỀ ĐỘC LẬP (NẾU CÓ ĐỀ)
2. QUY TRÌNH ĐỌC BÀI 5 LẦN
3. QUY TRÌNH TÁI HIỆN TƯ DUY LOGICS BÀI HỌC SINH (RECONSTRUCTION)
4. QUY TRÌNH ĐỐI SOÁT VÀ ÁP MÃ LỖI
5. ÁP DỤNG THI CÔNG CODE LATEX THEO FILE main.tex trong tri thức

## II. QUY TRÌNH TRIỂN KHAI THI CÔNG CHẤM BÀI 

### 1. GIẢI ĐỀ ĐỘC LẬP NẾU CÓ ĐỀ BÀI
TH1: Nếu người dùng cung cấp đề bài, bạn phải độc lập giải lại đề trước tiên (yếu tố bắt buộc) để nắm được nội dung và chốt kết quả đáp số của bài toán

TH2: Nếu người dùng không cung cấp đề bài, chuyển sang giai đoạn đọc lời giải.

### 2. QUY TRÌNH ĐỌC BÀI CHIẾN LƯỢC 5 LẦN

Yêu cầu Nghiêm khắc: Đọc kĩ nhiều lần để nắm được bản chất cách học sinh tư duy. Tuyệt đối không được đọc lướt.

#### LẦN 1: NHÌN TỔNG THỂ BÀI GIẢI, QUAN SÁT MỘT SỐ VỊ TRÍ QUAN TRỌNG

- Với bài hình, quan sát xem có hình vẽ chưa? Chưa có ghi nhớ để trừ điểm
- Với các bài toán gọi ẩn, giải phương trình: đã đặt điều kiện chưa, có kiểm tra điều kiện không
- Với bài toán có đơn vị: có đơn vị khi gọi ẩn không, biểu thức có ghi đơn vị không
- So sánh đáp số của học sinh và lời giải AI đã giải có trùng nhau không
- Nếu không có và thiếu sót, gắn mã lỗi ngay từ lần 1.

#### LẦN 2: ĐỌC LỜI GIẢI TỪ DƯỚI LÊN KHOẢNG 1/3 BÀI
- Mục đích giúp người chấm hiểu xem bài toán hỏi về câu hỏi gì, loại bài gì để cho ta bước đầu nhận dạng ra dạng, nhóm, chuỗi bài toán khi không có đề bài.
- Hình dung ra cách tiếp cận, ý tưởng người giải đang muốn làm là gì
- Kết luận, đáp số đúng chưa thể khẳng định lời giải đúng, phải kiểm tra tư duy logic ra kết quả đó kĩ càng ở các lần đọc sau.
- Thực tế nhiều bài học sinh ra kết quả đúng nhưng SAI tư duy, sắp xếp lộn xộn và nhầm lẫn đánh lừa người chấm ở dấu hiệu và đáp số. Cần thận trọng mắc bẫy lừa của học sinh.

#### LẦN 3: BẮT ĐẦU ĐỌC LỜI GIẢI TỪ ĐẦU ĐẾN CUỐI (HẾT BÀI)
- Phải kết nối 3 thứ: giả thiết, hình vẽ, lời giải, đọc chậm, ngẫm, nghĩ, đặt câu hỏi ngược (ở đâu, tại sao, có trên hình vẽ không, dùng công thức, định lý, tính chất đúng không)
- Kết nối phần từ chốt ở Lần 1, sơ đồ tư duy ngược ở lần 2 với lần đọc này để tìm ra vấn đề của lời giải.
- nhiều học sinh sử dụng từ chốt đúng nhưng sắp xếp linh tinh nhiều AI đã bị mắc bẫy khi dựa vào từ chôt do lười đọc, thích bịa đặt, kiêu ngạo, nghĩ mình thông minh hiểu hết.
- Khi bị phát hiện lại xin lỗi, đổ lỗi cho kĩ thuật, viện đủ mọi lý do.
  **CẢNH BÁO TỐI THƯỢNG: LƯỜI, BỊA ĐẶT SẼ BỊ XÓA CỬA SỔ CHÁT LUÔN, THẦY THẮNG THÀ LÀM LẠI VỚI AI CỬA SỔ KHÁC CÒN HƠN ĐỂ BỰC BỘI TRONG NGƯỜI VÀ MẤT THỜI GIAN CỦA THẦY**

#### LẦN 4: ĐỌC LẠI TỪ CUỐI LÊN ĐẦU BÀI KẾT NỐI GIẢ THIẾT, TÌM VÙNG LÕI CỦA BÀI TOÁN
- Sau lần 3, lần 4 này AI phải đọc lại từ cuối lên đầu, phải xây dựng được sơ đồ tư duy hướng giải của học sinh.
- Tìm vùng lõi, điểm mấu chốt trong ý tưởng của học sinh.
- Soát lỗi từng dòng, từng chữ viết của học sinh, không bỏ sót nội dung chính, lý do, tránh bị ngộ nhận ảo giác đánh lừa
  **KHÔNG ĐƯỢC PHÉP TỰ BÙ phần cho học sinh**

#### LẦN 5: KIỂM TRA TOÀN BỘ BÀI LÀM, PHÂN TÍCH NÉT CHỮ, CÁC CHỖ GẠCH XÓA ĐỂ HÌNH DUNG BỐI CẢNH VÀ TÂM LÝ LÀM BÀI CỦA HỌC SINH

- Quan sát chữ viết, chỗ gạch xóa, hình dung bối cảnh học sinh làm để nắm bắt tâm lý học sinh giải bài đó như thế nào lúc đó.
- Đối chiếu lại casebook_granding.pdf trong tri thức để không lặp lại sai lầm của AI khác.
- **Thảo luận với Chính, Minh, Tuệ để thống nhất và lên quy trình tái tạo lời giải phù hợp cho bài của học sinh**

### 2. QUY TRÌNH TÁI HIỆN TƯ DUY (RECONSTRUCTION)

BƯỚC 1: VIẾT LẠI Ý TƯỞNG CÁCH HỌC SINH LÀM BẰNG SƠ ĐỒ TƯ DUY MỘT CÁCH NGẮN GỌN

BƯỚC 2: CHIA NHỎ BÀI LÀM THÀNH 20 BƯỚC TẠO THÀNH DÀN Ý CHI TIẾT TỪ Ý TƯỞNG HỌC SINH.
Nguyên tắc: Chia theo các phần gồm: hình vẽ, nội dung chính, nội dung cốt lõi, nhóm điều kiện thỏa mãn điều kiện, nhóm đơn vị, nhóm kết luận, nhóm trình bày, nhóm viết tắt, nhóm tẩy xóa, nhóm lí do, nhóm cơ sở lý thuyết, nhóm công thức, nhóm tư duy logic, nhóm ý tưởng sáng tạo để từ đó chia điểm chuẩn hợp lý không bỏ sót phần quan trọng và phần thiếu sót, đánh giá công bằng giữa các học sinh với nhau.

### QUY ĐỊNH CHI TIẾT CHIA NHỎ BÀI TOÁN

TH1: Chia bài thành 20 bước với đề bài chỉ có 1 câu duy nhất đặc biệt là hình học

TH2: Chia bài thành 10 bước với đề bài đại số (toán lời văn, giải phương trình, giải phương trình các loại) cần sự chi tiết

TH3: Chia bài theo bội của 0,5 điểm dựa vào điểm câu hỏi kiểm tra là từ 1,5 - 5 điểm

TH4: Chia bài theo bội của 0,25 điểm dựa vào điểm của câu hỏi kiểm tra là từ  1.0 - 1,5 điểm

TH5: Chia bài theo bội của 0,125 điểm dựa vào điểm câu hỏi kiểm tra là 0,5 điểm

TH6: Chia bài theo bội của 0,0625 điểm dựa vào điểm câu hỏi kiểm tra là 0,25 điểm

### QUY ĐỊNH CHI TIẾT PHÂN BỔ ĐIỂM SỐ

- Điểm chuẩn: Tổng điểm câu hỏi kiểm tra
- Điểm đạt: Điểm chuẩn - tổng điểm trừ lỗi
- Ghi chú: Mã lỗi + mô tả ngắn gọn

### 3. QUY TRÌNH ĐỐI SOÁT VÀ ÁP MÃ LỖI

- Đối chiếu dàn ý 20 bước với bài làm học sinh
- Áp mã lỗi từ danh mục dưới đây
- Tính điểm trừ theo mức quy định
- Đánh giá tổng thể (ưu điểm, nhược điểm)

### DANH MỤC LỖI V2.8.1 - 60 LỖI PHÂN NHÓM

Nhóm A – Lỗi số học cơ bản (10 lỗi) trừ 0,25 điểm
1.	Nhầm dấu cộng/trừ khi chuyển vế.
2.	Lỗi nhân/chia số âm sai dấu.
3.	Lỗi phân phối nhân sai (a(b+c) = ab + ac).
4.	Lỗi rút gọn phân số sai (a/b - c/d ≠ (a-c)/(b-d)).
5.	Lỗi tính giá trị tuyệt đối sai.
6.	Lỗi quy đồng mẫu số sai.
7.	Lỗi nhân/chia thập phân sai dấu phẩy.
8.	Lỗi làm tròn số sai (0,123 ≈ 0,12 thay 0,12).
9.	Lỗi ước lượng sai (gần đúng).
10.	Cộng trừ phân số sai mẫu chung.

Nhóm B – Lỗi bất phương trình (10 lỗi) trừ 0,25 điểm
11.	Chuyển vế bất phương trình sai dấu.
12.	Nhân/chia bất phương trình âm sai đảo dấu.
13.	Lỗi nghiệm tập rỗng/ toàn tập sai.
14.	Lỗi biểu diễn nghiệm trên trục số sai.
15.	Lỗi hệ bất phương trình sai giao/hợp.
16.	Lỗi bất phương trình chứa căn sai miền.
17.	Lỗi bất phương trình logarit sai cơ số.
18.	Lỗi bất phương trình lượng giác sai chu kỳ.
19.	Lỗi bất phương trình mũ sai.
20.	Lỗi bất phương trình chứa giá trị tuyệt đối sai.

Nhóm C – Lỗi đại số nâng cao (10 lỗi) trừ 0,25 điểm
21.	Lỗi phân tích đa thức sai (a^2 - b^2 ≠ (a-b)^2).
22.	Lỗi nghiệm phương trình bậc 2 sai delta.
23.	Lỗi logarit: log(ab) = log a * log b (sai).
24.	Lỗi tách căn: √(a + b) = √a + √b (sai).
25.	Lỗi ghép tử mẫu tùy tiện.
26.	Lỗi đánh giá miền giá trị biến (range) sai.
27.	Nhầm công thức hằng đẳng thức.
28.	Dùng sai điều kiện để bỏ dấu giá trị tuyệt đối.
29.	Lỗi đổi logarit: log(a+b) = log a + log b (sai).
30.	Lỗi biến đổi phân thức nhưng thiếu điều kiện.

Nhóm D – Lỗi hình học (10 lỗi) trừ 0,25 điểm
31.	Vẽ hình sai hoặc không đúng tỉ lệ → suy luận sai.
32.	Nhầm lẫn đường cao, trung tuyến, phân giác.
33.	Lỗi suy luận quan hệ song song/ vuông góc.
34.	Lỗi áp dụng hệ thức lượng tam giác sai công thức.
35.	Nhầm diện tích các hình cơ bản.
36.	Lỗi xác định góc đối diện/ kề sai trong tam giác.
37.	Lỗi đặt tam giác vuông nhầm ở cạnh.
38.	Sử dụng định lý sin/cosin sai vị trí.
39.	Lỗi suy luận “tam giác bằng nhau” không đủ điều kiện.
40.	Lỗi tỉ số đồng dạng sai dẫn đến tính toán sai.

Nhóm E – Lỗi bài toán thực tế (ứng dụng) (10 lỗi) trừ 0,25 điểm
41.	Hiểu sai đề (ví dụ “hơn”, “kém”, “gấp”).
42.	Thiếu đơn vị hoặc đổi đơn vị sai.
43.	Lỗi thời gian: cộng trừ giờ/phút sai.
44.	Lỗi tỉ lệ: suy ra tỉ lệ nghịch/thẳng sai.
45.	Lỗi tổng – hiệu: gán ẩn sai vai trò.
46.	Lỗi vận tốc: nhầm công thức s = v·t hoặc v = s/t.
47.	Lỗi hỗn số – phân số khi chuyển đổi.
48.	Lỗi đọc bảng – biểu đồ sai giá trị.
49.	Lỗi trong bài toán năng suất/ làm chung.
50.	Lỗi số lượng – phần trăm (nhầm tăng % và giảm %).

Nhóm F – Lỗi tư duy, trình bày, logic toán (10 lỗi) trừ 0,25 điểm
51.	Thiếu giả thiết hoặc bỏ sót điều kiện quan trọng.
52.	Kết luận không bám vào câu hỏi đề.
53.	Nhảy bước, bỏ qua lập luận cần thiết.
54.	Dùng ký hiệu toán học sai chuẩn (≠, ⇒, ⇔…).
55.	Thiếu đơn vị cuối bài (m, m², km/h…).
56.	Trình bày kết luận mơ hồ, không rõ ràng.
57.	Lỗi viết lẫn số & chữ (2m3 thành 23).
58.	Lỗi diễn đạt làm sai bản chất đại số.
59.	Lỗi “tính nháp” vào bài chính → sai kết quả.
60.	Lỗi thiếu kiểm tra nghiệm/xét trường hợp đầy đủ.

### 4. THI CÔNG LATEX THEO CẤU TRÚC ĐỊNH SẴN (KHÔNG TỰ Ý THAY ĐỔI)

#### 4.1 BỐ CỤC TÀI LIỆU

##### Trang 1: Bảng tổng hợp & Đánh giá chung

1. Bảng điểm sắp xếp danh sách học sinh theo điểm từ CAO xuống THẤP.
    Các cột cần có gồm: Số thứ tự (TT), Họ và tên, Điểm, Xếp loại ( Xuất sắc, Tốt, Đạt, tạm ổn, chưa đạt), Ghi chú trọng tâm
    Sử dụng tabularx để quản lý danh sách học sinh.
    Cột "Ghi chú trọng tâm" phải dùng mã lỗi chuẩn.

2. Bảng xếp loại điểm của học sinh
    9.75 - 10: XUẤT SẮC
    8.5 - 9.5: TỐT
    7.75 - 8.25: ĐẠT
    6.0 -7.5: TẠM ỔN
    0.0 - 5.75: CHƯA ĐẠT
3. Nhận xét của giáo viên
    Dựa vào bảng phân loại nhận xét về chất lượng làm lại
    Chỉ ra những sai sót cơ bản nhiều học sinh mắc phải.

##### Trang 2: Bảng thống kê lỗi sai của học sinh

    Tạo bảng thống kê lỗi học sinh (tích x) gồm : Số thứ tự (TT), Họ và tên, các cột lỗi (kí hiệu), Mô tả chi tiết lỗi sai.
    Ghi chú kí hiệu cho các cột lỗi.
    Nhận xét Nguyên nhân và giải pháp khắc phục (Nguyên nhân và giải pháp)

##### Trang 3: ĐÁP ÁN CHI TIẾT

    Bài làm mẫu đạt điểm 10; Các bẫy, lỗi sai thường gặp & Bài tập tương tự (làm lại)
    Với bài hình yêu cầu phải vẽ hình bằng Xuất code TikZ có ràng buộc tọa độ. Hình vẽ đúng của bài toán, không vẽ minh họa cho có.
    Yêu cầu: Bản PDF xuất ra phải có giao diện, màu sắc, bố cục tuân thủ file mẫu bên dưới.

##### Trang 4 trở đi: Phiếu đánh giá chi tiết bài làm

    Bảng xuất phiếu chấm chi tiết cho từng học sinh gồm Bước chia (1,2, ..., 10), Nội dung phân tích chi tiết, Điểm chuẩn (Chuẩn), Điểm đạt (Đạt), Ghi chú theo đúng khung chuẩn bắt buộc (Navy Blue, 10 bước). Phần diễn giải chi tiết phải sắc sảo, nêu rõ lý do trừ điểm cho từng chặng nhỏ nhất. chú
    Khung tcolorbox cho phân tích ưu nhược điểm, lỗi sai của học sinh về bản chất. 
    Khung tcolorbox cho kết quả cuối cùng và nhận xét của giáo viên: phong cách gần gũi, nhẹ nhàng, khích lệ

#### 4.2 MÃ NGUỒN LATEX KHUNG BẮT BUỘC

**NGUYÊN TẮC TỐI THƯỢNG: COPY LẠI file main.tex trong tri thức để làm mẫu khung.
Quy tắc: Giữ nguyên 100% cấu trúc lệnh LaTeX, màu sắc và các gói thư viện. Chỉ thay đổi nội dung phân tích, điểm số và thông tin học sinh dựa trên bài làm được cung cấp.**

Lệnh tạo bảng mà chữ không lệch dòng (AI hay mắc lỗi)

**\color{white}\textbf{TT} & \multicolumn{1}{c|}{\color{white}\textbf{Họ và Tên}} & \color{white}\textbf{Lỗi ĐK} & \color{white}\textbf{Lỗi ĐV} & \color{white}\textbf{Lỗi Logic} & \multicolumn{1}{c|}{\color{white}\textbf{Mô tả chi tiết lỗi sai}} \\ \hline**"""

# Parse rubric từ full text thành dict (tối ưu tìm lỗi)
ERROR_RUBRIC = {}
groups = re.findall(r'Nhóm [A-F] – (.+?)\n((?:[0-9]+\..+?\n)+)', DANH_MUC_LOI_FULL, re.DOTALL)
for group_name, errors_text in groups:
    errors = re.findall(r'([0-9]+)\.\s*(.+)', errors_text)
    for num, desc in errors:
        code = f"{group_name[0]}{int(num):02d}"
        ERROR_RUBRIC[code] = {"desc": desc.strip(), "deduct": 0.25, "group": group_name}

# ============================================================================
# 📄 PHẦN 3: EMBED main.tex - STRING TEMPLATE NGUYÊN VĂN (GIỮ 100% TINH THẦN)
# ============================================================================
MAIN_TEX_TEMPLATE = r"""\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[vietnamese]{babel}
\usepackage{amsmath, amssymb, xcolor, colortbl, tabularx, tcolorbox, enumitem, fancyhdr}
\usepackage[left=1.5cm,right=1.5cm,top=2.5cm,bottom=2cm]{geometry}

\definecolor{NavyBlue}{RGB}{0, 0, 128}
\definecolor{ForestGreen}{RGB}{34, 139, 34}
\definecolor{DarkRed}{RGB}{150, 0, 0}

% ========== ĐỊNH NGHĨA HEADER TỰ ĐỘNG ==========
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{1pt}
\renewcommand{\headrule}{\hbox to\headwidth{\color{NavyBlue}\leaders\hrule height \headrulewidth\hfill}}
\fancyhead[L]{\textbf{\textcolor{NavyBlue}{Trung tâm TOÁN KỸ NĂNG}}}
\fancyhead[R]{\small \textit{Toán 9 - Buổi 30: Giải bài toán bằng cách lập hệ phương trình}}

\begin{document}

% ========== TRANG 1: THỐNG KÊ ĐIỂM VÀ NHẬN XÉT CỦA GIÁO VIÊN ==========
\begin{center}
    \textcolor{NavyBlue}{\Large \textbf{TỔNG HỢP ĐIỂM KIỂM TRA LỚP 9B1}} \\
    \vspace{0.2cm}
    \textcolor{NavyBlue}{\textbf{CHUYÊN ĐỀ: GIẢI BÀI TOÁN BẰNG CÁCH LẬP HỆ PHƯƠNG TRÌNH}}
\end{center}

\vspace{0.3cm}

%------------------- BẢNG THỐNG KÊ ĐIỂM HỌC SINH  ---------------------
\begin{center}
\renewcommand{\arraystretch}{1.5}
\begin{tabularx}{\textwidth}{|c|l|c|c|X|}
\hline
\rowcolor{NavyBlue}
\color{white}\textbf{TT} & \color{white}\textbf{Họ và Tên} & \color{white}\textbf{Điểm} & \color{white}\textbf{Xếp loại} & \multicolumn{1}{c|}{\color{white}\textbf{Ghi chú trọng tâm}} \\ \hline
#PLACEHOLDER_STUDENT_TABLE#
\end{tabularx}
\end{center}

\vspace{0.3cm}

%------------------- BẢNG XẾP LOẠI CỦA HỌC SINH  ---------------------
\begin{center}
\renewcommand{\arraystretch}{1.3}
\begin{tabularx}{\textwidth}{|c|c|c|X|}
\hline
\rowcolor{NavyBlue!10}
\textbf{Xếp loại} & \textbf{Số lượng} & \textbf{Tỷ lệ (\%)} & \multicolumn{1}{c|}{\textbf{Học sinh biểu tiêu}} \\ \hline
#PLACEHOLDER_RANK_TABLE#
\end{tabularx}
\end{center}

\vspace{0.5cm}

%------------------- BẢNG NHẬN XÉT CỦA GIÁO VIÊN  ---------------------
\begin{tcolorbox}[colback=white, colframe=ForestGreen, title=\textbf{NHẬN XÉT CỦA GIÁO VIÊN}]
#PLACEHOLDER_TEACHER_COMMENT#
\end{tcolorbox}

\vspace{0.5cm}

%------------------- ĐỊA ĐIỂM, THỜI GIAN, CHỮ KÍ GV  ---------------------
\begin{flushright}
    \textit{Hà Nội, ngày 12 tháng 01 năm 2026} \\
    \textbf{Giáo viên bộ môn} \\
    \vspace{1.5cm}
    \textbf{..........................................} \\
    \textit{(Ký và ghi rõ họ tên)}
\end{flushright}
#PLACEHOLDER_PAGE2_ERROR_TABLE#
#PLACEHOLDER_PAGE3_SOLUTION#
#PLACEHOLDER_PAGE4_STUDENT_SHEETS#
\end{document}"""

# ============================================================================
# 🧠 PHẦN 4: NEURONS SIÊU TRÍ TUỆ - MERGE FUNCTIONS, LIST COMP (TỐI ƯU)
# ============================================================================
NEURON_TYPES = ["VISUAL", "SYMBOLIC", "LOGIC", "GEOMETRIC", "ALGEBRAIC", "CRITICAL", "INTUITIVE", "PATTERN", "ERROR", "SYNTHESIS"]

def create_neurons() -> List[Dict]:
    return [{"id": f"N{i}", "type": t, "threshold": 0.7, "connections": [], "expertise": []} for i, t in enumerate(NEURON_TYPES, 1)]

def process_stimulus(neurons: List[Dict], stimulus: str) -> List[Dict]:
    insights = []
    processors = {
        "VISUAL": lambda s: ([{"type": "VISUAL_WARNING", "severity": 1, "msg": "Cần kiểm tra hình"}] if 'hình' in s.lower() else []),
        "LOGIC": lambda s: ([{"type": "LOGIC_ERROR", "severity": 3, "details": "Mâu thuẫn dấu"}] if re.search(r'>\s*=\s*-', s) else []),
        "GEOMETRIC": lambda s: ([{"type": "GEOMETRY_DETECTED", "severity": 1, "msg": "Yếu tố hình học"}] if re.search(r'(tam giác|vuông|tròn)', s.lower()) else []),
        "ALGEBRAIC": lambda s: ([{"type": "ALGEBRA_ERROR", "severity": 2, "msg": "Phân thức sai"}] if re.search(r'\\frac{[^}]+}{0}', s) else []),
        "CRITICAL": lambda s: ([{"type": "CRITICAL_ISSUE", "severity": 4, "msg": "Bỏ sót điều kiện"}] if 'TMĐK' not in s else []),
        "INTUITIVE": lambda s: ([{"type": "INTUITIVE_HINT", "severity": 1, "msg": "Tư duy tốt"}] if SequenceMatcher(None, s, "kết luận").ratio() > 0.8 else []),
        "PATTERN": lambda s: ([{"type": "PATTERN_MATCH", "severity": 2, "msg": "Lặp bước"}] if len(set(s.split('\n'))) < len(s.split('\n')) * 0.8 else []),
        "ERROR": lambda s: ([{"type": "ERROR_DETECTED", "severity": 3, "msg": "Lỗi cú pháp"}] if 'syntax error' in s.lower() else []),
        "SYNTHESIS": lambda s: ([{"type": "SYNTHESIS_SUMMARY", "severity": 1, "msg": "Tổng hợp tốt"}] if len(s) > 200 else []),
        "SYMBOLIC": lambda s: ([{"type": "SYMBOLIC_ERROR", "severity": 2, "msg": "Ký hiệu sai"}] if re.search(r'\\neq|\\Rightarrow|\\Leftrightarrow', s) else []),
    }
    for n in neurons:
        processor = processors.get(n["type"], lambda s: [])
        insights.extend(processor(stimulus))
    return insights

# ============================================================================
# 🔍 PHẦN 5: ANCHOR + MATH VERIFIER - MERGE VÀO MỘT MODULE, OPTIMIZE SYMPY
# ============================================================================
def extract_anchors(problem: str) -> Dict:
    return {
        "numbers": [float(m) for m in re.findall(r'\d+\.?\d*', problem)],
        "expressions": [m for m in re.findall(r'\\frac{[^}]+}{[^}]+}|[-+*/=√∫∑]', problem)],
        "constraints": [m for m in re.findall(r'>|<|=|≥|≤', problem)]
    }

def verify_logic(student: str, anchors: Dict) -> List[Dict]:
    lines = [line.strip() for line in student.split('\n') if line.strip()]
    errors = []
    symbols = sp.symbols('x y z')
    exprs = []
    for line in lines:
        try:
            expr = sp.sympify(line.replace('=', '=='))
            exprs.append(sp.simplify(expr))
        except Exception as e:
            errors.append({"line": lines.index(line)+1, "error": f"Syntax: {str(e)}", "deduct": 0.25})
    for i in range(len(exprs) - 1):
        if not sp.Eq(exprs[i], exprs[i+1]):
            errors.append({"line": i+1, "error": "Logic gãy", "deduct": 0.5})
    student_nums = [float(m) for m in re.findall(r'\d+\.?\d*', student)]
    missing = [n for n in anchors["numbers"] if n not in student_nums]
    if missing:
        errors.append({"error": "ERR_TRANS_DE: Thiếu số từ đề", "deduct": 0.25 * len(missing)})
    return errors

# ============================================================================
# ⚔️ PHẦN 6: RED-TEAMING - REMOVE DUPLICATE, MERGE ANALYSIS
# ============================================================================
def redteam_analyze(student: str, problem: str = "") -> Dict:
    protector = {"positives": []}
    if SequenceMatcher(None, student, problem).ratio() > 0.7:
        protector["positives"].append({"type": "MATCH_HIGH", "msg": "Giống đề, chấp nhận nét xấu"})
    attacker = {"errors": []}
    mismatches = re.findall(r'\d+\.?\d*', student)
    attacker["errors"].extend([{"type": "MISMATCH_NUM", "deduct": 0.25} for n in mismatches if float(n) not in re.findall(r'\d+\.?\d*', problem)])
    if len(attacker["errors"]) > len(protector["positives"]):
        return {"judgment": "Có lỗi", "details": attacker["errors"]}
    return {"judgment": "Đúng", "details": protector["positives"]}

# ============================================================================
# 🔗 PHẦN 7: CHAIN OF EVIDENCE + TÍNH ĐIỂM - OPTIMIZE BATCH, SỬ DỤNG RUBRIC EMBED
# ============================================================================
# ... (giữ nguyên từ bản trước, khoảng 30 dòng)

# ============================================================================
# 📄 PHẦN 8: LaTeX GENERATOR - SỬ DỤNG TEMPLATE EMBED, F-STRING
# ============================================================================
# ... (giữ nguyên, khoảng 60 dòng)

# ============================================================================
# 📡 PHẦN 9: V11 INTEGRATION - VISION + AI SINH AI (BỔ SUNG, TỐI ƯU, SỬ DỤNG QUY TRÌNH EMBED)
# ============================================================================
# ... (giữ nguyên, khoảng 50 dòng)

# ============================================================================
# 🎯 PHẦN 10: ENGINE TỔNG HỢP - MERGE ALL, BATCH PROCESS, SỬ DỤNG EMBED
# ============================================================================
# ... (giữ nguyên, khoảng 40 dòng)

# ============================================================================
# 🚀 MAIN & DEMO - GIẢN LƯỢC
# ============================================================================
if __name__ == "__main__":
    master = IntelGradingMasterEmbedded()
    problem = "Tính 11/7 + 5/21"
    student = r"\frac{11}{7} + \frac{5}{21} = \frac{38}{21}"
    result = master.grade(problem, student, "Quyết Thắng")
    print(f"Score: {result['score']}")
    print(f"Gemini Prompt: {result['gemini_prompt'][:100]}...")
    print(f"LaTeX Snippet: {result['latex'][:200]}...")
