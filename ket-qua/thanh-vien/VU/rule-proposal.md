# Đề xuất luật phát hiện ngược đầu cùng làn (`rule_reverse`)

- **Người đề xuất:** Vũ (`VU`)
- **Trạng thái:** Đề xuất để Minh tích hợp vào `ket-qua/checks.py` (không tự sửa file chính của Minh).
- **Tên hàm / mã luật:** `rule_reverse` (`R_REVERSE`), gắn cờ `E1` để người kiểm đối chiếu camera.

## 1. Căn cứ thực tế trên dữ liệu L2

Khi đối chiếu `r0_L2.csv` (123 hộp pre-label) với bản tác giả `r1_L2_T.csv` (70 hộp) bằng `scripts/prelabel.py cost`:
- Trong **16 hộp phải sửa**, có **6 hộp (37,5%)** bị PointPillars gán **ngược đầu ~180°** (`173,3°` đến `179,9°`), gồm `s01f44 #4712`, `s03f36 #4756`, `s03f50 #4776`, `s03f50 #4785`, `s04f38 #4789`, `s05f19 #4806`.
- Các luật starter (`R_DAY`, `R_SIZE`, `R_PTS`) chưa kiểm hướng đầu xe (`E1`).

## 2. Tiêu chí đề xuất

- Áp dụng cho các lớp phương tiện/xe hai bánh có hướng di chuyển rõ: `Car`, `Truck`, `Bus`, `Cyclist` (bỏ qua `Pedestrian`).
- Xét hành lang cùng làn quanh tâm hộp đang kiểm: dọc trục hộp `|u| ≤ 25,0 m`, ngang làn `|v| ≤ 2,5 m`.
- Đếm lân cận cùng chiều (`Δyaw ≤ 30°`, biến `same`) và ngược chiều (`Δyaw ≥ 150°`, biến `opposite`).
- Gắn cờ **`E1`** khi `opposite ≥ 2` và `opposite > same`. Ngưỡng tối thiểu 2 hộp ngược chiều giúp tránh báo nhầm các cặp 1-1 trên đường hẹp hai chiều.

## 3. Kiểm chứng

### Test đơn vị tự tạo (8 ca hình học, tách khỏi chỉ số thực)

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s ket-qua\thanh-vien\VU -p "test_rule_reverse.py" -v
```

### Đo thử trên các snapshot hiện có (chưa có `audit_log_r1.csv`, precision/recall với audit = `null`)

- **`r0_L2.csv` (trước sửa):** gắn **6 cờ**:
  - `s01f44 #4724` (Cyclist), `s01f44 #4725` (Car), `s05f19 #4813` (Car): 3 hộp ma đã bị xóa ở `r1_L2_T.csv`.
  - `s03f50 #4776` (Car), `s03f50 #4785` (Car): 2 hộp `Car` thật bị ngược ~180° và đã được lật lại ở `r1_L2_T.csv`.
  - `s01f44 #4711` (Cyclist): giữ nguyên hướng (bị cờ do 2 hộp ma đối diện ở `r0` chưa xóa).
- **`r1_L2_T.csv` (sau sửa, 68/70 hộp trong `≤ 50 m`):** **0 cờ**.
- **`r0_L1.csv` (pre-label L1, 95 hộp):** gắn **4 cờ** tại `s03f06` (`#7218`, `#7223`, `#7228`, `#7230`) để K1 lưu ý khi kiểm.

> **Giới hạn:** Luật không tự phân biệt được xe đỗ ngược chiều hợp lệ ở lề đường hoặc đường một chiều bị đảo khi cả cụm pre-label cùng sai hướng; vẫn phải đối chiếu ảnh camera trước khi xoay hộp.
