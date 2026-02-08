🧭 V7 – CROSS-YEAR WRITER STABILITY

(Độ ổn định chữ viết xuyên năm học)

🎯 Mục tiêu V7

Không hỏi: “Bài này có phải của em A không?”
Mà hỏi câu khó hơn nhiều:

“Phong cách viết của em A có ổn định theo thời gian không?”

Ứng dụng thực:

Phát hiện nhờ người khác làm bài (đột biến phong cách)

Phân biệt trưởng thành tự nhiên vs thay người

Làm nền cho Trust Score (V8)

I. TƯ DUY CỐT LÕI (KHÔNG ML)

Chữ viết không đứng yên, nhưng:

hướng nghiêng → thay đổi rất chậm

cấu trúc nét → ổn định theo năm

độ dày nét → có drift nhẹ

👉 Vì vậy:
Không so sánh 2 bài
👉 So sánh QUỸ ĐẠO vector theo thời gian

II. DATA MODEL V7
interface WriterYearProfile {
  year: number;
  meanVector: WriterIdentityVector;
  varianceVector: WriterIdentityVector;
  samples: number;
}


Mỗi năm học:

không lưu từng bài

chỉ lưu thống kê ổn định

III. UPDATE HỒ SƠ THEO NĂM
updateYearProfile(
  profile: WriterYearProfile,
  newVec: WriterIdentityVector
): WriterYearProfile {
  const n = profile.samples;

  function updateMean(old: number, x: number) {
    return (old * n + x) / (n + 1);
  }

  function updateVar(oldVar: number, oldMean: number, x: number) {
    return ((n * oldVar) + (x - oldMean) ** 2) / (n + 1);
  }

  const mean = {} as WriterIdentityVector;
  const variance = {} as WriterIdentityVector;

  for (const k of Object.keys(profile.meanVector) as (keyof WriterIdentityVector)[]) {
    mean[k] = updateMean(profile.meanVector[k], newVec[k]);
    variance[k] = updateVar(
      profile.varianceVector[k],
      profile.meanVector[k],
      newVec[k]
    );
  }

  return {
    year: profile.year,
    meanVector: mean,
    varianceVector: variance,
    samples: n + 1
  };
}

IV. STABILITY SCORE (XƯƠNG SỐNG V7)
computeYearStability(
  profile: WriterYearProfile,
  vec: WriterIdentityVector
): number {
  let score = 0;
  let dims = 0;

  for (const k of Object.keys(vec) as (keyof WriterIdentityVector)[]) {
    const diff = Math.abs(vec[k] - profile.meanVector[k]);
    const sigma = Math.sqrt(profile.varianceVector[k]) + 1e-6;
    score += Math.exp(-diff / sigma);
    dims++;
  }

  return score / dims; // 0 → 1
}


📌 Diễn giải:

> 0.85 → rất ổn định (chữ của chính em)

0.65 – 0.85 → biến động tự nhiên

< 0.6 → đột biến đáng nghi
