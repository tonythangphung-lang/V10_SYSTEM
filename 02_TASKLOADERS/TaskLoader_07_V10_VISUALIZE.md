# TASKLOADER 07 — ERROR CLASSIFICATION ENGINE
                 TaskLoader 07 — ERROR CLASSIFICATION ENGINE (V10 TÂM – Giai đoạn 2)
                 Hệ Tâm phân loại lỗi công bằng – không chấm dựa cảm tính.
## 1. Mục tiêu
- Phân loại mọi lỗi sai của học sinh thành hệ thống chuẩn.
- Đánh số lỗi, gom nhóm lỗi, ưu tiên lỗi trọng tâm.
- Chuẩn hoá tập lỗi để phục vụ huấn luyện V10.

## 2. Input
- Alignment từ Task 06
- Steps chuẩn
- Steps học sinh

## 3. Output
- JSON lỗi chuẩn hoá:
  {
     "errors": [
        {"code": "M1", "type": "Sai đổi dấu", "step": 2},
        {"code": "L3", "type": "Thiếu giả thiết", "step": 1}
     ]
  }

## 4. Hệ thống phân loại 12 lỗi chuẩn
- M1: Sai đổi dấu  
- M2: Sai chuyển vế  
- M3: Sai biến đổi tương đương  
- C1: Sai tính toán  
- C2: Nhầm số  
- L1: Thiếu bước  
- L2: Thừa bước  
- L3: Lỗi logic  
- D1: Đọc sai đề  
- P1: Trình bày sai  
- S1: Sai kết luận  
- S2: Kết quả đúng – trình bày sai

## 5. Cách phân loại
- Rule-based → 70%  
- Semantic reasoning → 30%  

## 6. Tiêu chuẩn V10 Tâm
- Ưu tiên “đúng bản chất” hơn “đúng hình thức”.

