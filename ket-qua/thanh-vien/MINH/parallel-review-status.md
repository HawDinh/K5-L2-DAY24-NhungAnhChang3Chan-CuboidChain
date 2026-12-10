# Trạng thái hiện tại — thay thế các phân luồng cũ bên dưới

- VU đang K1 L1: task43/job42. Kết thúc Save/xuất/push rồi nhận K2 L3 task44/job43.
- VAN đang K1 L2: task45/job44 trên máy MINH, 70 hộp/6frame/42 ảnh camera. Sau đó nhận K2 L1 khi VU bàn giao.
- MINH đã xuất K1 L3 từ API local, 94 hộp; chờ VAN xong K1 L2 để làm K2 L2 task45/job44.
- Prompt kế tiếp: `NEXT-HANDOFF.md`. Không hai tab Save cùng một job.
- K1 L3 là bản local có provenance và ID map, không phải bản cập nhật task online.

## Ghi nhận trước đây (giữ làm lịch sử)

# Phân luồng rà song song

- Chat MINH: giữ task L3 local 44/job 43 và file trong thư mục MINH; chuẩn bị bộ kiểm và đề xuất vòng tiếp theo.
- Chat VU/MINH mới: kiểm K1 L1 trên task 43/job 42; ghi bằng chứng VU thực sự xác nhận, xuất snapshot thật sau Save. Không sửa L3 hoặc switch branch trong thư mục dùng chung.
- VAN vẫn phụ trách K2 L1 sau khi nhận K1. L2 cần VAN K1 trước MINH K2; không coi việc AI rà tổng quan là đã xong các vai đó.

## Phát hiện tổng quan mới để chat VU ưu tiên kiểm

AI đã chiếu toàn bộ snapshot T L1 (58 hộp) và L2 (70 hộp) lên đủ 7 camera/frame
bằng calib.json, xem tổng quan 12 frame. Đây là rà AI, chưa phải xác nhận độc lập
của VU hoặc VAN. Ảnh nằm trong local/L1-visual-review và local/L2-visual-review.

L1 có ba hộp Car gần gốc LiDAR:

| Frame | ID | Tâm x,y (m) | Quan sát |
| --- | --- | --- | --- |
| s03f06 | 7230 | 0,4453; -0,1206 | Hộp chứa vùng rất gần LiDAR, chiếu thành khung lớn qua nhiều camera; nghi bao xe mang cảm biến |
| s04f52 | 7246 | -0,1627; -1,1165 | Khung chiếu bao quanh camera/xe thu dữ liệu; cần xác minh có vật bên ngoài tương ứng không |
| s05f59 | 7277 | -0,0577; 0,3351 | Tâm gần gốc, khung chiếu qua nhiều camera; nghi hộp thừa của ego vehicle |

Đây là nghi vấn E6 cần VU kiểm trong CVAT, chưa tự xóa. Không áp dụng quy tắc
"gần gốc thì xóa" vì xe chạy sát cảm biến cũng có thể là vật hợp lệ.

Các hình L1 còn cho thấy một số hộp chiếu lên cây/hàng rào hoặc lệch thân xe;
cần rà từng hộp trước khi giữ. Ở s01f15, camera phía trước có xe lớn nhìn rõ
nhưng chưa thấy hộp tương ứng trên hình chiếu; đo phạm vi và kiểm lớp trước khi
xác minh E5. Chưa ghi đó là lỗi thiếu vật đã xác nhận.

L2 tổng quan vẫn có các ca che khuất sau dải phân cách và 2 hộp ngoài 50 m;
chi tiết ứng viên giữ tại review_candidates.json. Chưa sửa task L2 trên máy VU.

## Bảo toàn hồ sơ

Không ghi 58/70 hộp là đã đạt toàn bộ, không tạo K1/K2 bằng cách sao chép T.
Mỗi chat làm trên checkout riêng và commit đúng file mình phụ trách; tích hợp
tuần tự qua Git. Không cùng lúc Save hai phiên trên cùng một job CVAT.
