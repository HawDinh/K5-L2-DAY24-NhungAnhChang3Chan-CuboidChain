# Chuẩn bị K1 L2 của Văn

Trạng thái: đã đọc hồ sơ và chạy đối chiếu ngoại tuyến, **chưa kiểm/sửa task máy Vũ**.
Không dùng phiếu này thay cho audit K1 hoặc snapshot sau khi kiểm.

## Đầu vào đã nhận

- Đã fetch `origin/lab24/vu`, mốc mới nhất `2d4b2c7`, gồm bàn giao `52f8308`.
- Đã đồng bộ `origin/main` tại `c8e1d73`, nơi Minh đã nhận cả hai nhánh Vũ và Văn.
- Guideline: `ket-qua/guideline_v0.md`, 6 Rule ID `[R-NAC-01]` đến `[R-NAC-06]`.
- L2: r0 có 123 hộp, bản tác giả `r1_L2_T.csv` có 70 hộp, 68 hộp trong 50 m.
- SHA256 bản tác giả:
  `6b719b5e9dfffce1817c3bf7a653190cc87698e484e1c2bee7cf9d210a01e804`.
- Task trên **máy Vũ**: `http://localhost:8080/tasks/39/jobs/37`.

Không mở localhost trên máy Văn rồi coi đó là máy Vũ. Kiểm trực tiếp tại máy tác
giả hoặc qua phiên điều khiển máy Vũ mà hai người thống nhất. Không tạo task L2 mới
trên CVAT online để thay lượt K1 này.

## Các ca cần mở trước

| Frame | ID server | Ca cần kiểm | Rule ID | Dấu hiệu ngoại tuyến, chưa phải kết luận bằng mắt |
| --- | --- | --- | --- | --- |
| s03f50 | 4778 | Cờ E2 | [R-NAC-04] | Khoảng cách 22,39 m; đáy -1,946 m; ước lượng nền của starter -0,898 m; chênh -1,048 m |
| s05f19 | 4824 | Cờ E2 | [R-NAC-04] | Khoảng cách 39,88 m; đáy -1,339 m; nền ước lượng -1,824 m; chênh +0,485 m; 10 điểm trong hộp |
| s05f19 | 4836 | Cờ E2 | [R-NAC-04] | Khoảng cách 22,38 m; đáy -1,395 m; nền ước lượng -0,734 m; chênh -0,661 m |
| s05f19 | 4837 | Cờ E3 | [R-NAC-04], [R-NAC-05] | Truck, khoảng cách 47,20 m; rộng 3,997 m; kiểm xem hộp bao dư, lẫn vật khác hay có phần chìa ra thực |
| s01f44 | 4830 | Ngoài phạm vi | Phạm vi đầu guideline | Tâm cách LiDAR 59,65 m, vượt 50 m |
| s03f36 | 4831 | Ngoài phạm vi | Phạm vi đầu guideline | Tâm cách LiDAR 65,55 m, vượt 50 m |

Các số nền là ước lượng từ vòng điểm lân cận của starter. Vòng điểm có thể chứa
vỉa hè, cây hoặc xe khác; **không dời hộp theo số nền tự động**. Mở Side/Front và
camera để nhận đúng mặt đường ngay dưới vật. Hai hộp ngoài phạm vi cần được xử lý
theo giới hạn 50 m khi tạo bản K1, không tính vào mẫu QC trong 50 m.

## Trình tự kiểm tại máy Vũ

1. Xác nhận đúng task 39, job 37, đúng 6 frame L2 và bản T chưa bị ghi đè. Giữ r0/T.
2. Kiểm 6 ca trên, sau đó rà toàn bộ phần việc: lớp, đầu/đuôi, tâm, đáy, kích thước,
   hộp trùng/ma, vật thiếu và thuộc tính che khuất. Dùng Shape, giữ `rx=ry=0`.
3. Ánh xạ: E1 dùng `[R-NAC-03]`; E2/E3/E7 dùng `[R-NAC-04]`; E4 dùng
   `[R-NAC-05]`; E6 dùng `[R-NAC-02]` hoặc `[R-NAC-06]`; E8 dùng `[R-NAC-01]`.
   Khi quét E5, dùng điều kiện đủ cơ sở gán và phạm vi của guideline, ghi rõ ≤30 m
   hay trên 30 đến 50 m và bằng chứng camera/LiDAR.
4. Chỉ ghi lỗi đã xác minh vào `VAN/audit_log_r1.csv`: `round=1`, `lat=L2`,
   `tac_gia=VU`, `nguoi_kiem=VAN`, `luot=2`. Đặt `nguon_loi=T` khi lỗi có sẵn
   trong bản tác giả. Ghi Rule ID và số đo/bằng chứng trong `ghi_chu`, giữ nguyên cột.
5. Với cờ nhầm hoặc ca mơ hồ, ghi lý do vào ghi chú kiểm riêng. Không ghi thành lỗi
   đã sửa và không biến cờ script thành kết quả kiểm bằng người.
6. Save trên CVAT, xuất ngay **trên máy Vũ** trước khi chuyển lượt cho Minh K2:

```sh
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_USER_CVAT --task 39 --out ket-qua/snapshots/r1_L2_K1.csv
```

Nhập mật khẩu tương tác trên máy tác giả, không ghi vào repo. Nếu file đã tồn tại,
kiểm lịch sử và dùng quy trình lưu bản mới, không ghi đè một lượt đã chốt.

## Điểm guideline đang chờ làm rõ

R-NAC-01 đang trộn tỷ lệ phần nhìn thấy và tỷ lệ bị che. Minh cũng đã ghi điểm này
trong `session.md`; guideline v0 chưa chốt toàn nhóm. Nhờ Vũ làm rõ mẫu số và ngưỡng
theo Day13 trước khi dùng để quyết định E8 nhất quán. Không tự sửa file của Vũ hoặc
tự coi bản v0 là đã duyệt. Ca không đủ căn cứ vẫn giữ `LOW_VISIBILITY` chờ phân xử.

## Lượt kế tiếp của Văn

- Khi Minh xong K1 L3: Vũ làm K2 L3, lưu ý serverID 2013981826, 2013981746 và
  2013981742. Đây không phải phần Văn tự ghi đã hoàn tất thay hai người.
- Văn làm K2 L1 sau khi có `r1_L1_T.csv` và `r1_L1_K1.csv`, trên máy Minh.
- Giữ Hold cho QC5 đến khi có bộ K2 vòng 2 đã khóa, guideline v1 và kết quả kiểm
  thực. Báo cáo Gold chỉ điền số coach công bố.
