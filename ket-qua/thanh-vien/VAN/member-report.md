# Báo cáo phần Văn và mục tiêu lượt sau

## Việc đã làm và bằng chứng

Văn phụ trách tác giả L3, tổng hợp QC5, báo cáo Gold và trình bày. Task online
2827260, job 4813559 hiện có 96 hộp sau tự kiểm. Một cặp hộp trùng ở `s01f27` đã
giảm thành một hộp, và hộp gốc #1 đã được căn lại kích thước theo view và camera.
Chi tiết ở `self-review.csv`. Đây là tự kiểm tác giả, chưa phải audit K1/K2.

## Phân biệt các bộ đầu vào model

| Frame | Model gốc đã dùng hỗ trợ tạo nhãn | Tái chạy cấu hình chung của Minh | Số hộp CVAT sau tự kiểm |
| --- | ---: | ---: | ---: |
| s01f27 | 29 | 20 | 20 |
| s02f07 | 31 | 24 | 32 |
| s02f42 | 37 | 14 | 9 |
| s03f24 | 35 | 12 | 8 |
| s04f10 | 20 | 18 | 16 |
| s05f01 | 34 | 28 | 11 |
| Tổng | 186 | 116 | 96 |

Model gốc dùng `score_thr=0.1`, `min_points=0`; cấu hình chung ở
`ket-qua/prelabel_config.json` dùng `score_thr=0.4`, `min_points=5`. Các tham số
khác giữ theo tệp cấu hình. Cấu hình chung chỉ xuất hiện trong repo cập nhật sau
lượt tạo nhãn L3, nên lần tái chạy 116 ứng viên dùng để đối chiếu, không nạp đè
task hoặc tạo lại lịch sử r0. Cả hai lần chạy chỉ dùng BIN/camera/calib, không có Gold.

Lần tái chạy cấu hình chung cho ra 98 Car, 17 Cyclist và 1 Pedestrian, chưa có
Truck/Bus. Bản tạo nhãn đã nhập gồm 68 Car, 2 Truck, 4 Bus, 4 Cyclist và 18
Pedestrian. Cơ cấu này dựa vào đối chiếu camera/LiDAR, chưa phải lớp đúng theo Gold.
Sau sửa trùng giữ hộp Car gốc thay hộp Car mới, nên tổng cơ cấu không đổi.

Không lấy 186 trừ 96 để báo số xóa, không tính accept/edit/delete/missed hoặc chi
phí sửa từ bảng này: thiếu r0 CVAT và phép nối ID giữa các phiên bản. Không so hai
cấu hình khác nhau rồi gọi đó là mức cải thiện giữa vòng 1 và vòng 2.

## Điểm yếu có bằng chứng và hành động

- Điểm yếu: khi bổ sung nhãn bằng Append, một hộp mới trùng hộp người dùng đã vẽ.
  Bằng chứng: cặp #1/#2 trên xe trắng phía trước ở `s01f27`, đã xác nhận bằng ẩn/hiện.
- Hành động: kiểm vật đã có hộp trước khi thêm, rà cặp chồng nhau bằng mắt và thử
  luật `rule_duplicate`; đối chiếu cả camera và ba góc chiếu trước khi lưu.
- Mục tiêu cho lượt tác giả tiếp theo: không còn cặp gần trùng đã xác minh khi
  bàn giao, và mọi cờ nghi trùng phải có thao tác xử lý hoặc lý do giữ lại.
- Chỉ số vòng 2: chưa có. Mục tiêu chưa được tính là kết quả đạt. Cần đo cùng
  định nghĩa và cùng phạm vi trên bản trước khi bàn giao, sau khi nhóm duyệt luật.

## Tự kiểm hình học và giới hạn

Đã chạy các kiểm đáy, kích thước, số điểm và luật trùng lên tệp kế hoạch 96 hộp dùng
để nhập nhãn, không thấy cờ theo các ngưỡng đó. Đây không phải phép đo lại nhãn
CVAT hiện tại: tọa độ hộp #1 do người dùng vẽ không có snapshot đọc lại, và không
có dữ liệu kiểm độc lập. Script không chứng minh đúng lớp/hướng, không bắt được
mọi vật thiếu và không suy ra được chiều dài phần sau xe tải #97 đang bị che.

Precision/recall: `null`, chưa có audit và bộ snapshot trước lượt kiểm để tính.
F1/Gold: chưa có số coach công bố. QC5: Hold do thiếu bằng chứng chính thức.

## Phối hợp còn lại

Văn kiểm K1 L2, K2 L1 ở vòng 1 và đổi lượt ở vòng 2 theo lịch. Cần truy cập đúng
task trên máy Vũ/Minh và ghi kết quả thực. Mốc `http://localhost:8080` của Minh
không đồng nghĩa với CVAT chạy trên máy Văn. Chưa tự ghi đã kiểm những task đó.

## Cập nhật xe tải sau rà bổ sung

Đã sửa phần mái: H 3,15 m thành 3,45 m, căn đáy và Save/reload trên CVAT.
Đối tượng có serverID `2013981826`, frame 5 (ID hiển thị từng là #97, hiện #84).
Chiều dài 13,9 m chưa xác minh sau khi đã rà camera lân cận và LiDAR; không ghi đạt.
Xem `truck97-review.md` để đọc bằng chứng và kết luận LOW_VISIBILITY.
