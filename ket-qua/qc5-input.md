> Phiên bản nhãn chuẩn bị QC5 được chốt tại commit **[7c39eb6](https://github.com/HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain/commit/7c39eb6287493cdb432dd4d4089ff123c789b027)**. Kiểm đúng hashes trong qc5-input-manifest.json; chưa thực hiện QC5 hoặc ký chất lượng.

# Phiên bản đầu vào chuẩn bị QC5

Bộ nhãn sau Minh duyệt G1/G2/O1 đã xuất từ CVAT, gồm **205 hộp trên 18 frame**.
Commit chứa bộ dữ liệu, SHA256 và cấu hình đi kèm được chốt trong
`qc5-input-manifest.json`. Đây là chốt phiên bản nhãn để chuẩn bị kiểm;
**chưa thực hiện QC5, chưa ký đạt chất lượng hoặc Release**.

| Phần | Task/job máy Minh | Snapshot được chọn | Hộp |
| --- | --- | --- | ---: |
| L1 | 43/42 | snapshots/r2_L1_POST_REVIEW.csv | 48 |
| L2 | 45/44 | snapshots/r2_L2_POST_REVIEW.csv | 65 |
| L3 | 44/43 | snapshots/r2_L3_POST_REVIEW.csv | 92 |

Đọc cùng `guideline_v1.md`, `schedule_r2.csv`, `frames.txt` và manifest.
Phần có hiệu lực của guideline vẫn là v0 tại các mục có CR chờ coach duyệt.
L3 được xuất lại từ server nhưng không sửa nhãn hoặc ghi thêm lượt kiểm.

## Xử lý các mốc cũ

K2 và PRE_QC_CONFIRM giữ nguyên làm lịch sử. Văn `a6910c3` chốt giữ xóa
#7244, #7245, #7279 và giữ hình học #7392 ở mốc trước G1/O1. Minh sau đó duyệt
#7392 dài 0,8 m và occluded = 1; #7243 có L = 0,6 m, W = 0,7 m.
Không nhập bản cũ đè lên CVAT hoặc ghi Văn đã xác nhận hình học mới.
Các sửa bổ sung có log riêng của Minh, không trộn vào audit vòng 2.

## Khi bắt đầu lấy mẫu

1. Fetch đúng commit trong manifest và kiểm hashes. Nếu CVAT hoặc guideline
   đã đổi, đối chiếu và lập phiên bản mới trước khi lấy mẫu, không sửa âm thầm
   đầu vào của cùng một lượt QC.
2. Nhận coach duyệt CR, frame khó/bẫy và cách xử lý các ngoại lệ còn thiếu.
   Chưa có frame khó thì không tự chọn frame rồi mô tả như coach chỉ định.
3. Theo kế hoạch đã có: lấy ít nhất 60 cuboid duy nhất, ít nhất 10 mỗi L,
   có ít nhất 6 hộp từ frame khó coach chỉ định; đủ hạn ngạch Truck/Bus và
   dải trên 30–50 m nếu có. Seed đề xuất giữ `2026121005`, chưa lấy mẫu.
4. Quét frame tìm E5, ghi kết quả kiểm thật vào `qc5.csv` và `qc5-frames.csv`.
   Mười ba cờ script hiện tại chỉ là ứng viên, không tự điền thành lỗi QC.
5. Dùng Gold coach công bố để đối chiếu đúng phiên bản; không tạo số Gold,
   không coi các quyết định giữ hoặc việc hết cờ là Gold.

Hai CSV QC hiện chưa có dữ liệu kiểm. Coach duyệt CR, frame khó/bẫy, Gold,
r0 L3 lịch sử và chấp nhận ngoại lệ quy trình vẫn chưa được cung cấp.
Trạng thái nghiệm thu tiếp tục **HOLD**.
