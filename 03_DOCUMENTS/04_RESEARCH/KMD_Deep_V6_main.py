# KMD_Deep_V6_main.py - SCRIPT CHẠY CHÍNH V6
import os
import glob
import argparse
import time
import sys

# Thêm thư mục hiện tại vào path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from KMD_Deep_V6_engine import process_image_v6, write_json, PYWT_AVAILABLE

def install_missing_packages():
    """Kiểm tra và đề xuất cài đặt package bị thiếu"""
    missing = []
    
    try:
        import cv2
    except ImportError:
        missing.append("opencv-python")
    
    try:
        import numpy as np
    except ImportError:
        missing.append("numpy")
    
    if not PYWT_AVAILABLE:
        missing.append("PyWavelets")
    
    try:
        import pytesseract
    except ImportError:
        missing.append("pytesseract")
    
    if missing:
        print("⚠️  Missing packages detected:")
        for pkg in missing:
            print(f"   • {pkg}")
        print("\n💡 Install with: pip install", " ".join(missing))
        print("   Or: pip install -r KMD_Deep_V6_requirements.txt")
        return False
    return True

def main():
    ap = argparse.ArgumentParser(description="KMD_Deep_V6 - Advanced Grid Removal")
    ap.add_argument("--in_dir", required=True, help=r'Example: D:\V10_SYSTEM\sample_images')
    ap.add_argument("--out_dir", required=True, help=r'Example: D:\V10_SYSTEM\PHASE01_V6_1\output_v6')
    ap.add_argument("--focus", action="store_true", help="Focus only on 5 key images")
    ap.add_argument("--all", action="store_true", help="Process all images")
    ap.add_argument("--skip_check", action="store_true", help="Skip package check")  # THÊM DÒNG NÀY
    args = ap.parse_args()

    # Kiểm tra package
    if not args.skip_check:
        if not install_missing_packages():
            print("\n⏳ Running with limited features...")
            print("   Some branches may be disabled.")
    
    in_dir = args.in_dir
    out_dir = args.out_dir
    os.makedirs(out_dir, exist_ok=True)
    
    # 5 ảnh trọng điểm cần đột phá
    FOCUS_IMAGES = ["IMG_001.jpg", "IMG_003.jpg", "IMG_006.jpg", 
                    "IMG_010.jpg", "IMG_014.jpg"]
    
    if args.focus:
        image_paths = [os.path.join(in_dir, img) for img in FOCUS_IMAGES 
                      if os.path.exists(os.path.join(in_dir, img))]
        print(f"⚡ FOCUS MODE: Processing {len(image_paths)} key images")
        print(f"📋 Images: {', '.join([os.path.basename(p) for p in image_paths])}")
    elif args.all:
        pattern = os.path.join(in_dir, "IMG_*.jpg")
        image_paths = sorted(glob.glob(pattern))
        print(f"🌐 FULL MODE: Processing all {len(image_paths)} images")
    else:
        # Mặc định: focus mode
        image_paths = [os.path.join(in_dir, img) for img in FOCUS_IMAGES 
                      if os.path.exists(os.path.join(in_dir, img))]
        print(f"⚡ DEFAULT FOCUS MODE: Processing {len(image_paths)} key images")
    
    if not image_paths:
        print("❌ No images found in:", in_dir)
        print("   Check if images exist: IMG_001.jpg, IMG_002.jpg, etc.")
        return
    
    results = []
    counts = {"PASS_HARD": 0, "PASS_SOFT": 0, "OLY_DENSE_ROUTE_4V10": 0, 
              "RECAPTURE": 0, "SKIPPED": 0}
    
    start_time = time.time()
    
    for i, img_path in enumerate(image_paths, 1):
        name = os.path.basename(img_path)
        print(f"\n{'='*60}")
        print(f"🔄 [{i}/{len(image_paths)}] Processing: {name}")
        
        result = process_image_v6(
            img_path, 
            out_dir=out_dir,
            focus_images=FOCUS_IMAGES if args.focus else None,
            debug=True
        )
        
        decision = result.get("decision", "UNKNOWN")
        counts[decision] = counts.get(decision, 0) + 1
        
        results.append(result)
        
        # Hiển thị kết quả chi tiết
        branch_desc = result.get('branch_description', '')
        print(f"✅ Best Branch: {result.get('branch', 'N/A')} ({branch_desc})")
        print(f"📊 OCR Confidence: {result.get('ocr_conf', 0):.3f}")
        print(f"🔢 Digits/Operators/Equals: {result.get('digits', 0)}/{result.get('ops', 0)}/{result.get('eq', 0)}")
        print(f"🎯 Math Score: {result.get('math_score', 0):.3f}")
        print(f"📝 Decision: {decision}")
        print(f"⏱️  Processing Time: {result.get('total_time_ms', 0):.0f}ms")
        
        if decision in ["PASS_HARD", "PASS_SOFT"]:
            print(f"🎉 SUCCESS: {name} đạt {decision}!")
        elif decision == "OLY_DENSE_ROUTE_4V10":
            print(f"⚠️  NEEDS ROUTE_4V10: Grid too dense, needs special handling")
    
    total_time = time.time() - start_time
    
    # Tổng kết
    print("\n" + "="*60)
    print("🚀 KMD_Deep_V6 - FINAL RESULTS")
    print("="*60)
    
    pass_count = counts["PASS_HARD"] + counts["PASS_SOFT"]
    total_processed = len(results)
    
    print(f"\n📈 SUMMARY:")
    print(f"   • Total Images Processed: {total_processed}")
    print(f"   • PASS_HARD (conf≥0.22): {counts['PASS_HARD']}")
    print(f"   • PASS_SOFT (conf≥0.12): {counts['PASS_SOFT']}")
    print(f"   • OLY_DENSE_ROUTE_4V10: {counts['OLY_DENSE_ROUTE_4V10']}")
    print(f"   • RECAPTURE: {counts['RECAPTURE']}")
    print(f"   • PASS Rate: {pass_count}/{total_processed} ({pass_count/max(1, total_processed)*100:.1f}%)")
    print(f"   • Total Time: {total_time:.1f}s")
    print(f"   • Avg Time per Image: {total_time/max(1, total_processed):.1f}s")
    
    # Hiển thị chi tiết từng ảnh
    print(f"\n📋 DETAILED RESULTS:")
    for img in results:
        status = "✅" if img.get("decision") in ["PASS_HARD", "PASS_SOFT"] else "⚠️ "
        branch_info = f"({img.get('branch_description', '')})" if img.get('branch_description') else ""
        print(f"  {status} {img['image_name']}: {img['decision']} "
              f"[conf={img['ocr_conf']:.3f}, digits={img['digits']}, "
              f"branch={img['branch']}{branch_info}]")
    
    # Đánh giá Phase01
    print(f"\n🎯 PHASE01 EVALUATION:")
    if pass_count >= 5:
        print(f"   ✅ ĐẠT PHASE01: {pass_count}/16 images đạt PASS (≥5/16 required)")
    else:
        print(f"   ❌ CHƯA ĐẠT PHASE01: {pass_count}/16 images đạt PASS (need ≥5/16)")
        print(f"   💡 Recommended action: Analyze OLY_DENSE_ROUTE_4V10 images")
    
    # Save detailed results
    summary = {
        "version": "KMD_Deep_V6",
        "focus_mode": args.focus,
        "total_images": len(results),
        "counts": counts,
        "pass_rate": float(pass_count/total_processed) if total_processed > 0 else 0,
        "phase01_status": "PASS" if pass_count >= 5 else "FAIL",
        "results_by_image": {r["image_name"]: r for r in results},
        "processing_time_seconds": total_time,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "system_info": {
            "pywavelets_available": PYWT_AVAILABLE,
            "pytesseract_available": pytesseract is not None
        }
    }
    
    out_json = os.path.join(out_dir, "KMD_Deep_V6_summary.json")
    write_json(out_json, summary)
    print(f"\n💾 Detailed results saved to: {out_json}")
    print(f"🖼️  Debug images in: {os.path.join(out_dir, 'debug_v6')}")

if __name__ == "__main__":
    main()
