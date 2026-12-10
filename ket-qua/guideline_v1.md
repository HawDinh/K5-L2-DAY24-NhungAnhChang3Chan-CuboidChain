# Guideline v1 - bản làm việc vòng 2 - NhungAnhChang3Chan

Ngày chuẩn bị:11/12/2026. MINH tổng hợp, VU rà với vai guideline owner.
**Phần hiệu lực hiện tại giữ nguyên v0; CR-MINH-01..03 đang cho_duyet.**
MINH đã duyệt các sửa nhãn vòng 1, chưa có xác nhận coach duyệt các CR đổi quy tắc.
Theo mục 8.4 của tài liệu lab, mục có CR chờ duyệt tiếp tục dùng quy tắc v0.
Chưa ghi đạt yêu cầu coach duyệt≥1CR của T5. Khi nhận phản hồi thật, cập nhật
cr_form.csv và changelog rồi mới áp dụng nội dung CR được duyệt.

## Quy tắc đang có hiệu lực

- Shape, không Track/Tag; rx=ry=0; tâm ngang≤50m. Chỉ5lớp
  Car/Truck/Bus/Pedestrian/Cyclist. Giữ đơn vị m và yaw rad trong CSV.

| Rule ID | Quy định v0 tiếp tục áp dụng |
| --- | --- |
| R-NAC-01 | Chỉ vẽ khi nhìn thấy≥15-20% thể tích vật hoặc≥5 điểm LiDAR kèm camera nhận diện rõ. Bị che≥15% đặtoccluded=1, dưới15% đặt0; LOW_VISIBILITY thiếu căn cứ thì phân xử. |
| R-NAC-02 | Chuẩn≥5 điểm trong hộp. Ít hơn5 chỉ giữ khi camera xác nhận vật thật trong50m và đủ căn cứ kích thước; không đủ thì xử lý hộp ma. |
| R-NAC-03 | Đầu+X theo đầu xe/mặt hoặc chiều di chuyển. Đạt khi lệchyaw≤30°;30-90° làE1 chính;>90° làE1 nặng. Xem camera để phân biệt đầu/đuôi. |
| R-NAC-04 | Đáy cách mặt đường thực≤0,30m; tâm không lệch quá0,30m so cụm điểm thuộc vật. Kích thước theo Bảng 4.3±15% của từng lớp. Không coi percentile nền là Gold. |
| R-NAC-05 | Car gồm xe con/SUV/minivan/van chở người. Truck gồm bán tải/van hàng/xe tải/đầu kéo/xe công trình; rơ-moóc tách riêng. Bus10-18,5m. Cyclist là người+xe có người lái; người dắt xe làPedestrian, xe dựng không người không gánCyclist. |
| R-NAC-06 | Mỗi vật1hộp. Hai hộp cùng lớp BEV-IoU≥0,80 và giao chiều cao≥50% cần kiểm trùng; không vẽ lên cây/rào/đất/cột. |

| Mã | Nội dung | Mức v0 |
| --- | --- | --- |
| E1 | Sai hướng | lệch30-90°:chinh;>90°:nang |
| E2 | Sai đáy>0,30m | chinh |
| E3 | Sai kích thước>15% hoặc ngoài Bảng 4.3±15% | chinh |
| E4 | Sai lớp | Pedestrian↔Cyclist:nang;Car/Truck/Bus:chinh |
| E5 | Thiếu vật đủ điều kiện trong50m | tâm≤30m:nang;>30-50m:chinh |
| E6 | Hộp ma/trùng | chinh |
| E7 | Lệch tâm>0,30m | chinh |
| E8 | Saioccluded so với ngưỡng v0 | nhe |

## Changelog và đề xuất chưa áp dụng

| CR | Quy tắc | Đề xuất | Bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| CR-MINH-01 | R-NAC-03 | Ghi camera nhìn rõ đầu/đuôi trước khi xoay cờR_REVERSE; không có bằng chứng thì giữ phân xử. | L1#7223 vàL3#7353 hướng hiện tại phù hợp camera dù có cờ. | cho_duyet |
| CR-MINH-02 | R-NAC-04 | Thêm cổng xác minh nền cục bộ:≥12ô0,5m đồng thuận sai số≤0,10m, slope≤0,20; thiếu điều kiện thì không sửa chỉ theoR_DAY. | L1#7197/#7201 fit cho chênh0,278/0,272m; L3#7291 chỉ1ô nền đủ mẫu. | cho_duyet |
| CR-MINH-03 | R-NAC-01/04 | Khi đổi kích thước vật bị che, kiểm lại mặt quan sát được và số điểm trước/sau; không xóa vật thật chỉ để hết cờ. | Truck7374 rút13,9→7m giữ tâm còn0điểm; dịch tâm giữ mặt trước có2910điểm. | cho_duyet |

Đây là đề xuất bổ sung cổng kiểm, chưa phải quy tắc mới đã duyệt. Không chuyển
quyết định giữ Bus10,2m hoặc Truck7m của thành viên thành số đo toàn thân/Gold.
Ca chưa rõ vì CR chờ duyệt: ghi ambiguous_pending=yes khi vào mẫuQC5.

## Lưu và bàn giao vòng 2

Đầu vào là r1_L*_POST_REVIEW.csv, không phải K2 cũ. Kiểm đúng task/frame/ID,
Save rồi đọc lại/xuất r2_L*_T/K1/K2.csv sau từng lượt thật. Audit K1 dùng ID
bảnT, K2 dùng ID bảnK1; dòng quyết định thao tác chưa phân loại lỗi giữ riêng.
Không coi AI rà là thành viên đã xác nhận độc lập. Còn ca mơ hồ thì HOLD.
