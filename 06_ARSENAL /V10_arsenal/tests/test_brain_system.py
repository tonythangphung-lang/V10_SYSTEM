# File: test_brain_system.py

def main():
    # Khởi tạo hệ thống
    print("🚀 Khởi động Gemini Brain System...")
    brain = GeminiBrainSystem()
    
    # Test với văn bản mẫu
    test_texts = [
        # Trường hợp 1: Góc bị nhầm
        "Cho tam giác ABC. Tia phan giác cua goc AOC cat BC tai M.",
        
        # Trường hợp 2: Điểm không hợp lệ
        "Trong hình vuông ABOD, đường chéo AC cat BD tai O.",
        
        # Trường hợp 3: Viết tắt và lỗi
        "CMR: tg ABC vuong tai A. Ta co: AB^2 + AC^2 = BC^2.",
        
        # Trường hợp thực tế
        "Cho đường tròn (0) có tâm O. Tiếp tuyến tại A cat tiếp tuyên tại B tai diểm C."
    ]
    
    print("\n" + "="*50)
    print("🧪 BẮT ĐẦU KIỂM TRA HỆ THỐNG")
    print("="*50)
    
    for i, text in enumerate(test_texts):
        print(f"\n📝 Test {i+1}:")
        print(f"Input: {text}")
        
        # Phân tích ngữ cảnh
        context = brain.context_engine.analyze_problem_structure(text)
        print(f"📊 Phân tích: {context['problem_type']}")
        print(f"   Số thực thể: {len(context['entities'])}")
        
        # Sửa lỗi
        result = brain.corrector.correct_ocr_with_context(text)
        print(f"✅ Đã sửa: {result['corrected']}")
        print(f"   Độ tin cậy: {result['confidence_score']:.2%}")
        
        if result['corrections_applied']:
            print(f"   Số lần sửa: {len(result['corrections_applied'])}")
    
    # Test với ảnh thực tế
    print("\n" + "="*50)
    print("🖼️ TEST VỚI ẢNH THỰC TẾ")
    print("="*50)
    
    # Giả sử có ảnh test
    test_images = ["test1.jpg", "test2.jpg"]  # Thay bằng đường dẫn thực
    
    for image in test_images:
        import os
        if os.path.exists(image):
            print(f"\n📷 Xử lý ảnh: {image}")
            result = brain.process_image_with_intelligence(image)
            print(f"📄 Kết quả: {result['final_text'][:100]}...")
            print(f"🎯 Độ tin cậy: {result['confidence']:.2%}")
        else:
            print(f"\n⚠️ Ảnh {image} không tồn tại, bỏ qua")

if __name__ == "__main__":
    main()
