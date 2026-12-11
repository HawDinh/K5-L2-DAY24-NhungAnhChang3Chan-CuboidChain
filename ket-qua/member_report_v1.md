> Hiện tại: đã Save phiếu Minh duyệt, xuất203hộp (48/65/90),6occluded+2xóa; các thao tác giữ đã đóng. qc5.csv có60mẫu,3frame; GoldN/A, HOLD. Xem completion-status.md và qc5-current-input-manifest.json. Các đoạn dưới giữ lịch sử.

> Đã áp dụng G1/G2/O1 sau Minh duyệt và tích hợp Văn a6910c3. Nhãn đang dùng là bộ POST_REVIEW 48/65/92 hộp; [bản sau sửa](post-review-summary.md). Các bảng audit bên dưới vẫn chỉ phản ánh lượt vòng 2, không trộn sửa bổ sung.

# Báo cáo điểm yếu v1 — audit vòng 2

Ngày tổng hợp: 11/12/2026. Nguồn: audit_log_r2.csv, 17 dòng có mã, các snapshot
vòng 2 và round2-final-verification.json. Nhóm rà bằng chứng và chốt các quyết định
được ghi trong hồ sơ; số liệu audit không thay cho Gold hoặc ký đạt toàn task.

Các thành viên trực tiếp xem bằng chứng và quyết định giữ, sửa, xóa nhãn; AI hỗ trợ phân tích và thực thi thay đổi đã duyệt.

## Bảng 1 — lỗi nguồn T theo tác giả được giao

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MINH | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VU | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 8 | 9 |
| VAN | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 6 | 7 |

Một E5 nguồn K1 không tính như lỗi tác giả Minh: người cũ #7446 có ở T nhưng
bị xóa trong K1, sau Minh duyệt đã khôi phục thành #7454 ở K2. Có 16 dòng nguồn
T và một dòng nguồn K1. Các thao tác xóa chưa phân loại của Văn giữ riêng.

## Bảng 2 — lỗi còn sau K1 và lỗi tạo trong K1

| K1 theo lịch | E4 còn sót | E6 còn sót | E8 còn sót | Tổng nguồn T/PL còn sót | Ghi nhận lỗi nguồn K1 |
| --- | ---: | ---: | ---: | ---: | --- |
| MINH | 1 | 0 | 1 | 2 | 0 dòng hiện có |
| VU | 0 | 1 | 6 | 7 | 0 dòng hiện có |
| VAN | 0 | 0 | 0 | 0 | 1 E5 nặng, đã khôi phục #7454 sau Minh duyệt |

Số 0 nghĩa là chưa có dòng lỗi tương ứng, không chứng minh đã hết lỗi. Phạm vi
rà và người thực sự xác nhận nằm trong provenance/handoff; không dùng bảng
xếp hạng thành viên hoặc suy diễn phạm vi kiểm ngoài nhật ký.

## Kết quả và mục tiêu tiếp theo

- **L1: 51 → 47 → 48 hộp.** Đã khôi phục #7454. Văn chốt giữ xóa #7244,
  #7245, #7279 tại a6910c3; quyết định này không tự chứng nhận E5/E6.
  Sau K2, Minh duyệt #7243 L = 0,6 m, W = 0,7 m; z/H giữ nguyên vì chân khuất.
- **L2: 65 → 65 → 65 hộp.** Minh sửa bảy cờ occluded; Văn sửa #7377 và
  #7392, đóng tám quyết định. Văn giữ hình học cũ trong PRE_QC_CONFIRM;
  sau đó Minh duyệt G1/O1: #7392 L = 0,8 m, occluded = 1, giữ lớp Pedestrian.
  Cờ E3 đã hết; chân/toàn thân và đuôi Truck #7453 vẫn có giới hạn bằng chứng.
- **L3: 93 → 93 → 92 hộp.** Minh duyệt xóa cây #7326 và bật sáu cờ occluded.
  Giữ yaw #7353, tâm #7357, Truck #7374 dài 7 m và tâm đã sửa; bằng chứng
  về nền/đuôi ở các ca khuất còn hạn chế.

Script so được 16 lỗi trên sáu snapshot trước sửa, một E5 ngoài mẫu, 28 cờ,
0 khớp. Recall/precision tối thiểu bằng 0 trên audit này, không phải độ chính
xác nhãn. Ưu tiên camera/LiDAR để rà thuộc tính, lớp và cây có nhiều điểm mà
sáu luật chưa bắt. K2 lịch sử có 15 cờ; POST_REVIEW sau Minh duyệt còn 13 cờ
ứng viên (8/2/3). Không trộn thay đổi bổ sung vào audit vòng 2 của Vũ/Văn.

Không dùng tổng lỗi hai vòng làm tỷ lệ cải thiện vì phạm vi rà và khả năng quan
sát khác nhau; chưa có cùng bộ Gold để đo. Chưa ghi thành viên tự xác nhận mục
tiêu nếu chưa có xác nhận thật.

## CR, QC5 và Gold

Ba CR vẫn chờ duyệt; guideline v1 tiếp tục phần hiệu lực v0. Đủ chín snapshot
vòng 2 và bộ POST_REVIEW 205 hộp sau sửa đã chốt phiên bản đầu vào chuẩn bị QC,
nhưng chưa ký chất lượng, chưa có 60 mẫu QC, frame khó
coach chỉ định hoặc Gold; r0 L3 lịch sử còn thiếu. Giữ **HOLD**, chưa ký Release.
Xem round2-integration.md để lấy mốc/hashes và thứ tự hoàn thành.
