# Chuẩn bị K1 L3 (từ `r1_L3_T.csv`, 94 cuboid)

Trạng thái: đã chạy `ket-qua/checks.py` ngoại tuyến trên `r1_L3_T.csv`, **chưa kiểm thực tế trên CVAT online của Văn**.

- Job: `https://app.cvat.ai/tasks/2827260/jobs/4813559`
- Theo lịch Vòng 1: `MINH` làm `K1 L3`, sau đó `VU` làm `K2 L3`.

## Các ca cần mở trước khi rà toàn bộ 6 frame L3

1. **Ba ca tác giả Văn đã ghi chú bàn giao:**
   - `s05f01` · `serverID=2013981826` (`Truck`): `H=3,45 m` đã lưu, `L=13,9 m` tạm (`LOW_VISIBILITY` do che khuất phần đuôi — cũng bị `R_OFFSET` gắn cờ `E7`).
   - `s01f27` · `serverID=2013981746` (`Truck`): còn roll/pitch (`rx/ry != 0`), cần dựng thẳng trước bản cuối để `export_snapshot.py` xuất hợp lệ.
   - `s01f27` · `serverID=2013981742`: cờ `E2` (`R_DAY`).
2. **Các cờ bổ sung từ `ket-qua/checks.py` (tổng 6 cờ trên `r1_L3_T.csv`):**
   - `s02f07` · `2013981764`: `E7` (`R_OFFSET`)
   - `s02f42` · `2013981786`: `E1` (`R_REVERSE`)
   - `s04f10` · `2013981805`: `E1` (`R_REVERSE`)
   - `s04f10` · `2013981809`: `E7` (`R_OFFSET`)

Sau khi kiểm xong trên CVAT: Save, ghi các lỗi xác minh vào `audit_log_r1.csv` (`round=1, lat=L3, tac_gia=VAN, luot=2`), xuất `ket-qua/snapshots/r1_L3_K1.csv`, rồi báo Vũ vào kiểm `K2 L3`.
