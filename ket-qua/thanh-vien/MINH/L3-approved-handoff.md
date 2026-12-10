> Cập nhật thay thế hướng dẫn chờ đồng bộ trước đây: MINH đã chọn tiếp tục local và yêu cầu chốt nhanh K1. Đã đọc lại API và xuất `snapshots/r1_L3_K1.csv` từ task44/job43, 94 hộp; audit K1 nằm tại `thanh-vien/MINH/audit_log_r1.csv`. Task online không đổi. Đây là K1 local có ngoại lệ quy trình được ghi trong `L3-K1-provenance.json`, chưa phải xác nhận coach hay đạt chất lượng. VU tiếp tục K2 trên task44 sau khi xong K1 L1; xem `NEXT-HANDOFF.md`.

# Bàn giao kết quả L3 đã được MINH duyệt

Đã áp dụng trên CVAT local task 44/job 43:

| Frame | ID nguồn online | ID bản sao local | Thay đổi đã lưu |
| --- | --- | --- | --- |
| s01f27 | 2013981746 | 7295 | rx 0,03 → 0 |
| s01f27 | 2013981742 | 7291 | occluded 0 → 1 |
| s02f42 | 2013981786 | 7334 | yaw 1,47 → 4,611592653589793 rad |

API đọc lại xác nhận đúng ba trường thay đổi, không thêm/xóa hộp, vẫn 94 cuboid.
Mọi trường còn lại giữ nguyên. Bản rollback đầy đủ nằm trong local/ trên máy MINH.

Tệp bàn giao: `L3-local-approved.csv` giữ ID local và cột `source_server_id` để
đối chiếu task của VAN; `L3-review-proposals.json` ghi giá trị cũ/mới và trạng thái
đã duyệt; `L3-local-approved-audit.csv` ghi hai lỗi E1/E8 đã xử lý trên bản sao.
Đây chưa phải audit nhóm hay snapshot K1 của task online.

## Việc tiếp theo

1. VAN đối chiếu các source_server_id trên task online 2827260/job 4813559 và thống nhất với MINH cách nhận kết quả bản sao. Tài khoản online của MINH hiện chưa được cấp quyền job này.
2. Sau khi áp dụng/xác nhận trên task gốc hoặc được coach/nhóm chấp nhận quy trình bản sao, xuất snapshot đúng mốc K1 với provenance rõ, rồi VU kiểm K2 L3. Không đổi tên CSV local thành K1 online khi chưa đồng bộ.
3. Giữ các ca 7313, 7357 và Truck 7374 trong danh sách phân xử; chưa tự đổi chiều dài 13,9 m. Ca 7291 còn nghi vấn hình học, dù thuộc tính che khuất đã sửa.
4. L1 chờ VU K1 rồi VAN K2. L2 chờ VAN K1 rồi MINH K2. Chỉ đo toàn vòng sau khi đủ snapshot và audit thực tế.

Chưa gửi tin nhắn thay người dùng. Không ghi Release hoặc hoàn tất vòng 1.
