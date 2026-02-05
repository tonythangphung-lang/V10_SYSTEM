# File: test_universal_system.py

def main():
    print("🧠 KHỞI ĐỘNG HỆ THỐNG PHÂN TÍCH NGỮ CẢNH TOÀN DIỆN")
    print("=" * 60)
    
    # Khởi tạo engine tổng hợp
    universal_engine = UniversalContextEngine()
    
    # Các bài toán mẫu
    test_problems = [
        # Hình học
        {
            "text": "Cho tam giác ABC vuông tại A. Gọi M là trung điểm BC. Chứng minh AM = 1/2 BC.",
            "type": "geometry"
        },
        # Đại số
        {
            "text": "Giải phương trình: x^2 - 5x + 6 = 0. Tìm tất cả nghiệm thực.",
            "type": "algebra"
        },
        # Tổ hợp
        {
            "text": "Có 5 học sinh nam và 3 học sinh nữ. Hỏi có bao nhiêu cách chọn 4 học sinh sao cho có ít nhất 1 nữ?",
            "type": "combinatorics"
        },
        # Hỗn hợp
        {
            "text": "Cho hàm số f(x) = x^3 - 3x. Tìm cực trị và vẽ đồ thị. Tính diện tích hình phẳng giới hạn bởi đồ thị và trục Ox.",
            "type": "mixed"
        }
    ]
    
    for i, problem in enumerate(test_problems):
        print(f"\n🔍 BÀI TOÁN {i+1} ({problem['type'].upper()}):")
        print(f"   {problem['text']}")
        
        # Phân tích
        result = universal_engine.analyze_problem(problem["text"])
        
        print(f"\n📊 PHÂN LOẠI: {result['problem_category'].upper()}")
        print(f"   Độ tin cậy: {result['confidence']:.0%}")
        
        # Hiển thị tóm tắt
        summary = result["summary"]
        print(f"📋 TÓM TẮT: {summary}")
        
        # Hiển thị hướng giải
        print(f"🚀 HƯỚNG GIẢI:")
        for j, approach in enumerate(result["solution_approach"][:3]):
            print(f"   {j+1}. {approach}")
        
        print("-" * 60)

if __name__ == "__main__":
    main()
