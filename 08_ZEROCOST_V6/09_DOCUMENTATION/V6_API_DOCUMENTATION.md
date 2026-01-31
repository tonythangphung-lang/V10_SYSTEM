# API DOCUMENTATION - V6.0

## ENDPOINTS

### POST /api/v6/solve
Giải một bài toán

**Request:**
```json
{
    "problem": "Tìm x biết: 2x + 3 = 11",
    "format": "text"
}
Response:

```json
{
    "success": true,
    "solution": "x = 4",
    "confidence": 0.99,
    "processing_time": 1.23
}
```
GET /api/v6/status
Kiểm tra trạng thái hệ thống
