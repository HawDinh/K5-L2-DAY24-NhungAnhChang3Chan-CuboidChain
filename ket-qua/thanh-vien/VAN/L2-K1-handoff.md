# Bàn giao K1 L2 local cho Minh

Ngày 10/12/2026. Nhánh riêng từ main `0e23276`. Chỉ thao tác task 45/job 44,
bản local nhập từ `r1_L2_T.csv`; không đồng bộ task 39 trên máy Vũ.

Theo yêu cầu tiếp theo trong chat, lượt này được rút gọn để ưu tiên tốc độ.
AI đã đọc guideline v0 và hướng dẫn VAN, xem nhanh montage của đủ 6 frame:
s01f44, s02f54, s03f36, s03f50, s04f38, s05f19. Mỗi montage có 7 camera và BEV
LiDAR. Đây là rà tổng quan trên ảnh dựng sẵn; chưa rà Side/Front từng hộp,
chưa đo lại đáy/tâm/kích thước hay xác nhận không còn E5/E8.
Ảnh và dữ liệu riêng giữ trong local của checkout gốc, không đưa lên repo public.

## Quyết định và phần xác nhận của Văn

- Khi được hỏi riêng 6 ID 4778, 4824, 4836, 4837, 4729, 4798, người dùng trả lời
  Văn đã xác nhận; khi được hỏi cách xử lý từng ID, trả lời **“bỏ toàn bộ”**.
  AI đã áp dụng xóa đúng cả 6 ID này. Đây là xác nhận quyết định xóa qua chat;
  không có số đo hoặc kết luận riêng cho từng cờ E2/E3/E7.
- AI xóa thêm 4830 và 4831 theo phạm vi tâm ngang ≤50 m của guideline.
  Số đo từ bản T và lý do từng ca nằm trong `L2-K1-decisions.csv`.
- Không tự kết luận các cờ là lỗi hình học đã xác minh. Minh cần quyết định
  việc giữ xóa hay khôi phục 6 ca trên sau khi kiểm camera và Side/Front.
  Riêng 4837 cần kiểm lớp Truck và chiều rộng gần 4 m trước khi khôi phục/sửa.

## Lưu và xuất

UI in-app dừng ở Connecting; không tuyên bố đã bấm nút Save trên giao diện.
Đã dùng SDK CVAT DELETE để lưu, sau đó GET annotations xác minh server còn 62
Shape, không Track/Tag; tất cả hộp giữ lại khớp tuyệt đối bản trước sửa.
Bản sao trước sửa nằm trong `local/L2-before-K1.json` của worktree.

- Snapshot thực tế: `ket-qua/snapshots/r1_L2_K1.csv`, dùng ID CVAT local.
- `L2-K1-id-map.csv`: đầy đủ 70 ánh xạ ID nguồn → local, gồm trạng thái xóa/giữ.
- `L2-K1-manifest.json`: hash nguồn, hash snapshot, số đếm và cách lưu.
- `audit_log_r1.csv`: 8 sự kiện xóa dùng ID nguồn. Cột `ma_loi`/`muc` để trống
  vì chưa có lỗi E1–E8 được đo xác minh; cờ ứng viên và quyết định nằm trong
  `ghi_chu`. Các dòng này là nhật ký thao tác, không dùng làm ground truth
  precision/recall hoặc thống kê lỗi đã xác minh. Minh cần phân xử và phân loại
  trước khi ghép vào audit tổng có yêu cầu mã E1–E8.

## Phần Minh cần quyết định ở K2 L2

1. Kiểm lại 4778, 4824, 4836 (cờ đáy), 4837 (Truck rộng gần 4 m),
   4729, 4798 (cờ tâm), hiện đã xóa theo Văn. Nếu vật đủ điều kiện gán nhãn,
   khôi phục hoặc vẽ lại thay vì coi xóa là sửa được lỗi hình học.
2. Rà chi tiết đủ 6 frame, nhất là E5 sau xóa và ngưỡng che khuất R-NAC-01.
3. Ghi rõ ngoại lệ dùng bản local; task gốc của Vũ chưa thay đổi.

Chưa thực hiện K2 L2, chưa ký đạt chất lượng. Chưa thực hiện K2 L1; chỉ bắt đầu
sau khi Vũ xuất bản K1 L1. Không sửa L1/L3. Bàn giao qua hồ sơ trong nhánh này;
chưa gửi tin nhắn trực tiếp cho Minh.
