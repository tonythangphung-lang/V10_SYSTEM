# TASK 25 – TRIỂN KHAI HỆ THỐNG (DEPLOYMENT CORE)

## 1. Mục tiêu
Xây cấu trúc triển khai đầu tiên cho V10:
- chạy được bản demo thực tế,
- chấm được 1 lớp 40 bài/1 lần upload,
- hỗ trợ đầy đủ pipeline 1–20.

## 2. Output
- deploy_script.sh
- system_config.yaml
- test_run_logs/
- DeploymentGuide.pdf

## 3. Thành phần
1. OCR Loader  
2. LineSeg Loader  
3. V10 Reasoning Engine  
4. Error Overlay  
5. PDF Export  
6. API Gateway  

## 4. KPI
- 40 bài / 2 phút
- Sai số chấm < 15% trong giai đoạn thử nghiệm

## 5. Tiêu chuẩn
- Không được crash
- Log bắt buộc đầy đủ
