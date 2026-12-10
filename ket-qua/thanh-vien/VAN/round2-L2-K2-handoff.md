# VAN bàn giao Minh tích hợp K2 L2 vòng 2

Ngày 11/12/2026. Nhánh riêng `lab24/van-r2-l2-k2` từ main mới nhất
`2be6c88`, có chứa commit bàn giao Minh `707088d`.
K1 L1 của Văn đã Save/xuất/push `0351518` trước khi nhận lượt này.
Chỉ nhận task45/job44 máy Minh; không sửa task43/44 hoặc branch chat khác.

## Nguồn và kiểm tra trước Save

Đọc bàn giao/provenance/bảng rà Minh K1 và guideline_v1.
Nguồn chuẩn `ket-qua/snapshots/r2_L2_K1.csv`,65hộp/6frame.
Đã đọc server đối chiếu đủ ID/frame/lớp/hình học/occluded với snapshot,
SHA256 chuẩn hóa LF `52e36967c2bbf4443543a5c7f317672dbfba00d98c91601d26e2a63157fc7b7d`.
Không có Track/Tag;rx=ry=0,tâm≤50m. Không import T/POST_REVIEW/K2 vòng1.
Giữ đúng O7 của Minh:7379/7395/7413/7417/7419/7421/7437 occluded=1.
Quy tắc hiệu lực tiếp tục v0 trong guideline_v1; không áp dụng CR chờ coach.

## Phạm vi AI hỗ trợ / Văn xác nhận

AI dựng lại và xem đủ 6 montage từ bản K1 mới,42camera/6BEV:
s01f44,s02f54,s03f36,s03f50,s04f38,s05f19. Xem chi tiết camera và các lát
BEV/dọc/ngang thân của 14ID:8ca còn mở cùng6ID O7 khác (7395 đã trong8ca).
Quét vùng không hộp tìm E5; chưa xác minh vật thiếu mới. Xe trắng xa ở
s03f36/cam03 giữ ngoài danh sách thêm: bàn giao Minh đã đo cụm63,4–63,7m;
lượt này không tuyên bố tự đo lại khoảng cách đó hoặc loại trừ mọi E5.
Chạy lại6luật:chỉ2cờ ứng viên 7451/E7,7452/E2, không tự coi là lỗi.

Chưa nhận xác nhận ca mới độc lập của Văn trong lượt K2 này. Không chuyển
quan sát AI thành Văn đã xác nhận toàn task. Các quyết định O7 trước đó là
Minh duyệt ở K1; không ghi lại7E8 đã sửa thành lỗi còn tồn ở K2.

## Save và xuất

Không tìm được căn cứ đủ chắc để thay đổi nhãn mới. Đã lưu SDK PATCH một
shape hiện tại7453 với toàn bộ trường giữ nguyên, rồi GET đọc lại xác minh
toàn bộ65shape dictionary khớp chính xác trước lưu. Đây là Save giữ trạng thái,
không sửa hình học hoặc import snapshot lịch sử. Xuất trực tiếp annotation
server sau lưu thành `ket-qua/snapshots/r2_L2_K2.csv`:65hộp/6frame,
45Car/15Cyclist/4Truck/1Bus; có thêmrx/ry để truy vết.

- `round2-L2-K2-manifest.json`:hash,save,phạm vi kiểm và số đo điểm.
- `round2-L2-K2-flags.csv`:2cờ ứng viên,không phải lỗi xác minh.
- `round2-L2-K2-pending.csv`:8ca giữ nguyên,chờ Minh duyệt; không dùng làm
  ground truth E1–E8.
- `audit_log_r2.csv`:giữ nguyên vì chưa có lỗi mới phân loại xác minh.
  Không tạo dòng giả hoặc ghi lại lỗi O7 đã được K1 sửa.
- Ảnh/data/backup chỉ nằmlocal,không đưa dữ liệu VF lên repo public.

## Ca Minh cần duyệt

| ID | Vấn đề còn mở / trạng thái giữ |
| --- | --- |
|7377|Mức che gần ngưỡng chưa chắc; giữoccluded0.|
|7385|Cyclist bị cây che; chưa đủ xác nhận người+xe hay trụ/cây, không tự xóa.|
|7386|Cyclist sau cây; vật/lớp cần phân xử, giữ nguyên.|
|7392|Đang đi xe hay đứng cạnh/dắt xe; giữCyclist,chưa chốtE4.|
|7395|Van hàng hay chở người; giữTruck/occluded1.|
|7451|CờE7,mặt xe bị che; không dịch tâm theo centroid điểm nhìn thấy.|
|7452|CờE2,không có nền ngay dưới vật đủ chắc; không hạz theo nền khác.|
|7453|TruckL11,9724m/W2,8m,mặt trước có thật,đuôi khuất; không suy chiều dài từL3 hoặc tự dịch tâm.|

Các ca thiếu căn cứ chỉ đề nghị giữ chờ duyệt, chưa ký hình học đạt.
VAN đã kết thúc thao tác task45/job44; Minh có thể nhận snapshot K2 và các ca
mở để tích hợp/phân xử. Không đổi trạng thái L1/L3,không kýRelease hoặc điền
Gold. Bàn giao qua nhánh,không gửi tin nhắn trực tiếp thay người dùng.
