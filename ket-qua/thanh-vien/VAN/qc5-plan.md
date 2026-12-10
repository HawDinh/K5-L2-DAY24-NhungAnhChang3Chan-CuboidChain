# Kế hoạch QC5 của Văn

Phạm vi: toàn bộ L1-L3 sau K2 vòng 2. Trạng thái: chưa lấy mẫu chính thức.

## Khóa đầu vào

Cần đủ `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, guideline v1, danh sách
frame khó do coach chỉ định, lịch vòng 2, commit và SHA256 từng snapshot.
Không thay snapshot trong khi lấy mẫu hoặc dùng nhãn tác giả làm nhãn cuối.

## Mẫu cuboid

- Dự kiến 20 hộp duy nhất mỗi L, tổng 60. Nếu phần việc ít hơn 20 hộp, phân bổ lại
  sau khi kiểm số hộp thật và vẫn giữ tối thiểu 10 mỗi L. Thiếu hộp thì Hold.
- Ưu tiên đủ tổng cộng ít nhất 6 hộp từ frame khó do coach xác nhận, tối thiểu
  1 Truck hoặc Bus nếu có và có dải trên 30 đến 50 m nếu bộ v1 có hộp ở dải này.
- Sau khi bảo đảm hạn ngạch, bốc ngẫu nhiên trong từng nhóm mẫu. Seed dự kiến
  `2026121005`, ghi lại trước khi bốc. Seed này chưa tạo ra danh sách mẫu nào.
- Mỗi hộp có khóa `(lat, frame, box_id)` duy nhất, khoảng cách tính theo tâm hộp.
  Ghi mức lỗi cao nhất đã xác minh cho mỗi hộp, không đếm nhiều lần cùng một hộp.
- Dùng Rule ID đã duyệt. Không tự đặt ID rồi mô tả như quy tắc nhóm đã chấp thuận.

## Quét E5 theo frame

| Phần việc | Frame dự kiến | Người quét theo K2 vòng 2 | Tình trạng |
| --- | --- | --- | --- |
| L1 | s01f15 | VU | Chưa quét trên v1 |
| L2 | s03f36 | VAN | Chưa quét trên v1 |
| L3 | s02f07 | MINH | Chưa quét trên v1 |

Frame dự kiến phục vụ kiểm phủ, chưa phải danh sách frame khó/bẫy của coach.
Quét cả vùng ít hoặc không có hộp, so camera với LiDAR để tìm vật chưa được gán.
Ghi mọi frame đã quét và ca chờ phân xử vào `qc5-frames.csv`.

## Ghi nhận và quyết định

`qc5.csv` và `qc5-frames.csv` hiện chỉ có tiêu đề. Chỉ thêm dòng sau khi kiểm thực.
E5 đủ điều kiện gán nhãn ở khoảng cách không quá 30 m là lỗi nặng, trên 30 đến
50 m là lỗi chính. Có E5 nặng xác minh thì Rework dù mẫu hộp đạt.
Thiếu mẫu, quét chưa đủ hoặc còn mơ hồ thì Hold. Khi đủ dữ liệu, tính tỷ lệ lỗi
chính bằng số hộp có lỗi chính chia số hộp đã kiểm; không dùng số frame làm mẫu số.

Người tổng hợp không tự đóng vai những người kiểm khác hoặc ghi thay kết quả Gold.
