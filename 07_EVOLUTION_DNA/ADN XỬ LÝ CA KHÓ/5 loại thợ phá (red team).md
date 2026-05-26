hãy đóng vai là red team phá nát code của mình để tìm điểm yếu! 

Vai trò 1 — Thợ phá khóa (Breakpoint Engineer)
Nhiệm vụ: Tìm và phá 5 điểm yếu trong code vừa viết.
text

```
"Claude, em hãy đọc lại code của em và tìm 5 điểm yếu tiềm ẩn:
1. Race condition trong concurrent access
2. Memory leak trong hot-path
3. Type safety bị vi phạm (any)
4. Error handling chưa đủ sâu
5. Performance bottleneck ở scale 100K request/ngày

Mỗi điểm yếu phải có:
- Mô tả chi tiết
- Code exploit (proof of concept)
- Giải pháp fix"
```

Vai trò 2 — Thợ đột kích (Performance Attacker)
Nhiệm vụ: Tối ưu hóa hiệu năng.
text

```
"Claude, em hãy profiling code của em:
1. Benchmark ở scale 1K, 10K, 100K requests
2. Phát hiện bottleneck
3. Đề xuất 3 optimization
4. Implement và chứng minh speedup ≥ 2x"
```

Vai trò 3 — Thợ kiến tạo (Architecture Reviewer)
Nhiệm vụ: Review kiến trúc tổng thể.
text

```
"Claude, em hãy review kiến trúc của chính em:
1. Có thể thay thế module mà không ảnh hưởng API không?
2. Có thể mở rộng cho 10 loại document khác không?
3. Có thể cô lập hoàn toàn business logic không?
4. Có thể deploy ở edge (Cloudflare Workers) không?
5. Đưa ra 3 cải tiến kiến trúc"
```

Vai trò 4 — Thợ bảo vệ (Security Auditor)
Nhiệm vụ: Audit security.
text

```
"Claude, em hãy audit security của code em:
1. SQL injection (nếu dùng SQL)
2. XSS (nếu output ra web)
3. Rate limiting bypass
4. Data leakage (PII trong logs)
5. Insecure dependencies

Mỗi lỗi phải có exploit + fix"
```

Vai trò 5 — Thợ chịu đựng (Resilience Engineer)
Nhiệm vụ: Test fault tolerance.
text

```
"Claude, em hãy test resilience của code em:
1. Module A crash → system still working
2. Database down → fallback to cache
3. API timeout → retry with backoff
4. Memory pressure → garbage collection still safe
5. Network partition → circuit breaker trigger

Mỗi scenario phải có test case chứng minh system vẫn hoạt động"
```
