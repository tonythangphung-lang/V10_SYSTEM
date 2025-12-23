# KMD_DEEP_V8_main.py
import os
import sys
import json
import time
import argparse
from datetime import datetime

# Import engine
try:
    from KMD_DEEP_V8_engine import process_image_v8
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Make sure KMD_DEEP_V8_engine.py is in the same directory")
    sys.exit(1)

def process_all_images(input_dir, output_dir, focus_mode=False):
    """Xử lý tất cả ảnh"""
    print("=" * 70)
    print("🚀 KMD_DEEP_V8 - GRID-KILL EXTREME TECHNOLOGY")
    print("=" * 70)
    
    # Danh sách ảnh
    if focus_mode:
        target_images = ["IMG_001.jpg", "IMG_003.jpg", "IMG_006.jpg", 
                        "IMG_010.jpg", "IMG_014.jpg"]
        image_paths = []
        for img in target_images:
            path = os.path.join(input_dir, img)
            if os.path.exists(path):
                image_paths.append(path)
            else:
                print(f"⚠️  Not found: {img}")
        print(f"🔍 FOCUS MODE: {len(image_paths)} key images")
    else:
        # Tìm tất cả ảnh IMG_*.jpg
        image_paths = []
        for f in os.listdir(input_dir):
            if f.lower().startswith("img_") and f.lower().endswith(".jpg"):
                image_paths.append(os.path.join(input_dir, f))
        image_paths.sort()
        print(f"🌐 FULL MODE: {len(image_paths)} images")
    
    if not image_paths:
        print("❌ No images found!")
        return
    
    # Xử lý từng ảnh
    all_results = []
    start_total = time.time()
    
    for i, img_path in enumerate(image_paths, 1):
        print(f"\n{'='*60}")
        print(f"🔄 [{i}/{len(image_paths)}] Processing: {os.path.basename(img_path)}")
        
        try:
            result = process_image_v8(img_path, output_dir, debug=True)
            
            # Hiển thị kết quả
            status = "✅" if result["decision"] in ["PASS_HARD", "PASS_SOFT"] else "⚠️ "
            print(f"{status} Result:")
            print(f"   📊 OCR Confidence: {result['ocr_conf']:.3f}")
            print(f"   🔢 Digits: {result['digits']}, Ops: {result['ops']}, Eq: {result['eq']}")
            print(f"   🎯 Math Score: {result['math_score']:.3f}")
            print(f"   📝 Decision: {result['decision']}")
            print(f"   ⏱️  Time: {result['processing_time']:.2f}s")
            print(f"   🏗️  Grid %: {result['grid_percentage']:.1%}")
            
            if result["decision"] in ["PASS_HARD", "PASS_SOFT"]:
                print(f"   🎉 ĐẠT {result['decision']}!")
            
            all_results.append(result)
            
        except Exception as e:
            print(f"❌ Error processing {os.path.basename(img_path)}: {e}")
            all_results.append({
                "image_name": os.path.basename(img_path),
                "error": str(e),
                "decision": "ERROR"
            })
    
    # ========== TỔNG KẾT ==========
    total_time = time.time() - start_total
    
    print(f"\n{'='*70}")
    print("📊 FINAL SUMMARY")
    print("=" * 70)
    
    # Thống kê
    stats = {
        "PASS_HARD": 0,
        "PASS_SOFT": 0,
        "OLY_DENSE_ROUTE_4V10": 0,
        "RECAPTURE": 0,
        "ERROR": 0
    }
    
    for r in all_results:
        decision = r.get("decision", "ERROR")
        stats[decision] = stats.get(decision, 0) + 1
    
    pass_total = stats["PASS_HARD"] + stats["PASS_SOFT"]
    total_images = len(all_results)
    
    print(f"\n📈 PERFORMANCE:")
    print(f"   • Total Images: {total_images}")
    print(f"   • PASS_HARD: {stats['PASS_HARD']}")
    print(f"   • PASS_SOFT: {stats['PASS_SOFT']}")
    print(f"   • PASS Total: {pass_total}/{total_images} ({pass_total/total_images*100:.1f}%)")
    print(f"   • OLY_DENSE_ROUTE_4V10: {stats['OLY_DENSE_ROUTE_4V10']}")
    print(f"   • RECAPTURE: {stats['RECAPTURE']}")
    print(f"   • ERROR: {stats['ERROR']}")
    print(f"   • Total Time: {total_time:.1f}s")
    print(f"   • Avg Time/Image: {total_time/max(1, total_images):.1f}s")
    
    # Chi tiết từng ảnh
    print(f"\n📋 DETAILED RESULTS:")
    for r in all_results:
        name = r["image_name"]
        decision = r.get("decision", "UNKNOWN")
        conf = r.get("ocr_conf", 0)
        digits = r.get("digits", 0)
        
        if decision in ["PASS_HARD", "PASS_SOFT"]:
            print(f"   ✅ {name}: {decision} (conf={conf:.3f}, digits={digits})")
        else:
            print(f"   ⚠️  {name}: {decision} (conf={conf:.3f}, digits={digits})")
    
    # Đánh giá Phase01
    print(f"\n🎯 PHASE01 EVALUATION:")
    if pass_total >= 5:
        print(f"   🎉 ✅ ĐẠT PHASE01: {pass_total}/16 ảnh đạt PASS")
        print(f"   🚀 Tiến tới Phase02...")
    else:
        print(f"   ❌ CHƯA ĐẠT PHASE01: {pass_total}/16 ảnh đạt PASS (cần ≥5)")
        print(f"   💡 Cần cải thiện thêm {5-pass_total} ảnh")
    
    # Lưu kết quả
    summary = {
        "version": "KMD_DEEP_V8",
        "timestamp": datetime.now().isoformat(),
        "focus_mode": focus_mode,
        "total_images": total_images,
        "stats": stats,
        "pass_rate": pass_total / total_images if total_images > 0 else 0,
        "phase01_status": "PASS" if pass_total >= 5 else "FAIL",
        "processing_time_seconds": total_time,
        "results": all_results
    }
    
    summary_file = os.path.join(output_dir, "KMD_DEEP_V8_summary.json")
    with open(summary_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    
    print(f"\n💾 Full results saved to: {summary_file}")
    print(f"🖼️  Debug images in: {os.path.join(output_dir, 'debug_v8')}")
    
    return summary

def main():
    parser = argparse.ArgumentParser(description="KMD_DEEP_V8 - Grid Destruction Technology")
    parser.add_argument("--in_dir", required=True, help="Input image directory")
    parser.add_argument("--out_dir", required=True, help="Output directory")
    parser.add_argument("--focus", action="store_true", help="Focus on 5 key images only")
    args = parser.parse_args()
    
    # Kiểm tra thư mục
    if not os.path.exists(args.in_dir):
        print(f"❌ Input directory not found: {args.in_dir}")
        return
    
    # Tạo thư mục output
    os.makedirs(args.out_dir, exist_ok=True)
    
    # Chạy xử lý
    process_all_images(args.in_dir, args.out_dir, args.focus)

if __name__ == "__main__":
    main()
