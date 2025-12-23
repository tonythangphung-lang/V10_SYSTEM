# KMD_Deep_V6_main.py - SCRIPT CHẠY CHÍNH V6
import os
import glob
import argparse
import time
from KMD_Deep_V6_engine import process_image_v6, write_json

def main():
    ap = argparse.ArgumentParser(description="KMD_Deep_V6 - Focus on 5 key images")
    ap.add_argument("--in_dir", required=True, help=r'Example: D:\V10_SYSTEM\sample_images')
    ap.add_argument("--out_dir", required=True, help=r'Example: D:\V10_SYSTEM\PHASE01_V6_1\output_v6')
    ap.add_argument("--focus", action="store_true", help="Focus only on 5 key images")
    ap.add_argument("--all", action="store_true", help="Process all images")
    args = ap.parse_args()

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
        print(f"📋 Images: {', '.join(FOCUS_IMAGES)}")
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
        print("❌ No images found!")
        return
    
    results = []
    counts = {"PASS_HARD": 0, "PASS_SOFT": 0, "OLY_DENSE_ROUTE_4V10": 0, "RECAPTURE": 0, "SKIPPED": 0}
    
    start_time = time.time()
    
    for img_path in image_paths:
        name = os.path.basename(img_path)
        print(f"\n{'='*60}")
        print(f"🔄 Processing: {name}")
        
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
        print(f"✅ Branch: {result.get('branch', 'N/A')}")
        print(f"📊 OCR Conf: {result.get('ocr_conf', 0):.3f}")
        print(f"🔢 Digits/Ops/Eq: {result.get('digits', 0)}/{result.get('ops', 0)}/{result.get('eq', 0)}")
        print(f"🎯 Math Score: {result.get('math_score', 0):.3f}")
        print(f"📝 Decision: {decision}")
        print(f"⏱️  Time: {result.get('total_time_ms', 0):.0f}ms")
        
        if decision in ["PASS_HARD", "PASS_SOFT"]:
            print(f"🎉 SUCCESS: {name} đạt {decision}!")
    
    total_time = time.time() - start_time
    
    # Tổng kết
    print("\n" + "="*60)
    print("🚀 KMD_Deep_V6 - FINAL RESULTS")
    print("="*60)
    
    pass_count = counts["PASS_HARD"] + counts["PASS_SOFT"]
    total_processed = len(results)
    
    print(f"\n📈 SUMMARY:")
    print(f"   • Total processed: {total_processed}")
    print(f"   • PASS_HARD: {counts['PASS_HARD']}")
    print(f"   • PASS_SOFT: {counts['PASS_SOFT']}")
    print(f"   • OLY_DENSE_ROUTE_4V10: {counts['OLY_DENSE_ROUTE_4V10']}")
    print(f"   • RECAPTURE: {counts['RECAPTURE']}")
    print(f"   • PASS Rate: {pass_count}/{total_processed} ({pass_count/total_processed*100:.1f}%)")
    print(f"   • Total time: {total_time:.1f}s")
    print(f"   • Avg time/image: {total_time/max(1, total_processed):.1f}s")
    
    # Hiển thị chi tiết từng ảnh
    print(f"\n📋 DETAILED RESULTS:")
    for img in results:
        status = "✅" if img.get("decision") in ["PASS_HARD", "PASS_SOFT"] else "⚠️ "
        print(f"  {status} {img['image_name']}: {img['decision']} "
              f"(conf={img['ocr_conf']:.3f}, digits={img['digits']}, "
              f"branch={img['branch']})")
    
    # Save detailed results
    summary = {
        "version": "KMD_Deep_V6",
        "focus_mode": args.focus,
        "total_images": len(results),
        "counts": counts,
        "pass_rate": float(pass_count/total_processed) if total_processed > 0 else 0,
        "results_by_image": {r["image_name"]: r for r in results},
        "processing_time_seconds": total_time,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    
    out_json = os.path.join(out_dir, "KMD_Deep_V6_summary.json")
    write_json(out_json, summary)
    print(f"\n💾 Detailed results saved to: {out_json}")
    print(f"🖼️  Debug images in: {os.path.join(out_dir, 'debug_v6')}")

if __name__ == "__main__":
    main()
