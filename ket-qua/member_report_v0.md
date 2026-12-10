# Báo cáo điểm yếu v0 - NhungAnhChang3Chan

Nguồn: audit_log_r1.csv có10 dòng có mã. Đây là audit rà nhanh có giới hạn, chưa phải Gold. Dòng quyết định thao tác chưa phân loại và sửa bổ sung MINH sau K2 được giữ riêng. Hai dòng nguồn PL không tính như lỗi mới của tác giả trong bảng1.

## Bảng 1 - Mã lỗi theo tác giả, chỉ nguồn T

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MINH | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 | 4 |
| VU | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| VAN | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 4 |

## Bảng 2 - Lỗi nguồn T/PL còn sau K1, do K2 ghi nhận

| Người K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| MINH | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 2 | Chưa đối chiếu Gold |
| VU | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | 3 | Chưa đối chiếu Gold |
| VAN | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Chưa đối chiếu Gold |

Số0 chỉ có nghĩa chưa có dòng mã lỗi tương ứng trong audit hiện có; không chứng minh thành viên hoặc nhãn không còn lỗi. E3 chiều dài Truck7374 là quyết định giữ giá trị của VU, chưa có phép đo toàn thân. Không dùng bảng này để xếp hạng.

## Đề xuất mục tiêu vòng 2 - thành viên cần xác nhận trong file riêng

| Thành viên | Căn cứ đang có | Hành động đề xuất | Chỉ số cần kiểm |
| --- | --- | --- | --- |
| MINH |3 E5 của L1 trong audit;2 ca L3 nguồnT còn sauK1 | Quét vùng có và không có hộp trên đủ6 frameL1; đối chiếu camera/LiDAR, không chỉ chạy cờ | Ghi6/6 frame đã quét; không còn E5 nặng đã xác minh khi K2/QC |
| VU |3 hộp L2 đã xóa được MINH duyệt khôi phục; audit nguồnT của VU chưa đủ mã để thống kê hình học | Rà7451/7452/7453, ghi lý do giữ/sửa; khi đổi kích thước kiểm lại vị trí và điểm thân |3/3ca có kết luận; không làm rơi vật thật chỉ để hết cờ |
| VAN | L3 cóE1/E3/E6/E8 nguồnT; hình học phần khuất còn hạn chế | Rà đầu/đuôi và occluded trên camera; ca thiếu đuôi giữ ghi chú phân xử |6/6 frameT L3 có ghi nhận; không có sửa chỉ theo cờ script |

Các mục tiêu trên do MINH/AI chuẩn bị để thành viên xem, chưa ghi từng người đã tự chọn hoặc ký xác nhận.

## Đề xuất CR

CR-MINH-01: hướng theo camera; CR-MINH-02: nền cục bộ; CR-MINH-03: kiểm mặt quan sát được sau đổi kích thước. Cả3 đang cho_duyet, chưa có coach xác nhận. Xem cr_form.csv và guideline_v1.md.

## Nguồn bắt đầu vòng 2

Bộ sau phân xử: L1=57,L2=65,L3=93, tổng215 hộp. Sửa bổ sung đã được MINH duyệt nhưng chưa phải lượt T/K1/K2 vòng 2. Xem round2-baselines.json và round2-handoff.md.
