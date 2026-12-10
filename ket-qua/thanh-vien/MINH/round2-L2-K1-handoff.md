# MINH bàn giao VAN kiểm K2 L2 vòng 2

**K1 đã kết thúc thao tác task45/job44; VAN có thể nhận K2 sau khi cập nhật main.**
Nếu VAN còn kiểm K1 L1, Save/xuất/bàn giao VU trước khi chuyển lượt.

- Job: http://localhost:8080/tasks/45/jobs/44 trên máy MINH.
- Nguồn chuẩn: `ket-qua/snapshots/r2_L2_K1.csv`: **65 hộp/6 frame**,
  45 Car, 15 Cyclist, 4 Truck, 1 Bus.
- Đã bật occluded0→1 cho **7379,7395,7413,7417,7419,7421,7437** theo MINH duyệt O7.
- Đọc lại server xác nhận tất cả trường còn lại, lớp, ID và hình học không đổi.
- Audit MINH: `thanh-vien/MINH/audit_log_r2.csv`,7 dòng E8,round2/luot2,
  nguồn T. Có AI hỗ trợ và MINH duyệt; không ký đạt toàn task.
- Provenance: `round2-L2-K1-provenance.json`; bảng rà: `round2-L2-K1-review.md`.
- SHA256 byte file xuất: `74bf329a4022492956dd36dc390e28e5f7d51e041e5ae64524e379f3df0b822a`.
- SHA256 chuẩn hóa LF (đối chiếu sau Git đổi CRLF/LF): `52e36967c2bbf4443543a5c7f317672dbfba00d98c91601d26e2a63157fc7b7d`.

## Ca ưu tiên kiểm K2

| ID | Kiểm gì / giới hạn |
| --- | --- |
|7377|Mức che từ góc xe gần chưa chắc vượt ngưỡng; giữ0 trong K1.|
|7385,7386|Cyclist bị cây che: phân biệt người+xe thật với trụ/cây; chưa đủ căn cứ xóa.|
|7392|Đang đi xe hay đứng cạnh/dắt xe? Dùng đúng E4 nếu xác minh sai lớp.|
|7395|Đã bật occluded; lớp Truck van hàng hay Car van chở người còn chờ rõ thân hông/cửa sổ.|
|7451|Car/occluded1; cờ E7 chưa xác minh. Không dịch tâm theo centroid mặt xe nhìn thấy. Nền fit gap0.0131m, không có căn cứ sửa đáy.|
|7452|Car/occluded1; cờ E2 chưa xác minh, không có ô nền đủ dùng. Không sửa z theo nền phía đường khác.|
|7453|Truck dài11.9724m,rộng2.8m; mặt trước có thật, đuôi khuất. Không tự rút dài theo Truck của L3 hoặc dịch tâm khi thiếu toàn thân.|

Xe trắng s03f36/cam03 ngoài hộp đã dò LiDAR: cụm quan sát63.4–63.7m,
không thêm như E5 trong50m. Đây không phải kết luận đã loại trừ hết vật thiếu.
Ảnh máy MINH: `local/r2-L2-K1-review/duyet.html` (ảnh trước khi áp dụng O7).

## Prompt cho tab Văn

```text
Tiếp tục Lab24 với vai VAN: nhận K2 L2 vòng2 sau MINH K1.
Nếu K1 L1 đang làm dở, Save/xuất và bàn giao VU trước; không bỏ dở lượt đang giữ.
Fetch origin/main mới nhất vào worktree riêng, giữ công việc chưa commit;
không switch branch trong checkout của chat khác.
Đọc ket-qua/thanh-vien/MINH/round2-L2-K1-handoff.md và provenance đi kèm.

Nhận http://localhost:8080/tasks/45/jobs/44 trên máy MINH.
Nguồn chuẩn ket-qua/snapshots/r2_L2_K1.csv có65hộp/6frame.
MINH đã duyệt và áp dụng occluded0->1 cho7379/7395/7413/7417/7419/7421/7437.
Đọc API đối chiếu snapshot trước khi Save; nếu khác thì báo Minh,
không import bảnT hay K2 vòng1 để ép khớp. MINH đã kết thúc sửa task45.

Rà cả6frame theo phần có hiệu lực guideline_v1.md; CR cho_duyet chưa áp dụng.
Ưu tiên7377,7385,7386,7392,7395,7451,7452,7453 theo bảng bàn giao;
kiểm lại7 cờ occluded đã bật và rà vùng không có hộp để tìm E5.
Cờ E7 của7451/E2 của7452 là ứng viên, không tự sửa để hết cờ.
Không suy chiều dài7453 từ Truck L3. Ca thiếu căn cứ gom đề nghị để Minh duyệt.
Ghi rõ AI hỗ trợ và phần Văn thực sự xác nhận; không ký đạt toàn task nếu chưa đủ rà.

Sau kiểm/Save, đọc server và xuất ket-qua/snapshots/r2_L2_K2.csv thật.
Ghi lỗi đã xác minh vào ket-qua/thanh-vien/VAN/audit_log_r2.csv:
round=2,lat=L2,tac_gia=VU,nguoi_kiem=VAN,luot=3,box_id theo bảnK1;
nguon_loi=T nếu tác giả còn sót, hoặc K1 nếu lỗi do lượtK1 tạo (ghi rõ bằng chứng).
Không ghi lại7E8 đã sửa thành lỗi còn tồn; không có lỗi thì không tạo dòng giả.
Quyết định thao tác chưa phân loại E1–E8 giữ ở log riêng.
Commit/push nhánh riêng với nội dung update; báo commit,số hộp,ca đã sửa/còn mở.
Không sửaL3 hoặc kýRelease/điền Gold giả. Bàn giao Minh tích hợp K2L2.
```
