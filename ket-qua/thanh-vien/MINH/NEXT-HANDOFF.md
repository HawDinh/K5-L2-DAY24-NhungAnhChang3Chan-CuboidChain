# Bàn giao nhanh các lượt kế tiếp

MINH yêu cầu ưu tiên tốc độ, dùng kết quả rà hiện có và giữ các ca chưa rõ để
phân xử. Không coi bản xuất nhanh là đạt chất lượng hoặc hoàn tất bài lab.

## L3: VU làm K2 sau khi xong K1 L1

```text
Tiếp tục với vai VU, chỉ sau khi đã Save, xuất và push K1 L1.
Fetch main mới nhất vào checkout riêng, giữ nguyên công việc chưa commit.
Đọc ket-qua/thanh-vien/MINH/L3-K1-provenance.json và snapshot r1_L3_K1.csv.
Kiểm K2 L3 tại http://localhost:8080/tasks/44/jobs/43 trên máy MINH.
K1 có 94 hộp; MINH đã duyệt 3 sửa đổi: local7295 rx=0,
local7291 occluded=1, local7334 yaw=4.611592653589793.
Ưu tiên local7291 (đáy/kích thước),7313 (vật thật sau rào),7357
(xe bị che, lệch tâm chưa chắc),7374 (Truck dài13.9m LOW_VISIBILITY).
local7353 có cờ ngược đầu nhưng camera ủng hộ giữ yaw4.75, không tự xoay.
Chỉ ghi những lỗi thực sự xác minh. Audit K2 dùng ID LOCAL của bản K1,
luot=3, nguoi_kiem=VU; ghi rõ AI hỗ trợ và điều VU xác nhận.
Sau Save, xuất nhãn thực thành ket-qua/snapshots/r1_L3_K2.csv,
ghi audit vào ket-qua/thanh-vien/VU/audit_log_r1.csv; commit/push nhánh riêng.
Báo commit và các ca chưa giải quyết để MINH tích hợp.
Không sửa L1/L2 đồng thời với tab khác; không tự tạo vòng2 hoặc số Gold.
```

## L1: VAN nhận K2 sau khi xong K1 L2 và VU bàn giao K1 L1

```text
Sau khi hoàn tất và push K1 L2, fetch commit K1 L1 của VU vào checkout riêng.
Đối chiếu snapshot r1_L1_K1.csv và audit VU, rồi kiểm K2 L1 trên
http://localhost:8080/tasks/43/jobs/42. Chờ VU kết thúc thao tác task này.
Save và xuất thực tế r1_L1_K2.csv; audit vào thư mục VAN,luot=3,
nguoi_kiem=VAN và ID theo bản K1. Commit/push và báo MINH.
Giữ ghi chú các ca chưa rõ, không ghi đã kiểm nếu mới đọc cờ script.
```

## MINH nhận K2 L2

Chờ VAN bàn giao commit có r1_L2_K1.csv và audit. Sau đó MINH kiểm tại
http://localhost:8080/tasks/45/jobs/44. Không Save job này khi VAN còn sửa.
K2 dùng ID local của K1. Bản T gốc vẫn giữ ID trên máy VU.

## Điều kiện hoàn thiện báo cáo

- Khi đủ K1/K2 của cả ba phần: gom audit không trùng và chạy script_eval,
  audit_report; số chưa đo giữ null, không thay bằng 0.
- Chốt đề xuất CR/guideline v1 sau duyệt, rồi thực hiện vòng 2 theo lịch.
- Khóa bộ v1 trước lấy mẫu QC5. Gold và ca khó/bẫy do coach cung cấp;
  không tạo số hoặc xác nhận thay coach.
- r0 L3 lịch sử còn thiếu. VAN tìm bản đã tồn tại trước lượt T; nếu không có,
  ghi thiếu và đề nghị coach chấp nhận, không sao T thành r0.
- Việc chuyển L2/L3 sang máy MINH do MINH chọn trong chat; khác quy trình
  máy tác giả của RULES.md. Ghi ngoại lệ, chưa ghi coach chấp nhận.
