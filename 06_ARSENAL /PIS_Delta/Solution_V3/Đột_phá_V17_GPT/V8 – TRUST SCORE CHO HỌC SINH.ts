🛡️ V8 – TRUST SCORE CHO HỌC SINH

(Không phạt – chỉ đánh giá độ tin cậy)

🎯 Mục tiêu V8

Không “bắt gian lận”.
Không “kết tội”.

Chỉ trả lời:
“Mức độ tin cậy của toàn bộ quá trình học tập là bao nhiêu?”

I. TRUST ≠ ĐIỂM

Trust là đại lượng tích lũy, không reset mỗi bài.

II. TRUST STATE
interface TrustState {
  trustScore: number;      // 0 → 1
  totalPages: number;
  anomalyPages: number;
}


Khởi tạo:

trustScore = 0.8   // trung lập – không thiên kiến

III. UPDATE TRUST THEO THỜI GIAN
updateTrust(
  state: TrustState,
  writerSim: number,
  yearStability: number
): TrustState {
  let delta = 0;

  if (writerSim < 0.7) delta -= 0.05;
  if (yearStability < 0.6) delta -= 0.07;

  if (writerSim > 0.9 && yearStability > 0.85) delta += 0.01;

  const newTrust = Math.min(1, Math.max(0, state.trustScore + delta));

  return {
    trustScore: newTrust,
    totalPages: state.totalPages + 1,
    anomalyPages:
      writerSim < 0.7 || yearStability < 0.6
        ? state.anomalyPages + 1
        : state.anomalyPages
  };
}

IV. GIẢI THÍCH CHO GIÁO VIÊN (CỰC KỲ QUAN TRỌNG)
Trust Score	Hiển thị
> 0.85	🟢 Rất tin cậy
0.7 – 0.85	🟡 Ổn định
0.5 – 0.7	🟠 Cần chú ý
< 0.5	🔴 Cần xem xét

👉 Không có chữ “gian lận”
👉 Chỉ có khuyến nghị sư phạm
