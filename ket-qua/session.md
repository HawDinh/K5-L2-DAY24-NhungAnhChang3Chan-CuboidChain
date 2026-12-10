# Session Day 24 · NhungAnhChang3Chan

Trạng thái: đã chốt frame và lịch hai vòng ngày 10/12/2026; chưa tạo task hoặc gán nhãn.

- Level: L2
- Thành viên theo thứ tự session.py: MINH, VU, VAN
- Phân vai: xem TEAM.md và PHAN_CONG.md trong thư mục này.
- Dữ liệu: gói Data-VF coach chỉ định; giữ ngoài repo, cấu hình đường dẫn máy MINH trong `local/data-vf.ps1`.
- Kiểm cấu trúc dữ liệu: 5 sequence, 60 BIN mỗi sequence (300 BIN tổng cộng); mỗi sequence có 7 thư mục camera và 420 tệp camera. Không có BIN rỗng hoặc sai bội số 16 byte. `check_setup.py --data-vf` đã đạt; chưa đánh giá chất lượng nội dung ảnh/đám mây điểm.
- Cập nhật môi trường máy MINH: CVAT backend/UI 2.83.0, SDK 2.83.0; URL http://localhost:8080 (8090 cũng hoạt động). UI/API và SDK xác thực đã đạt: đọc danh sách task, metadata, nhãn của task 3D. Token chỉ đọc kiểm thử đã thu hồi. Dữ liệu/task cũ đã sao lưu trước nâng; chưa tạo task lab24.
- Quyền chọn frame: coach cho nhóm tự chọn frame và SEED (theo thông tin nhóm cung cấp trong chat).
- SEED nhóm chọn: **20261210**, theo ngày chốt danh sách 10/12/2026, không thử nhiều SEED để chọn cảnh dễ.
- Danh sách chính: [frames.txt](frames.txt), 18 dòng, thứ tự L1 → L2 → L3. Bản local/frames.txt là bản sao để tương thích lệnh lab.
- SHA256 danh sách frame do session.py in (UTF-8, mỗi mã một dòng, kết thúc LF): `b596b35ea99393386131a0b6e832120dda38e032929f001e92c935be63029940`.
- Lịch: [vòng 1](schedule.csv), [vòng 2](schedule_r2.csv); giữ tác giả/frame, đổi K1/K2 ở vòng 2.
- Cấu hình pre-label chung và căn cứ lựa chọn: CHƯA CHỐT
- Guideline v0 đã được nhóm thống nhất: CHƯA

| Phần việc | Máy tác giả | Task ID | Frame theo schedule.csv |
| --- | --- | --- | --- |
| L1 | MINH | CHƯA TẠO | s01f15 s02f23 s03f06 s04f52 s05f32 s05f59 |
| L2 | VU | CHƯA TẠO | s01f44 s02f54 s03f36 s03f50 s04f38 s05f19 |
| L3 | VAN | CHƯA TẠO | s01f27 s02f07 s02f42 s03f24 s04f10 s05f01 |

## Cách chọn và kiểm lại

Dùng Python 3.11, `random.Random(20261210)` trong
[scripts/select_team_frames.py](../scripts/select_team_frames.py). Mỗi người có
một frame từ mỗi sequence 01–05, cộng một frame từ sequence bổ sung khác nhau.
Ba sequence có 4 frame, hai sequence có 3 frame (thứ tự 01–05: 3, 4, 4, 3, 4).
Chọn một chỉ số trong mỗi đoạn thời gian bằng nhau; nếu khoảng cách giữa hai
chỉ số liên tiếp dưới 10 thì lấy lại bộ chỉ số của sequence đó. Sau đó xáo các
chỉ số để chia người và sắp tên frame tăng dần trong từng L. Chỉ số frame bắt
đầu từ 00, ánh xạ theo danh sách BIN sắp tên tăng dần, đúng cách repo Day 14 và
`checks_starter.py` đọc dữ liệu.

Đã kiểm 18 frame không trùng, đủ 6 frame/người, đủ cả 5 sequence/người và khoảng
cách tối thiểu 10 chỉ số trong cùng sequence. Từng BIN được đọc dạng float32
little-endian Nx4, không rỗng, không có NaN/Inf; từng frame có đủ 7 tệp camera
cùng timestamp, không rỗng (126 tệp). Đây là kiểm cấu trúc và tính khả dụng,
chưa đánh giá số vật, lớp vật, độ khó hoặc chất lượng ghép ảnh với LiDAR.

Tái lập mà không sửa bộ đã chốt:

```powershell
# Đặt DATA_VF theo thư mục thật trên mỗi máy trước khi chạy.
.\.venv\Scripts\python.exe -X utf8 scripts/select_team_frames.py --data-vf "$env:DATA_VF" --seed 20261210 --out-dir local/replay_frames
```

Kết quả SHA256 phải khớp mã trên. Các file `frames_L1.txt`, `frames_L2.txt`,
`frames_L3.txt` trong `ket-qua/` dùng trực tiếp cho `--frames` của công cụ Day 14.
SEED chọn frame không thay cho seed lấy mẫu cuboid QC5; seed QC5 ghi riêng sau
khi khóa snapshot v1. Chưa chỉ định frame khó/bẫy thay coach; cần xác nhận danh
sách đó trước khi lấy mẫu QC5 theo hạn ngạch của đề.

Trước QC: ghi commit chứa bộ v1, tên snapshot r2_L1_K2.csv, r2_L2_K2.csv,
r2_L3_K2.csv, guideline v1, lịch vòng 2 và seed lấy mẫu. Chưa khóa bộ v1.
