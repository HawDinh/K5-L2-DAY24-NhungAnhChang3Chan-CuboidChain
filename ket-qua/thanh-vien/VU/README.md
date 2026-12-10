# Bàn giao phần Vũ (`VU`) · Lab 24

- **Thành viên:** Tạ Xuân Anh Vũ (`VU` · `2A202603173`)
- **Nhánh cá nhân:** `lab24/vu` (từ `main` commit `c0ff911`)
- **Phần việc tác giả:** `L2` — 6 frame trong `ket-qua/frames_L2.txt` (`s01f44`, `s02f54`, `s03f36`, `s03f50`, `s04f38`, `s05f19`)
- **Môi trường:** CVAT local `2.83.0` (`http://localhost:8080/tasks/39/jobs/37`), `cvat-sdk==2.83.0`, Python `3.12.10`

## Đã hoàn thành

1. **Guideline v0:** [ket-qua/guideline_v0.md](../../guideline_v0.md)
   - Đủ 5 lớp cố định (`Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist`), 6 Rule ID đo được (`[R-NAC-01]` đến `[R-NAC-06]`) và bảng mã lỗi `E1–E8`.
   - Chờ Minh và Văn rà soát/chốt để áp dụng thống nhất cho Vòng 1.

2. **Snapshot gốc `r0_L2.csv`:** [r0_L2.csv](../../snapshots/r0_L2.csv)
   - Chạy PointPillars từ repo Day 14 với cấu hình chung [prelabel_config.json](../../prelabel_config.json): **123 cuboid** (`83 Car`, `39 Cyclist`, `1 Pedestrian`; theo frame: `31, 21, 14, 19, 12, 26`).

3. **Snapshot tác giả L2 vòng 1 `r1_L2_T.csv`:** [r1_L2_T.csv](../../snapshots/r1_L2_T.csv)
   - Đã sửa nhãn trên CVAT (Shape, `rx=ry=0`), Save và xuất bằng `scripts/export_snapshot.py`: **70 cuboid** (`50 Car`, `15 Cyclist`, `4 Truck`, `1 Bus`; theo frame: `s01f44: 22`, `s02f54: 7`, `s03f36: 5`, `s03f50: 11`, `s04f38: 13`, `s05f19: 12`).
   - So sánh công sửa (`scripts/prelabel.py cost r0_L2.csv r1_L2_T.csv`): `kept=40`, `edited=16`, `deleted=67`, `added=14`, `chi_phi_sua=42.1` (tiết kiệm `39.9%` so với vẽ mới `70`).

## Các ca lưu ý cho lượt kiểm K1 (Văn)

Kết quả chạy `scripts/checks_starter.py` trên `r1_L2_T.csv` (68 hộp trong bán kính `≤ 50 m`; có 2 hộp `Car` ngoài 50 m tại `s01f44` `id=4830` `59.65 m` và `s03f36` `id=4831` `65.55 m`) gắn **4 cờ**:

- `s03f50` · `box_id=4778` (`Car`): `E2` (`R_DAY`)
- `s05f19` · `box_id=4824` (`Car`): `E2` (`R_DAY`)
- `s05f19` · `box_id=4836` (`Car`): `E2` (`R_DAY`)
- `s05f19` · `box_id=4837` (`Truck`): `E3` (`R_SIZE`, `w=4.00 m`)
