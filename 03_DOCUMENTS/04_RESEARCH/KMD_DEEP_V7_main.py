# KMD_DEEP_V7_main.py
import os
import glob
import json
import time
from KMD_DEEP_V7_engine import process_image_v7

def main():
    import argparse
    
    parser = argparse.ArgumentParser()
    parser.add_argument("--in_dir", required=True, help="Input directory")
    parser.add_argument("--out_dir", required=True, help="Output directory")
    parser.add_argument("--all", action="store_true", help="Process all images")
    parser.add_argument("--focus", action="store_true", help="Focus on key images")
    args = parser.parse_args()
    
    # Tạo thư mục output
    os.makedirs(args.out_dir, exist_ok=True)
    
    # Danh sách ảnh
    if args.focus:
        images = ["IMG_001.jpg", "IMG_003.jpg", "IMG_006.jpg", 
                 "IMG_010.jpg", "IMG_014.jpg"]
        image_paths = [os.path.join(args.in_dir, img) for img in images 
                      if os.path.exists(os.path.join(args.in_dir, img))]
        print(f"🔍 FOCUS MODE: {len(image_paths)} images")
    else:
        pattern = os.path.join(args.in_dir, "IMG_*.jpg")
        image_paths = sorted(glob.glob(pattern))
        print(f"🌐 ALL MODE: {len(image_paths)} images")
    
    if not image_paths:
        print("❌ No images found!")
        return
    
    # Xử lý từng ảnh
    results = []
    start_total = time.time()
    
    for i, img_path in enumerate(image_paths, 1):
        print(f"\n{'='*60}")
        print(f"🔄 [{i}/{len(image_paths)}] Processing: {os.path.basename(img_path)}")
        
        result = process_image_v7(img_path, args.out_dir, debug=True)
        
        # Hiển thị kết quả
        status = "✅" if result["decision"] in ["PASS_HARD", "PASS_SOFT"] else "⚠️ "
        print(f"{status} Branch: {result['branch']} ({result['desc']})")
        print(f"   OCR Conf: {result['ocr_conf']:.3f}")
        print(f"   Digits/Ops/Eq: {result['digits']}/{result['ops']}/{result['eq']}")
        print(f"   Decision: {result['decision']}")
        print(f"   Time: {result['total_time_ms']:.0f}ms")
        
        if result["decision"] in ["PASS_HARD", "PASS_SOFT"]:
            print(f"   🎉 ĐẠT {result['decision']}!")
        
        results.append(result)
    
    # Tổng kết
    print(f"\n{'='*60}")
    print("🚀 KMD_DEEP_V7 - FINAL RESULTS")
    print("="*60)
    
    counts = {}
    for r in results:
        decision = r["decision"]
        counts[decision] = counts.get(decision, 0) + 1
    
    pass_count = counts.get("PASS_HARD", 0) + counts.get("PASS_SOFT", 0)
    
    print(f"\n📊 SUMMARY:")
    print(f"   • Total processed: {len(results)}")
    print(f"   • PASS_HARD: {counts.get('PASS_HARD', 0)}")
    print(f"   • PASS_SOFT: {counts.get('PASS_SOFT', 0)}")
    print(f"   • OLY_DENSE_ROUTE_4V10: {counts.get('OLY_DENSE_ROUTE_4V10', 0)}")
    print(f"   • RECAPTURE: {counts.get('RECAPTURE', 0)}")
    print(f"   • PASS Rate: {pass_count}/{len(results)} ({pass_count/len(results)*100:.1f}%)")
    print(f"   • Total time: {time.time()-start_total:.1f}s")
    
    # Lưu summary
    summary = {
        "version": "KMD_DEEP_V7",
        "total_images": len(results),
        "counts": counts,
        "pass_count": pass_count,
        "results": results,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    
    summary_file = os.path.join(args.out_dir, "KMD_DEEP_V7_summary.json")
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 Summary saved to: {summary_file}")
    print(f"🖼️  Debug images in: {os.path.join(args.out_dir, 'debug_v7')}")
    
    # Đánh giá Phase01
    print(f"\n🎯 PHASE01 EVALUATION:")
    if pass_count >= 5:
        print(f"   ✅ ĐẠT PHASE01: {pass_count}/16 images đạt PASS")
    else:
        print(f"   ❌ CHƯA ĐẠT: {pass_count}/16 images đạt PASS (cần ≥5)")
        print(f"   💡 Cần thêm {5-pass_count} ảnh đạt PASS")

if __name__ == "__main__":
    main()
