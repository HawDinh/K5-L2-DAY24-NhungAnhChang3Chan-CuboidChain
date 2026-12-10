# Chuẩn bị tích hợp `checks.py` trên nhánh `lab24/minh`

Tạo theo đề nghị hỗ trợ gom hồ sơ của Minh (từ `main` commit `1eed1a1`). Không tạo snapshot hoặc dòng audit giả; các lượt kiểm chéo vẫn chờ thực hiện trên CVAT thật.

## Đã chuẩn bị trên `lab24/minh`

1. **`ket-qua/thanh-vien/MINH/rule_offset.py`, `test_rule_offset.py`, `rule-proposal.md`:**
   - Luật thứ 6 (`R_OFFSET` → `E7`), phát hiện hộp có `≥ 25` điểm thân xe nằm lệch hẳn `> 20%` chiều dài/rộng về một phía tâm hộp.
   - Đã chạy 4/4 unit test đạt `OK`.
2. **`ket-qua/checks.py` (6 luật):**
   - Tích hợp 3 luật starter (`R_DAY`, `R_SIZE`, `R_PTS`) + `R_DUPLICATE` (Văn) + `R_REVERSE` (Vũ) + `R_OFFSET` (Minh).
   - Đã chạy thử không lỗi trên các bản tác giả hiện có:
     - `r1_L1_T.csv`: `58` cuboid `≤ 50 m`, `16` cờ
     - `r1_L2_T.csv`: `68` cuboid `≤ 50 m`, `6` cờ
     - `r1_L3_T.csv`: `94` cuboid `≤ 50 m`, `6` cờ

## Việc còn chờ để Minh chốt `script_report.md` và `audit_log_r1.csv`

- Sau khi nhóm xong Vòng 1 (`r1_L*_K1.csv`, `r1_L*_K2.csv` và các `audit_log_r1.csv` cá nhân), Minh merge nhánh này vào `main`, gom `ket-qua/audit_log_r1.csv` rồi chạy `scripts/script_eval.py` và `scripts/audit_report.py`.
