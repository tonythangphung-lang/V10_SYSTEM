# V10 OVERLAY RULES

## Mục đích
Chuẩn hóa cách V10 vẽ overlay trong Visualization Engine.

---

# I. MÀU SẮC MẶC ĐỊNH
- Đúng: **#00D26A** (xanh lục)
- Sai nhẹ: **#FFA500** (cam)
- Sai nặng: **#FF3B30** (đỏ)
- Gợi ý: **#4DA3FF** (xanh dương)

---

# II. LOẠI OVERLAY

## 1) Bounding Box dòng
```json
{ "type": "line_box", "x": 0, "y": 0, "w": 0, "h": 0 }
```

## 2) Công thức đã parse
```json
{ "type": "formula_mark", "latex": "x+2=5" }
```

## 3) Sai logic
```json
{ "type": "error_mark", "error_id": "E102" }
```

## 4) Gợi ý
```json
{ "type": "hint", "text": "Kiểm tra lại dấu âm." }
```

---

# III. QUY TẮC HIỂN THỊ
1. Luôn vẽ bounding box trước.
2. Sai logic phải nằm trên cùng.
3. Hint phải tránh trùng vùng chữ.

