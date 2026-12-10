> Bản sau sửa đã xuất POST_REVIEW 48/65/92 hộp; xem post-review-summary.md và qc5-input.md. Các nhóm G1/G2/O1 đã áp dụng, không còn chờ duyệt. Chưa thực hiện QC5/Gold.

> **Cập nhật11/12/2026:** đã có đủT/K1/K2vòng2,205hộpK2; xem [trạng thái và bước tiếp theo](round2-integration.md). Nội dung bên dưới giữ lịch sử giai đoạn chuẩn bị; không nạp snapshot cũ hoặc làm lại lượt đã bàn giao. QC5/Gold vàcoachapproval chưa xong.

# Rà trước khi duyệt và thứ tự hoàn thành lab24

Trạng thái: đã rà CSV và cờ hình học ngoại tuyến; chưa hoàn thành lượt K1/K2
trên task tác giả, chưa sửa nhãn thay nhóm, chưa khóa v1 hoặc nghiệm thu Release.
Nguồn: main có L1 T tại `1eed1a1`, VU `fd434ee`, VAN `24ce0b0`, MINH `4276b40`.

## 1. Kết quả đã kiểm

| Phần | Snapshot T | Trong 50 m | Cờ từ 6 luật | Việc cần duyệt |
| --- | ---: | ---: | ---: | --- |
| L1 | 58 | 58 | 16 | VU kiểm K1, VAN kiểm K2; không coi lượt tác giả đã rà là hai lượt này |
| L2 | 70 | 68 | 6 | VAN kiểm K1 rồi MINH kiểm K2 trên máy VU |
| L3 | 94 | 94 | 6 | MINH kiểm K1 rồi VU kiểm K2 trên job online của VAN |

Đã kiểm frame theo lịch và khóa `(frame,id)` không trùng. Chi phí sửa L1 từ
r0 đến T là 14,2 so với vẽ mới 58, tiết kiệm 75,5%; đây là chỉ số công sửa theo
công thức lab, không phải độ chính xác nhãn. Ba luật đề xuất đạt 18/18 test tự tạo
(VU 8, VAN 6, MINH 4). Bộ tích hợp chạy được trên cả ba snapshot tác giả.

Danh sách đầy đủ: [review_candidates.json](review_candidates.json). Các cờ là
ứng viên chờ xác minh; chưa đưa vào audit chính thức hoặc đếm thành lỗi thật.

### L2: kiểm phạm vi và các cờ

- Ngoài 50 m: `s01f44 #4830` (59,65 m), `s03f36 #4831` (65,55 m). Đối chiếu guideline và xử lý trên task của VU; chưa xóa bản tác giả trong Git.
- E2: `s03f50 #4778`, `s05f19 #4824`, `s05f19 #4836`.
- E3: `s05f19 #4837`, Truck rộng 4 m.
- E7 bổ sung từ R_OFFSET: `s01f44 #4729`, `s04f38 #4798`.
- Link localhost của VU không phải task trên máy MINH. Cần kiểm trên máy VU hoặc địa chỉ truy cập từ xa thực tế, không nạp snapshot sang máy khác và gọi đó là task gốc.

### L3: xem cả camera và LiDAR trước khi sửa

- `s01f27 #2013981746`: CSV lưu `rx=0.03`, chưa thẳng đứng theo guideline; phải lưu hộp thẳng trên CVAT rồi xuất lại snapshot K1, không chỉ bỏ cột rx/ry để qua bộ kiểm.
- E2 `s01f27 #2013981742`: hình Side có đáy lệch đường nền do script ước lượng; mặt đường có độ dốc nên chưa tự kết luận cần hạ/nâng hộp.
- E7 `s02f07 #2013981764`: cụm điểm thưa và dồn một phần hộp; cần camera phân biệt che khuất với lệch tâm.
- E1 `s02f42 #2013981786`, `s04f10 #2013981805`: kiểm đầu/đuôi trên camera, không xoay 180 độ chỉ vì lân cận có hướng khác.
- E7 `s04f10 #2013981809`: chỉ một phía thân có nhiều điểm, cần đối chiếu camera trước khi dời tâm.
- `s05f01 #2013981826`: Truck dài 13,9 m, LOW_VISIBILITY; Side cho thấy cụm điểm thân rõ tập trung ở một đầu. Chưa đủ căn cứ xác nhận chiều dài hoặc rút ngắn. Giữ chờ phân xử.
- Đã xem 6 hình BEV/Side của L3 tại `local/review_L3_bev/`; ảnh không push lên GitHub.
- Trình duyệt hiện mở job online nhưng yêu cầu đăng nhập; chưa truy cập được canvas để hoàn thành kiểm trực tiếp.

## 2. Mốc người dùng duyệt trước khi chốt

1. Bản guideline v0 từ VU đã làm rõ R-NAC-01 (điều kiện nhìn thấy và điều kiện bật occluded riêng). Chưa ghi đồng thuận của cả nhóm nếu chưa có xác nhận.
2. Duyệt từng ca dự kiến sửa sau khi xem camera/LiDAR; giữ ca mơ hồ trong danh sách chờ, không suy đoán.
3. L3 online khác mô tả local trong RULES.md; ghi cách làm thực tế và xác nhận với coach nếu cần ngoại lệ.
4. r0 L3 lịch sử còn thiếu. Tìm bản export gốc nếu thực sự đã có; nếu không có, ghi thiếu và hỏi coach cách chấp nhận hồ sơ, không dựng r0 giả từ bản T.

## 3. Vòng 1: hoàn thành đủ chuỗi rồi mới đo

Theo thứ tự mỗi phần: T → K1 → K2. Save và xuất snapshot sau từng lượt trước khi
bàn giao; ghi audit ngay khi quan sát lỗi. Mỗi người chỉ ghi lỗi đã xác minh,
đúng mã tác giả/người kiểm/lượt/frame/ID của snapshot trước lượt kiểm.

- L1: đã có T; VU xuất `r1_L1_K1.csv`, VAN xuất `r1_L1_K2.csv`.
- L2: đã có T; VAN xuất `r1_L2_K1.csv`, MINH xuất `r1_L2_K2.csv`.
- L3: đã có T; MINH xuất `r1_L3_K1.csv`, VU xuất `r1_L3_K2.csv`.
- Gom nhật ký cá nhân thành `ket-qua/audit_log_r1.csv`, giữ một tiêu đề, không thêm lỗi từ cờ chưa xác minh.

Chạy tại gốc repo, sau khi đã đủ snapshot T/K1 và audit:

```powershell
$env:DATA_VF = 'C:\Users\ADMIN\Downloads\Data-VF\Data-VF'
.\.venv\Scripts\python.exe -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "$env:DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
.\.venv\Scripts\python.exe -X utf8 scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
.\.venv\Scripts\python.exe -X utf8 -m labkit --checkpoint round-1
```

Máy VU/VAN dùng đường dẫn VF thực tế của mình. Kiểm checkpoint hiện còn thiếu
audit nhóm, 6 snapshot K1/K2 và r0 L3; việc kiểm chưa đạt là đúng trạng thái.
Chưa có đầu vào audit hợp lệ nên chưa tính precision/recall thực.

## 4. Vòng 2, QC và nộp bài

1. VU dùng báo cáo vòng 1 hoàn thiện member_report_v0; mỗi người chốt một chỉ số/mục tiêu cải thiện trước vòng 2.
2. Ghi ít nhất 3 đề xuất vào cr_form.csv với bằng chứng thật; chỉ áp dụng thay đổi đã duyệt vào guideline_v1, ghi changelog.
3. Theo schedule_r2: giữ tác giả/frame, đổi K1/K2. Chạy checks trước mỗi lần chuyền, xử lý cờ hoặc ghi lý do. Xuất 9 snapshot r2 T/K1/K2 và audit vòng 2.
4. Đo vòng 2 bằng script_eval với `--round 2 --schedule ket-qua/schedule_r2.csv`, hoàn thiện member_report_v1 và script_report.
5. Khóa ba bản r2 K2 + guideline v1 + commit. VAN lấy mẫu QC5 ít nhất 60 hộp trong 50 m, đủ hạn ngạch và quét frame E5; seed QC ghi riêng. Giữ Hold nếu thiếu bằng chứng.
6. Chỉ ghi Gold từ số coach công bố; hoàn thiện PDF 5 trang bằng bảng/biểu đồ/sơ đồ, không đưa ảnh dữ liệu vào fork.
7. Chạy `python -m labkit --checkpoint qc`, rồi `--checkpoint submit`; soát file staged, push và mỗi người nộp URL fork lên LMS theo hạn coach cho phép. Checkpoint chỉ kiểm hình thức.
