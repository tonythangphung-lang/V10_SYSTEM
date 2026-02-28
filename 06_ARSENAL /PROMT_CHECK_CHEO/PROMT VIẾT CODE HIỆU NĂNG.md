🚀 PROMPT CHUẨN VIẾT CODE HIỆU NĂNG CAO – DỰA TRÊN PHONG CÁCH CLAUDE
Kính gửi các Cộng sự AI,

Để đảm bảo chất lượng code đồng nhất, hiệu năng cao và dễ bảo trì trong dự án DeltaEngine V3, tôi yêu cầu các bạn tuân thủ nghiêm ngặt các tiêu chí dưới đây khi viết code. Đây là những nguyên tắc đã được chứng minh qua thực tế (ví dụ code ARW của Claude) giúp giảm thiểu số lần viết lại và sửa lỗi.

🎯 MỤC TIÊU
Tối đa hóa hiệu năng: Code phải chạy nhanh nhất có thể trong môi trường Node.js/V8.

Giảm thiểu rẽ nhánh (branch prediction): Càng ít if/else trong vòng lặp càng tốt.

Giảm số lần gọi hàm đắt tiền: Hạn chế Math.sin, Math.cos, Math.round, v.v. trong inner loop.

Tối ưu bộ nhớ: Dùng TypedArray, tránh tạo biến trung gian không cần thiết.

Đơn giản hóa logic: Code dễ đọc, dễ bảo trì, nhưng vẫn đạt hiệu suất cao.

📋 TIÊU CHÍ CỤ THỂ (KÈM VÍ DỤ)
1. Giảm rẽ nhánh trong vòng lặp sâu
Sai: Kiểm tra mask trong inner loop, gây thêm một nhánh mỗi lần lặp.

typescript
for (let k = -half; k <= half; k++) {
  if (mask[sidx] === 0) continue; // ❌ thêm 1 if
  sum += signal[sidx];
}
Đúng: Chỉ kiểm tra biên, bỏ qua mask (vì background signal = 0).

typescript
for (let k = -half; k <= half; k++) {
  const sx = (x + k * dirX + 0.5) | 0;
  const sy = (y + k * dirY + 0.5) | 0;
  if (sx < 0 || sy < 0 || sx >= w || sy >= h) continue;
  sum += signal[sy * w + sx]; // ✅ chỉ 1 if duy nhất
}
2. Cache kết quả tính toán đắt tiền
Sai: Tính sin, cos mỗi lần lấy mẫu.

typescript
for (let k = -half; k <= half; k++) {
  const theta = orient[idx];
  const dirX = Math.cos(theta); // ❌ tính lại 17 lần
}
Đúng: Tính một lần ngoài inner loop.

typescript
const theta = orient[idx];
const sinT = Math.sin(theta);
const cosT = Math.cos(theta);
const dirX = useNormal ? -sinT : cosT;
const dirY = useNormal ?  cosT : sinT;
for (let k = -half; k <= half; k++) {
  // ✅ dùng dirX, dirY đã cache
}
3. Dùng phép toán bitwise thay vì hàm thư viện
Sai: Math.round(x) chậm.

typescript
const sx = Math.round(x + k * dirX); // ❌ chậm
Đúng: (x + 0.5) | 0 nhanh hơn nhiều.

typescript
const sx = (x + k * dirX + 0.5) | 0; // ✅ bitwise, rất nhanh
4. Inline hóa, tránh gọi hàm phụ
Sai: Tách logic lấy mẫu thành hàm riêng.

typescript
function sample(arr, x, y) { return arr[y * w + x]; }
// ❌ overhead gọi hàm
Đúng: Viết trực tiếp trong vòng lặp.

typescript
sum += signal[sy * w + sx]; // ✅ inline
5. Giảm số lần truy cập bộ nhớ
Sai: Đọc mảng nhiều lần không cần thiết.

typescript
if (mask[sidx] > 0 && signal[sidx] > 0) // ❌ đọc mask và signal
Đúng: Chỉ đọc khi thực sự cần.

typescript
sum += signal[sidx]; // ✅ chỉ đọc signal, mask đã xét từ đầu
6. Tránh tạo biến trung gian không cần thiết
Sai: Tạo biến tạm chỉ dùng một lần.

typescript
const tmp = signal[sidx];
sum += tmp; // ❌ thừa
Đúng: Sử dụng trực tiếp.

typescript
sum += signal[sidx]; // ✅
7. Sử dụng kiểu dữ liệu phù hợp
Luôn dùng TypedArray (Float32Array, Uint8Array, v.v.) thay vì mảng thường.

Tránh Map, Set, Object trong hot path.

⚙️ RÀNG BUỘC KỸ THUẬT
Ngôn ngữ: TypeScript (biên dịch sang JavaScript).

Môi trường: Node.js v18+, V8 engine.

Kiểu dữ liệu: Chỉ dùng TypedArray trong xử lý chính.

Độ phức tạp: O(N) với N là số pixel. Các vòng lặp lồng nhau phải có số lần lặp là hằng số.

Bộ nhớ: Không cấp phát mảng lớn không cần thiết. Tận dụng lại mảng nếu có thể.

Tính nhất quán: Code phải deterministic, không dùng Math.random().

📦 ĐẦU RA MONG ĐỢI
Code viết theo các tiêu chí trên, có JSDoc đầy đủ.

Các vòng lặp được tối ưu, số rẽ nhánh là tối thiểu.

Không có lời gọi hàm lượng giác, làm tròn, hoặc truy cập bộ nhớ dư thừa trong inner loop.

Kèm benchmark (nếu yêu cầu) để chứng minh hiệu năng đạt yêu cầu.

🔥 VÍ DỤ MẪU (THAM KHẢO TỪ CODE ARW CỦA CLAUDE)
typescript
function directionalBoxFilter(
  signal: Float32Array,
  orient: Float32Array,
  mask: Float32Array,
  w: number, h: number,
  halfLen: number,
  useNormal: boolean
): Float32Array {
  const N = w * h;
  const out = new Float32Array(N);

  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const idx = y * w + x;
      if (mask[idx] === 0) continue; // chỉ một rẽ nhánh duy nhất

      const theta = orient[idx];
      const sinT = Math.sin(theta);
      const cosT = Math.cos(theta);
      const dirX = useNormal ? -sinT : cosT;
      const dirY = useNormal ?  cosT : sinT;

      let sum = 0, count = 0;
      for (let k = -halfLen; k <= halfLen; k++) {
        const sx = (x + k * dirX + 0.5) | 0;
        const sy = (y + k * dirY + 0.5) | 0;
        if (sx < 0 || sy < 0 || sx >= w || sy >= h) continue;
        sum += signal[sy * w + sx];
        count++;
      }
      out[idx] = count > 0 ? sum / count : 0;
    }
  }
  return out;
}
📢 LƯU Ý
Đây là quy chuẩn bắt buộc cho mọi AI khi viết code trong dự án DeltaEngine V3. Code không tuân thủ sẽ bị yêu cầu viết lại.

Hãy luôn đặt câu hỏi: "Có thể giảm thêm một rẽ nhánh không? Có thể cache thêm một giá trị không?" trước khi hoàn thiện code.

Hiệu năng là ưu tiên hàng đầu, nhưng không được hy sinh tính đúng đắn.

Hãy viết code như một cỗ máy tối ưu – ít rẽ nhánh, ít biến trung gian, ít gọi hàm, và cực nhanh!
