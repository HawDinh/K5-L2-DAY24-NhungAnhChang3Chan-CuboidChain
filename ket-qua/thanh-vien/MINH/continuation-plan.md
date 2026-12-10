> Cập nhật thay thế hướng dẫn chờ đồng bộ trước đây: MINH đã chọn tiếp tục local và yêu cầu chốt nhanh K1. Đã đọc lại API và xuất `snapshots/r1_L3_K1.csv` từ task44/job43, 94 hộp; audit K1 nằm tại `thanh-vien/MINH/audit_log_r1.csv`. Task online không đổi. Đây là K1 local có ngoại lệ quy trình được ghi trong `L3-K1-provenance.json`, chưa phải xác nhận coach hay đạt chất lượng. VU tiếp tục K2 trên task44 sau khi xong K1 L1; xem `NEXT-HANDOFF.md`.

# Tiếp tục lab với AI hỗ trợ trên máy MINH

Yêu cầu của MINH: VU dùng cùng máy, nhờ AI tự kiểm và triển khai phần tiếp theo.
Nguồn thực hiện phải ghi AI hỗ trợ MINH, không tự ký tên VU hoặc ghi đã có hai
lượt kiểm độc lập. Cùng máy không tự chứng minh người có tên trong lịch đã kiểm.

## Đã có và có thể dùng ngay

- L1 T 58 hộp; L2 T 70 hộp; L3 T 94 hộp.
- 6 luật checks.py chạy được và 18 ca test tự tạo đạt.
- L3 bản sao task 44/job 43: MINH đã duyệt 3 sửa đổi, API lưu/đọc lại xác nhận 94 hộp. Có bản xuất, audit hỗ trợ và bảng ID đối chiếu.
- L3 còn 5 cờ; #7353 đã được đề xuất giữ hướng theo camera, #7374 thiếu căn cứ chiều dài, các ca khác giữ phân xử như báo cáo chi tiết. Không biến 5 cờ thành 5 lỗi thật.
- Đã chuẩn bị ba đề xuất thay đổi quy tắc và guideline v1 nháp trong thư mục này. Các đề xuất đều chờ duyệt, chưa thay thế guideline nhóm.

## Các việc chưa thể tạo thay bằng tệp giả

1. Nhóm xác nhận chọn task L3 local làm nguồn làm việc tiếp theo hay đồng bộ 3 sửa đổi về task online của VAN. Giữ cả source ID và local ID, không gán nhãn nhầm vì ID đổi.
2. Chốt các lượt kiểm thật và người thực hiện: L1 VU K1/VAN K2; L2 VAN K1/MINH K2; L3 MINH K1/VU K2. Nếu coach cho phép AI thay vai, ghi rõ thay đổi quy trình và nguồn kiểm thay vì tự ghi VU đã kiểm.
3. L2 hiện trên máy VU; cùng làm trên máy MINH không làm task local của VU tự xuất hiện ở đây. Cần truy cập máy tác giả hoặc thống nhất cách chuyển hợp lệ trước khi sửa/xuất.
4. Tìm r0 L3 đã tồn tại trước lượt tác giả nếu có. Nếu không có, ghi thiếu và xin coach chấp nhận hồ sơ thiếu; không sinh r0 ngược từ T.
5. Chưa có Gold coach công bố, không thể tính hoặc điền F1 thật. Exit ticket do từng thành viên làm.

## Bộ chạy sẵn

Tại gốc repo:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/completion_preflight.py
```

Đọc `ket-qua/completion_status.json` để thấy đúng tệp thiếu theo từng checkpoint.
Khi đã hoàn thành vòng 1 thật, gom audit đúng nguồn rồi chạy:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/completion_preflight.py --run-round1-reports --data-vf "C:\Users\ADMIN\Downloads\Data-VF\Data-VF"
```

Lệnh từ chối tạo chỉ số nếu checkpoint vòng 1 còn thiếu. Khi đủ, lệnh chạy
script_eval và audit_report. Công cụ không tự duyệt guideline, không công nhận
lượt kiểm của người không tham gia và không tự ký Release.

## Sau khi đủ vòng 1

VU/nhóm dùng báo cáo audit viết member_report_v0 và mục tiêu cá nhân; xem ba
đề xuất nháp, chỉ chuyển thành cr_form/guideline_v1 chính thức sau duyệt. Chạy
vòng 2 theo schedule_r2, xuất từng T/K1/K2 sau mỗi lượt và đo lại. Khóa v1 rồi
mới lấy mẫu QC5 theo kế hoạch của VAN; hoàn thiện member_report_v1, Gold và PDF.
Giữ Hold trong lúc thiếu snapshot hoặc còn ca chưa đủ bằng chứng.
