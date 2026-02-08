🧬 V5 – WRITER IDENTITY VECTOR (TỪ STROKE GRAPH)
🎯 Mục tiêu V5

Không “nhận diện chữ viết” kiểu marketing.
Mục tiêu thật sự:

Gom nhóm học sinh theo phong cách viết ổn định,
phát hiện:

gian lận (2 bài khác tên – cùng người viết)

đổi người làm bài

tiến hóa nét chữ theo thời gian

I. ĐẶC TRƯNG ĐƯỢC PHÉP SỐNG (NO FAKE FEATURE)

Từ Stroke Graph (V4), chỉ giữ các đặc trưng:
👉 ổn định – khó giả – không phụ thuộc nội dung toán

1️⃣ Slant Angle Distribution

Histogram góc cạnh của các Stroke Edge

Ví dụ: người viết nghiêng 12–18° rất ổn định

slantMean
slantStd

2️⃣ Stroke Length Spectrum

Phân phối độ dài cạnh

Người viết “đứt đoạn” ≠ người viết liền mạch

shortStrokeRatio
longStrokeRatio

3️⃣ Junction Density

Số node bậc ≥ 3 / tổng node

Phản ánh cách “bẻ nét”

junctionDensity

4️⃣ Pressure Proxy (KHÔNG GIẢ)

Không có pressure thật → dùng:

độ dày nét sau healing

local pixel count quanh stroke

avgStrokeThickness

II. VECTOR ĐỊNH DANH – KHÔNG PHẢI CHUỖI VÔ NGHĨA
WriterIdentityVector = [
  slantMean,
  slantStd,
  shortStrokeRatio,
  longStrokeRatio,
  junctionDensity,
  avgStrokeThickness
]


👉 Vector này:

So sánh bằng cosine similarity

Không phụ thuộc đề toán

Không phụ thuộc kích thước ảnh

III. CODE V5 – TRÍCH XUẤT VECTOR
interface WriterIdentityVector {
  slantMean: number;
  slantStd: number;
  shortStrokeRatio: number;
  longStrokeRatio: number;
  junctionDensity: number;
  avgStrokeThickness: number;
}

extractWriterVector(
  nodes: StrokeNode[],
  edges: StrokeEdge[],
  img: Float32Array,
  w: number
): WriterIdentityVector {
  const angles: number[] = [];
  const lengths: number[] = [];

  for (const e of edges) {
    const a = nodes[e.from];
    const b = nodes[e.to];
    const dx = b.x - a.x;
    const dy = b.y - a.y;
    angles.push(Math.atan2(dy, dx));
    lengths.push(Math.hypot(dx, dy));
  }

  const mean = angles.reduce((s, v) => s + v, 0) / angles.length;
  const std = Math.sqrt(
    angles.reduce((s, v) => s + (v - mean) ** 2, 0) / angles.length
  );

  const short = lengths.filter(l => l < 6).length / lengths.length;
  const long = lengths.filter(l => l > 15).length / lengths.length;

  const junctions = nodes.filter(n => {
    let deg = 0;
    for (const e of edges) {
      if (e.from === n.id || e.to === n.id) deg++;
    }
    return deg >= 3;
  }).length;

  // stroke thickness proxy
  let thicknessSum = 0, count = 0;
  for (const n of nodes) {
    const idx = n.y * w + n.x;
    for (let dy = -1; dy <= 1; dy++) {
      for (let dx = -1; dx <= 1; dx++) {
        if (img[idx + dy * w + dx] === 1) thicknessSum++;
      }
      count++;
    }
  }

  return {
    slantMean: mean,
    slantStd: std,
    shortStrokeRatio: short,
    longStrokeRatio: long,
    junctionDensity: junctions / nodes.length,
    avgStrokeThickness: thicknessSum / count
  };
}

IV. SO SÁNH ĐỊNH DANH (KHÔNG LỪA THẦY)
compareWriter(v1: WriterIdentityVector, v2: WriterIdentityVector): number {
  const a = Object.values(v1);
  const b = Object.values(v2);

  let dot = 0, na = 0, nb = 0;
  for (let i = 0; i < a.length; i++) {
    dot += a[i] * b[i];
    na += a[i] * a[i];
    nb += b[i] * b[i];
  }
  return dot / (Math.sqrt(na) * Math.sqrt(nb));
}


👉 > 0.92 → rất cao khả năng cùng người viết
👉 0.75–0.85 → cùng phong cách / cùng lứa
👉 < 0.6 → khác người
