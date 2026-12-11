> Hiện tại: đã Save phiếu Minh duyệt, xuất203hộp (48/65/90),6occluded+2xóa; các thao tác giữ đã đóng. qc5.csv có60mẫu,3frame; GoldN/A, HOLD. Xem completion-status.md và qc5-current-input-manifest.json. Các đoạn dưới giữ lịch sử.

> Bộ POST_REVIEW sau G1/G2/O1 có13cờ ứng viên (8/2/3), tại post-review-flags.csv; hai cờ E3 của7243/7392 hết. Bộ K2 lịch sử và số đo script_eval_r2 vẫn giữ nguyên, không đo lại audit trên nhãn đã sửa.

> Vòng2 đã đo trên6snapshotT/K1 trước sửa:16lỗi so được,1E5 ngoài mẫu,28cờ,0khớp;recall/precision tối thiểu=0 trên audit hiện có,khôngphảiGold. K2còn15cờ ứng viên(9/3/3),có7392/E3 sau đổiPedestrian. Xem script_eval_r2.json,flags_eval_r2.csv,round2-K2-flags.csv và member_report_v1.md. Các số vòng1 bên dưới giữ lịch sử.

> Số mới nhất sau VU df5c952: audit10 dòng có mã, so được7 và ngoài mẫu{'E5': 3};45 cờ, khớp1, recall=0.143, precision tối thiểu=0.022. E3 về chiều dàiTruck do VU chốt giá trị, chưa đo toàn thân; audit không phải Gold. Sửa tâm sau K2 của MINH ghi riêng, không đưa vào phép đo trên bản K1. Các số dưới đây là lịch sử.

> Cập nhật sau nhận K2 mới: audit tổng9 dòng có mã; script_eval so được6 lỗi và ghi riêng audit ngoài mẫu{'E5': 3}. Khớp1/6, recall=0.167, precision tối thiểu=0.022. Ba E5 có ID mới không tồn tại trong bản K1 được ghi ngoài mẫu, không ép ghép vào ID cũ. Bộ audit vẫn chưa phải Gold hoặc bằng chứng đạt chất lượng toàn nhóm.

> Cập nhật nộp trước: đã đủ snapshot T/K1 của ba phần và gom 5 lỗi có mã vào audit_log_r1.csv. Đã chạy script_eval_r1.json trên 6 snapshot: 45 cờ, khớp 1/5 lỗi, recall 0,20 và precision tối thiểu 0,022. Audit chưa đầy đủ, số này không phải hiệu quả toàn vòng hay Gold. Tám sự kiện xóa L2 chưa có mã lỗi nằm riêng trong nhật ký VAN. Báo cáo trước đây dưới đây giữ làm lịch sử.

# Báo cáo Sprint Script (Giai đoạn trước kiểm K1/K2) · NhungAnhChang3Chan

- **Công cụ chính:** [ket-qua/checks.py](checks.py) (tổng cộng **6 luật**: 3 starter + 3 luật đóng góp từ 3 thành viên).
- **Tình trạng đối chiếu audit người:** Chưa có `ket-qua/audit_log_r1.csv` và các snapshot `_K1` (`r1_L1_K1.csv`, `r1_L2_K1.csv`, `r1_L3_K1.csv`). Chưa thể chạy phép đo toàn vòng, nên **`recall` và `precision_toi_thieu` chưa xác định (`null` trong bảng nháp)**; không suy diễn mẫu số bằng 0 hoặc lỗi bằng 0 khi đầu vào đang thiếu. Sau khi nhóm hoàn tất lượt K1/K2 Vòng 1 và gom nhật ký, chạy lại `scripts/script_eval.py` để điền bảng recall/precision theo từng mã lỗi và từng luật.

## 1. Danh sách 6 luật trong `checks.py`

| Mã luật | Hàm | Tác giả | Mã lỗi | Tiêu chí |
| --- | --- | --- | --- | --- |
| `R_DAY` | `rule_day` | Starter | `E2` | Chênh lệch đáy hộp với mặt đường ước lượng `> 0,30 m` |
| `R_SIZE` | `rule_size` | Starter | `E3` | `l`, `w` hoặc `h` ngoài khoảng Bảng 4.3 `± 15%` |
| `R_PTS` | `rule_pts` | Starter | `E6` | Số điểm LiDAR trong hộp `< 5` |
| `R_DUPLICATE` | `rule_duplicate` | `VAN` | `E6` | Hai hộp cùng lớp có `BEV-IoU ≥ 0,80` và giao chiều cao `≥ 50%` |
| `R_REVERSE` | `rule_reverse` | `VU` | `E1` | `Car/Truck/Bus/Cyclist` ngược chiều (`Δyaw ≥ 150°`) với `≥ 2` hộp cùng làn (`|u| ≤ 25 m`, `|v| ≤ 2,5 m`) và `opposite > same` |
| `R_OFFSET` | `rule_offset` | `MINH` (bổ sung) | `E7` | Có `≥ 25` điểm trên đáy `> 0,35 m` nhưng toàn bộ nằm lệch `> 20%` chiều dài/rộng khỏi tâm hộp |

## 2. Kết quả chạy thực trên các snapshot hiện có (`≤ 50 m`)

| Snapshot | Cuboid `≤ 50 m` | Tổng cờ | `R_DAY` (`E2`) | `R_SIZE` (`E3`) | `R_PTS` (`E6`) | `R_DUPLICATE` (`E6`) | `R_REVERSE` (`E1`) | `R_OFFSET` (`E7`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `r0_L1.csv` | 95 | 29 | 18 | 1 | 0 | 0 | 4 | 6 |
| `r1_L1_T.csv` | 58 | 16 | 11 | 2 | 0 | 0 | 2 | 1 |
| `r0_L2.csv` | 123 | 45 | 31 | 1 | 0 | 0 | 6 | 7 |
| `r1_L2_T.csv` | 68 | 6 | 3 | 1 | 0 | 0 | 0 | 2 |
| `r1_L3_T.csv` | 94 | 6 | 1 | 0 | 0 | 0 | 2 | 3 |

- **Chỉ số so với audit người (`script_eval.py`):** `recall = null`, `precision_toi_thieu = null` (chưa đủ snapshot K1 và `audit_log_r1.csv`).
- **Nhận xét ban đầu từ dữ liệu thực (chưa có nhãn audit K1/K2):**
  - `R_REVERSE` bắt đúng 2 xe `Car` thật bị ngược `~180°` trong `r0_L2.csv` (`s03f50 #4776`, `#4785`), giảm xuống `0` cờ trên bản sửa `r1_L2_T.csv`, và chỉ ra 2 ca nghi ngược đầu còn sót trên `r1_L1_T.csv` (`s03f06 #7223`, `#7230`) cùng 2 ca trên `r1_L3_T.csv` (`s02f42 #2013981786`, `s04f10 #2013981805`).
  - `R_OFFSET` giảm từ `6 → 1` trên L1 và `7 → 2` trên L2 sau lượt tác giả; trên L3 gắn cờ `s05f01 #2013981826` (xe tải che khuất phần đuôi chỉ có điểm ở cabin trước — đây là ca đã biết thuộc `LOW_VISIBILITY`, không tự sửa nếu chưa đủ bằng chứng).
  - `R_DUPLICATE` và `R_PTS` gắn `0` cờ trên các bản tác giả hiện tại vì hộp trùng/ít điểm đã được tác giả rà trước; test đơn vị tổng hợp riêng xác minh hành vi hình học của từng luật (`18/18 OK`, tách khỏi số đo thực).

## 3. Minh họa test đơn vị tổng hợp (tách khỏi chỉ số thực)

- `ket-qua/thanh-vien/VAN/test_rule_duplicate.py`: 6/6 `OK`
- `ket-qua/thanh-vien/VU/test_rule_reverse.py`: 8/8 `OK`
- `ket-qua/thanh-vien/MINH/test_rule_offset.py`: 4/4 `OK`

## 4. Việc cần chạy sau khi hoàn tất Vòng 1

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts\script_eval.py ket-qua\checks.py ket-qua\audit_log_r1.csv --snapshots ket-qua\snapshots --schedule ket-qua\schedule.csv --data-vf "\\wsl.localhost\Ubuntu-D\root\Data-VF\Data-VF" --round 1 --flags-out ket-qua\flags_eval_r1.csv --out ket-qua\script_eval_r1.json
```
