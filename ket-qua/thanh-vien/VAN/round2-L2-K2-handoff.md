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

Sau lần xuất đầu tại bc446ed, Văn đã xem đủ8ảnh và chốt qua người dùng:
bật1 / giữ / giữ / đổiPedestrian / giữTruck / giữ / giữ / giữ.
Đây là xác nhận8quyết định cụ thể; không suy thành Văn ký đạt toàn task. Các quyết định O7 trước đó là
Minh duyệt ở K1; không ghi lại7E8 đã sửa thành lỗi còn tồn ở K2.

## Save và xuất

Lần xuất đầu giữ nguyên65hộp. Sau Văn duyệt8ảnh, đã PATCH đúng2trường:
7377 occluded0→1 và7392 Cyclist→Pedestrian. GET đọc lại xác minh toàn bộ
65shape dictionary khớp trạng thái dự kiến; tất cả hình học và trường khác
không đổi. Không import snapshot lịch sử. Xuất trực tiếp annotation
server sau lưu thành `ket-qua/snapshots/r2_L2_K2.csv`:65hộp/6frame,
45Car/14Cyclist/1Pedestrian/4Truck/1Bus; có thêmrx/ry để truy vết.

- `round2-L2-K2-manifest.json`:hash,save,phạm vi kiểm và số đo điểm.
- `round2-L2-K2-flags.csv`:2cờ ứng viên,không phải lỗi xác minh.
- `round2-L2-K2-pending.csv`:tên file lịch sử giữ lại để truy vết; đã cập nhật8quyết định
  Văn và đánh dấu closed_by_VAN. Sáu quyết định giữ không phải ground truth lỗi.
- `audit_log_r2.csv`:thêm2lỗi Văn duyệt:7377/E8/nhe và7392/E4/nang,
  round2/latL2/VU/VAN/luot3,IDbảnK1,nguồnT. Đã kiểm hai trường này có
  từ bảnT và còn ởK1,không phải K1 tạo. Không ghi lại7E8O7 đã sửa.
  Cộtclass của7392 giữ Cyclist theo bảnK1 trước sửa; lớp sau sửa làPedestrian
  ghi trong ghi_chu. Hai lỗi này không được6luật script gắn cờ.
- Ảnh/data/backup chỉ nằmlocal,không đưa dữ liệu VF lên repo public.

## Tám ca đã được Văn duyệt sau xem ảnh

| ID | Vấn đề còn mở / trạng thái giữ |
| --- | --- |
|7377|Văn bậtoccluded1;đã lưu E8,nhe.|
|7385|Văn giữCyclist và toàn bộ trường.|
|7386|Văn giữCyclist và toàn bộ trường.|
|7392|Văn đổiPedestrian;đã lưu E4,nang;giữ hình học.|
|7395|Văn giữTruck/occluded1.|
|7451|Văn giữ tâm/hình học/occluded1;không xác minh mới cờE7.|
|7452|Văn giữ đáy/hình học/occluded1;không xác minh mới cờE2.|
|7453|Văn giữTruckL11,9724m/W2,8m;không tuyên bố đo được toàn đuôi xe.|

Đã đóng8quyết định chờduyệt;không còn ca trong danh sách này chờMinh phân xử.
Phần đuôiTruck vẫn khuất,giá trị giữ lại không trở thành số đoGold.
Chưa ký hình học/toàn task đạt.
VAN đã kết thúc thao tác task45/job44; Minh có thể nhận snapshot K2 và các ca
mở để tích hợp/phân xử. Không đổi trạng thái L1/L3,không kýRelease hoặc điền
Gold. Bàn giao qua nhánh,không gửi tin nhắn trực tiếp thay người dùng.
