// 📁 utils/excelExport.ts
import * as XLSX from 'xlsx';

interface StudentGroup {
  groupId: string;
  studentName: string;
  papers: Array<{
    id: string;
    fileName: string;
    deltaScore: number;
    metrics: Record<string, number>;
  }>;
}

interface ExportOptions {
  includeMetrics: boolean;
  includeThumbnails: boolean;
  format: 'xlsx' | 'csv' | 'pdf';
}

export class ExcelExporter {
  static async exportGroups(
    groups: StudentGroup[],
    options: ExportOptions = {
      includeMetrics: true,
      includeThumbnails: false,
      format: 'xlsx'
    }
  ): Promise<Blob> {
    // 1. Tạo workbook
    const wb = XLSX.utils.book_new();
    
    // 2. Sheet chính: Tổng quan
    const summaryData = [
      ['BÁO CÁO PHÂN NHÓM HỌC SINH', '', '', '', '', ''],
      ['Ngày xuất:', new Date().toLocaleDateString('vi-VN'), '', '', '', ''],
      ['Tổng số nhóm:', groups.length.toString(), '', '', '', ''],
      ['Tổng số bài tập:', groups.reduce((sum, g) => sum + g.papers.length, 0).toString(), '', '', '', ''],
      ['', '', '', '', '', ''],
      ['STT', 'Mã nhóm', 'Tên học sinh', 'Số bài tập', 'Delta TB', 'Ghi chú']
    ];
    
    groups.forEach((group, index) => {
      const avgDelta = group.papers.reduce((sum, p) => sum + p.deltaScore, 0) / group.papers.length;
      summaryData.push([
        (index + 1).toString(),
        group.groupId,
        group.studentName || 'Chưa đặt tên',
        group.papers.length.toString(),
        avgDelta.toFixed(3),
        avgDelta < 0.2 ? 'Rất thuần nhất' : avgDelta < 0.4 ? 'Khá thuần nhất' : 'Cần kiểm tra'
      ]);
    });
    
    const wsSummary = XLSX.utils.aoa_to_sheet(summaryData);
    
    // Style cho sheet tổng quan
    wsSummary['!merges'] = [
      { s: { r: 0, c: 0 }, e: { r: 0, c: 5 } }, // Tiêu đề
      { s: { r: 1, c: 1 }, e: { r: 1, c: 2 } }, // Ngày
    ];
    
    // 3. Sheet chi tiết cho từng nhóm
    groups.forEach((group, groupIndex) => {
      const groupData = [
        [`NHÓM ${groupIndex + 1}: ${group.studentName || group.groupId}`],
        ['Mã nhóm:', group.groupId],
        ['Số bài tập:', group.papers.length.toString()],
        ['Delta trung bình:', (group.papers.reduce((sum, p) => sum + p.deltaScore, 0) / group.papers.length).toFixed(3)],
        ['', '', '', '', ''],
        ['STT', 'Tên file', 'Delta', 'Độ nghiêng (°)', 'Mật độ (%)', 'Màu mực (R,G,B)']
      ];
      
      group.papers.forEach((paper, paperIndex) => {
        groupData.push([
          (paperIndex + 1).toString(),
          paper.fileName,
          paper.deltaScore.toFixed(3),
          paper.metrics.slantAngle?.toFixed(1) || '0',
          ((paper.metrics.textDensity || 0) * 100).toFixed(1),
          paper.metrics.avgInkColor || '0,0,0'
        ]);
      });
      
      const wsGroup = XLSX.utils.aoa_to_sheet(groupData);
      
      // Style cho sheet nhóm
      wsGroup['!merges'] = [
        { s: { r: 0, c: 0 }, e: { r: 0, c: 5 } }, // Tiêu đề nhóm
      ];
      
      XLSX.utils.book_append_sheet(wb, wsGroup, `Nhóm ${groupIndex + 1}`);
    });
    
    // 4. Sheet thống kê Delta
    const deltaData = [
      ['THỐNG KÊ DELTA THEO NHÓM'],
      ['Nhóm', 'Delta Min', 'Delta Max', 'Delta TB', 'Độ lệch chuẩn', 'Đánh giá']
    ];
    
    groups.forEach((group, index) => {
      const deltas = group.papers.map(p => p.deltaScore);
      const min = Math.min(...deltas);
      const max = Math.max(...deltas);
      const avg = deltas.reduce((a, b) => a + b, 0) / deltas.length;
      const variance = deltas.reduce((a, b) => a + Math.pow(b - avg, 2), 0) / deltas.length;
      const stdDev = Math.sqrt(variance);
      
      let evaluation = 'Xuất sắc';
      if (avg > 0.3) evaluation = 'Cần kiểm tra';
      else if (avg > 0.2) evaluation = 'Khá tốt';
      else if (avg > 0.15) evaluation = 'Tốt';
      
      deltaData.push([
        `Nhóm ${index + 1}`,
        min.toFixed(3),
        max.toFixed(3),
        avg.toFixed(3),
        stdDev.toFixed(3),
        evaluation
      ]);
    });
    
    const wsDelta = XLSX.utils.aoa_to_sheet(deltaData);
    XLSX.utils.book_append_sheet(wb, wsDelta, 'Thống kê Delta');
    
    // 5. Xuất file
    const excelBuffer = XLSX.write(wb, { 
      bookType: options.format as any, 
      type: 'array' 
    });
    
    return new Blob([excelBuffer], { 
      type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' 
    });
  }
  
  static async exportMultipleFormats(
    groups: StudentGroup[],
    formats: Array<'xlsx' | 'csv' | 'json'> = ['xlsx', 'csv', 'json']
  ): Promise<Record<string, Blob>> {
    const results: Record<string, Blob> = {};
    
    for (const format of formats) {
      if (format === 'json') {
        const jsonData = {
          exportDate: new Date().toISOString(),
          totalGroups: groups.length,
          totalPapers: groups.reduce((sum, g) => sum + g.papers.length, 0),
          groups: groups.map(g => ({
            ...g,
            papers: g.papers.map(p => ({
              id: p.id,
              fileName: p.fileName,
              deltaScore: p.deltaScore
            }))
          }))
        };
        
        results.json = new Blob(
          [JSON.stringify(jsonData, null, 2)], 
          { type: 'application/json' }
        );
      } else {
        results[format] = await this.exportGroups(groups, { 
          includeMetrics: true, 
          includeThumbnails: false, 
          format 
        });
      }
    }
    
    return results;
  }
  
  static downloadBlob(blob: Blob, filename: string): void {
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
  }
}
