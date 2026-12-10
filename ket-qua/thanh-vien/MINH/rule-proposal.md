# Đề xuất luật phát hiện lệch tâm cụm điểm (`rule_offset`)

- **Tên hàm / mã luật:** `rule_offset` (`R_OFFSET`), gắn cờ `E7`.
- **Tiêu chí:** Với hộp có ít nhất `25` điểm nằm cao hơn đáy hộp `> 0,35 m`, chiếu cụm điểm vào hệ trục `(u, v)` của hộp. Nếu toàn bộ điểm nằm lệch quá `20%` chiều dài `l` hoặc chiều rộng `w` về một phía tâm hộp thì gắn cờ `E7` để người kiểm rà lại tâm và kích thước hộp.

## Kiểm chứng

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s ket-qua\thanh-vien\MINH -p "test_rule_offset.py" -v
```

Đo thử trên các snapshot đã có (precision/recall với audit hiện là `null` do chưa có `audit_log_r1.csv`):
- `r0_L1.csv` → `r1_L1_T.csv`: giảm từ `6` cờ xuống `1` cờ (`s03f06 #7234`).
- `r0_L2.csv` → `r1_L2_T.csv`: giảm từ `7` cờ xuống `2` cờ (`s01f44 #4729`, `s04f38 #4798`).
- `r1_L3_T.csv`: gắn `3` cờ (`s02f07 #2013981764`, `s04f10 #2013981809`, `s05f01 #2013981826` xe tải che khuất phần đuôi).
