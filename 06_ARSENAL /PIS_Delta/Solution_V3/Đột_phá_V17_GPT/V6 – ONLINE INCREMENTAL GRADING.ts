V6 – ONLINE INCREMENTAL GRADING
🎯 Mục tiêu V6

Không đợi học sinh nộp xong 5 trang mới chấm.

Giáo viên chụp từng trang →
hệ thống:

cập nhật điểm

cập nhật fingerprint

phát hiện bất thường NGAY

I. STATEFUL GRADING ENGINE
interface StudentState {
  writerVector?: WriterIdentityVector;
  pagesProcessed: number;
  anomalyScore: number;
}

II. UPDATE THEO THỜI GIAN
updateWithNewPage(
  state: StudentState,
  newVector: WriterIdentityVector
): StudentState {
  if (!state.writerVector) {
    state.writerVector = newVector;
    return { ...state, pagesProcessed: 1 };
  }

  const sim = this.compareWriter(state.writerVector, newVector);

  return {
    writerVector: {
      // exponential moving average
      slantMean: 0.8 * state.writerVector.slantMean + 0.2 * newVector.slantMean,
      slantStd: 0.8 * state.writerVector.slantStd + 0.2 * newVector.slantStd,
      shortStrokeRatio:
        0.8 * state.writerVector.shortStrokeRatio + 0.2 * newVector.shortStrokeRatio,
      longStrokeRatio:
        0.8 * state.writerVector.longStrokeRatio + 0.2 * newVector.longStrokeRatio,
      junctionDensity:
        0.8 * state.writerVector.junctionDensity + 0.2 * newVector.junctionDensity,
      avgStrokeThickness:
        0.8 * state.writerVector.avgStrokeThickness + 0.2 * newVector.avgStrokeThickness
    },
    pagesProcessed: state.pagesProcessed + 1,
    anomalyScore: sim < 0.75 ? state.anomalyScore + 1 : state.anomalyScore
  };
}

III. Ý NGHĨA THỰC CHIẾN

Học sinh đổi người làm giữa chừng → bị phát hiện

Chữ viết thay đổi do mệt → không bị phạt

Giáo viên không cần hiểu CV → chỉ thấy cảnh báo
