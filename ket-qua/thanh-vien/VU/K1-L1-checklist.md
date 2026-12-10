# Chuẩn bị K1 L1 của Vũ

Trạng thái 10/12/2026: đã đối chiếu trực tiếp ba hộp gần gốc LiDAR trên task 43 / job 42 máy Minh, xóa #7230/#7246/#7277 theo xác nhận của Vũ, Save và xuất `r1_L1_K1.csv` (55 hộp). Audit chỉ ghi ba lỗi E6 đã xác nhận. Lượt rà nhanh còn các cờ và ứng viên thiếu vật chưa xác minh; xem [biên bản chi tiết](K1-L1-review-20261210.md). Chưa thực hiện K2.

## Đầu vào đã nhận

- `r1_L1_T.csv` (commit `1eed1a1` trên `main`): **58 cuboid** (`51 Car`, `5 Cyclist`, `2 Pedestrian`), đủ 6 frame (`s01f15: 8`, `s02f23: 11`, `s03f06: 15`, `s04f52: 11`, `s05f32: 8`, `s05f59: 5`), tất cả trong phạm vi `≤ 50 m`.
- Task trên máy Minh: `http://localhost:8080/tasks/43/jobs/42`.

## Các ca gợi ý mở trước khi kiểm toàn bộ L1 (bảng cũ 15 cờ; bộ tích hợp hiện có 16)

Bổ sung: `s03f06 #7234` có E7/R_OFFSET. Danh sách đủ 16 cờ trên bản T ở `K1-L1-script-flags-T.csv`. Các cờ không tự động là lỗi thật; ba hộp đã xóa giữ nguyên thông tin lịch sử dưới đây.

| Frame | Box ID | Class | Cờ | Số đo ngoại tuyến |
| --- | --- | --- | --- | --- |
| `s03f06` | `7223` | `Car` | `E1` (`R_REVERSE`) | Ngược hướng với 2 xe cùng làn trong `25 m` — đối chiếu camera đầu/đuôi |
| `s03f06` | `7230` | `Car` | `E1` (`R_REVERSE`) + `E2` (`R_DAY`) | `dist=0,46 m`, `bot=-1,253 m`, `ground=-1,786 m` (`+0,533 m`), đồng thời ngược hướng |
| `s04f52` | `7243` | `Pedestrian` | `E2` + `E3` | `bot=-1,397 m` (`+0,338 m`), `lwh=(0,37; 1,12; 1,34) m` (rộng vượt `1,035 m`) |
| `s05f59` | `7280` | `Car` | `E3` (`R_SIZE`) | `dist=27,46 m`, `lwh=(5,65; 2,49; 2,29) m` — kiểm tra lớp `Car` vs `Truck` |
| `s01f15` | `7187` | `Car` | `E2` | `dist=33,64 m`, `bot=-2,229 m`, `ground=-1,878 m` (`-0,352 m`) |
| `s01f15` | `7189` | `Car` | `E2` | `dist=34,51 m`, `bot=-0,559 m`, `ground=-1,578 m` (`+1,019 m`) |
| `s02f23` | `7197` | `Car` | `E2` | `dist=17,38 m`, `bot=-1,495 m`, `ground=-1,936 m` (`+0,441 m`) |
| `s02f23` | `7201` | `Car` | `E2` | `dist=27,32 m`, `bot=-1,522 m`, `ground=-1,975 m` (`+0,453 m`) |
| `s02f23` | `7216` | `Cyclist` | `E2` | `dist=36,82 m`, `bot=-0,364 m`, `ground=-2,154 m` (`+1,791 m`) |
| `s03f06` | `7231` | `Car` | `E2` | `dist=29,35 m`, `bot=-0,935 m`, `ground=-1,630 m` (`+0,695 m`) |
| `s04f52` | `7241` | `Car` | `E2` | `dist=16,85 m`, `bot=-1,306 m`, `ground=-1,836 m` (`+0,530 m`) |
| `s05f32` | `7250` | `Car` | `E2` | `dist=19,05 m`, `bot=-1,886 m`, `ground=-2,202 m` (`+0,316 m`) |
| `s05f59` | `7277` | `Car` | `E2` | `dist=0,34 m`, `bot=-1,343 m`, `ground=-1,744 m` (`+0,401 m`) |

*(Vẫn phải rà đủ cả 6 frame bằng 3 view + camera để bắt thêm `E5` thiếu vật, `E6` hộp ma/trùng, `E7` lệch tâm, `E8` occluded nếu có).*

## Thao tác khi kiểm trên máy Minh

1. Ghi từng lỗi xác minh vào `ket-qua/thanh-vien/VU/audit_log_r1.csv` với:
   `round=1`, `lat=L1`, `tac_gia=MINH`, `nguoi_kiem=VU`, `luot=2`, `nguon_loi=T` (hoặc `PL`), `ghi_chu` kèm Rule ID và số đo.
2. Kiểm tra giữ `rx=ry=0`, chế độ `Shape`, bấm **Save** trên CVAT máy Minh.
3. Xuất snapshot ngay trên máy Minh:
   ```powershell
   .\.venv\Scripts\python.exe -X utf8 scripts\export_snapshot.py --host http://localhost:8080 --user TEN_USER_CVAT_MINH --task 43 --out ket-qua\snapshots\r1_L1_K1.csv
   ```
4. Báo **Văn** kiểm tiếp **K2 L1** trên máy Minh.
