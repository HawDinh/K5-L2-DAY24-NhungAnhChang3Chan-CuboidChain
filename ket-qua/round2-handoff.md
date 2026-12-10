> Sau Minh duyệt G1/G2/O1, nguồn đang dùng là bộ POST_REVIEW 205 hộp. Đã tích hợp Văn a6910c3; xem post-review-summary.md và qc5-input.md. Không nhập lại K2/PRE_QC_CONFIRM cũ.

> **Đã đủ9snapshotvòng2,K2=48/65/92,total205.** Không chạy lại prompt nhậnT/K1/K2 cũ bên dưới. Xem [tích hợp hiện tại](round2-integration.md) và member_report_v1.md; chưa khóaQC/Gold/Release.

# Vòng 2 - NhungAnhChang3Chan

> K1 L2 đã xuất65hộp sau MINH duyệt O7; VAN nhận K2 task45/job44 theo [bàn giao mới](thanh-vien/MINH/round2-L2-K1-handoff.md). Các prompt khởi động lượtT bên dưới giữ làm lịch sử, không import lại bản cũ.

## Nguồn bắt đầu đã chốt trên máy MINH

| Phần | Task/job | Snapshot trước vòng 2 | Hộp |
| --- | --- | --- | ---: |
| L1 | http://localhost:8080/tasks/43/jobs/42 | snapshots/r1_L1_POST_REVIEW.csv | 57 |
| L2 | http://localhost:8080/tasks/45/jobs/44 | snapshots/r1_L2_POST_REVIEW.csv | 65 |
| L3 | http://localhost:8080/tasks/44/jobs/43 | snapshots/r1_L3_POST_REVIEW.csv | 93 |

Đã áp dụng duyệt của MINH: khôi phục4 hộp với ID mới, thêm2 vật thiếu,
bật occluded4 hộp; trước đó đã sửa riêng tâm Truck7374. Giữ nguyên các snapshot
K2 vòng 1. SHA256 đầu vào tại `round2-baselines.json`; không import lại K2 cũ
lên task hiện tại vì sẽ làm mất sửa bổ sung.

Đọc `guideline_v1.md`: phần đang có hiệu lực giữ quy tắc v0. Ba CR chưa có
xác nhận coach, không áp dụng phần đề xuất. Theo mục 8.4 của lab, vòng 2 tiếp tục
theo v0 ở mục đang chờ duyệt. Chưa đạt yêu cầu coach duyệt ít nhất 1 CR; cần
bổ sung bằng chứng duyệt trước khi chốt hồ sơ cuối.

## Phân việc để không cùng sửa một task

| Lượt | MINH | VAN | VU |
| --- | --- | --- | --- |
| T | L1 - task43 | L3 - task44 | L2 - task45 |
| K1 | L2 - sau VU T | L1 - sau MINH T | L3 - sau VAN T |
| K2 | L3 - sau VU K1 | L2 - sau MINH K1 | L1 - sau VAN K1 |

Giữ tác giả/frame, đổi K1/K2 so với vòng 1 theo `schedule_r2.csv`.
Mỗi phần chuyển lượt riêng khi người trước đã kết thúc Save, xuất CSV và bàn
giao commit. Không cần đợi cả ba phần nếu phụ thuộc của phần mình đã đủ.
Mỗi chat dùng worktree riêng; không switch branch trong checkout chat khác.
Chỉ người đang nhận lượt được Save job đó; tài khoản CVAT dùng chung không
đồng nghĩa các thành viên đã kiểm hoặc xác nhận độc lập.

## Prompt cho tab Văn

```text
Tiếp tục Lab24 với vai VAN, có AI hỗ trợ và ghi đúng phạm vi Văn xác nhận.
Fetch origin/main mới nhất vào worktree riêng, giữ công việc chưa commit.
Đọc ket-qua/round2-handoff.md, round2-baselines.json, guideline_v1.md và schedule_r2.csv.

Bắt đầu lượt T vòng 2 của L3 tại http://localhost:8080/tasks/44/jobs/43.
Nguồn hiện tại r1_L3_POST_REVIEW.csv có93 hộp. Không nạp lại r1_L3_K2.csv.
Truck7374 giữL7m; MINH đã sửa tâm vềx=-0.2482419745,y=11.2500098450,
đọc lại có2910 điểm trong hộp. Đuôi xe vẫn thiếu căn cứ đo, không ký toàn hình học đạt.
7291 giữoccluded1;7353 giữyaw4.75;7357 giữ tâm/occluded1;7313 đã xóa.
Rà đủ6 frame theo phần hiệu lực của guideline_v1; CR cho_duyet chưa áp dụng.
Sau Save, xuất nhãn server thực thành ket-qua/snapshots/r2_L3_T.csv.
Ghi thay đổi tác giả tại thanh-vien/VAN/round2-author-log.csv,
không dựng audit kiểm chéo cho lượt chưa diễn ra. Commit/push nhánh riêng,
báo MINH và bàn giao VU làm K1 L3. Không đổi trạng thái lượt khác thành đã xong.

Sau khi MINH bàn giao r2_L1_T.csv: Văn kiểmK1 L1 task43/job42.
Ưu tiên Car khôi phục7448 cần căn lại hình học, người mới7449 bị bảng trạm che,
Car7450 gần50m, bốn thuộc tínhoccluded7187/7234/7243/7250 và van7280 còn nghi lớp.
Ghi lỗi đã xác minh vào thanh-vien/VAN/audit_log_r2.csv,round=2,luot=2,
box_id của bảnT; xuất r2_L1_K1.csv rồi bàn giao VU K2 L1.

Sau khi MINH bàn giao r2_L2_K1.csv: Văn kiểmK2 L2 task45/job44,
audit luot=3 theo ID bảnK1; xuất r2_L2_K2.csv rồi bàn giao MINH tích hợp.
Nếu chưa có đầu vào, dừng ở đúng phụ thuộc và báo tệp/commit đang chờ.
Không tự tạo snapshot bằng cách copy; luôn đọc trạng thái thực sau lượt kiểm.
```

## Prompt cho tab Vũ

```text
Tiếp tục Lab24 với vai VU, có AI hỗ trợ và ghi đúng phạm vi Vũ xác nhận.
Fetch origin/main mới nhất vào worktree riêng, giữ công việc chưa commit.
Đọc ket-qua/round2-handoff.md, round2-baselines.json, guideline_v1.md và schedule_r2.csv.

Bắt đầu lượt T vòng 2 của L2 tại http://localhost:8080/tasks/45/jobs/44
TRÊN MÁY MINH. Đây không phải task39 trên máy Vũ.
Nguồn hiện tại r1_L2_POST_REVIEW.csv có65 hộp. Không nạp lại bảnK1/K2 cũ62hộp.
MINH đã duyệt khôi phục: nguồn4729→local7451,4836→7452,4837→7453.
7451/7452 cóoccluded1. Truck7453 cóW2.8m, tâmx=-4.3494479114,y=46.9762671681;
226 điểm trong hộp. Chiều dài11.97m còn thiếu bằng chứng phần khuất, cần rà tiếp.
Rà6 frame theo phần hiệu lực guideline_v1; CR cho_duyet chưa áp dụng.
Sau Save, xuất nhãn thực r2_L2_T.csv, ghi round2-author-log.csv trong thư mụcVU,
commit/push nhánh riêng và bàn giao MINH kiểmK1 L2.

Sau khi VAN bàn giao r2_L3_T.csv: Vũ kiểmK1 L3 task44/job43;
audit round=2,luot=2 theo ID bảnT; xuất r2_L3_K1.csv bàn giao MINH K2 L3.
Không import K2 vòng 1 cũ làm mất tâm7374 MINH đã sửa.

Sau khi VAN bàn giao r2_L1_K1.csv: Vũ kiểmK2 L1 task43/job42;
audit luot=3 theo ID bảnK1, xuất r2_L1_K2.csv rồi bàn giao MINH tích hợp.
Nếu chưa đủ đầu vào, báo tệp/commit đang chờ. Không tự làm thay lượt của người khác.

Phần guideline owner: rà3 CR trong cr_form.csv, ghi ý kiến ở
thanh-vien/VU/guideline-v1-review.md. Chưa ghi coach đã duyệt nếu chưa có phản hồi.
Không sửa root guideline/cr_form đồng thời với MINH; gửi đề nghị qua file riêng.
```

## MINH tiếp tục

MINH làm T L1 trên task43, ưu tiên hình học7448, lớp van7280 và quét E5;
sau đó nhận K1 L2 và K2 L3 theo bảng trên. Sửa bổ sung vừa duyệt là đầu vào
cho vòng 2, chưa tự coi là lượt T vòng 2 đã diễn ra.

## Khi đủ vòng 2

Gom audit thật, chạy script_eval/audit_report vòng 2, hoàn thiện báo cáo thành viên.
Khóa ba bản r2_L*_K2 và commit/SHA256 trước khi lấy mẫuQC5; giữ nguyên lô trong
lúc QC. Cần coach chỉ định frame khó và cung cấp Gold. Không chuyển HOLD thành
Release chỉ vì đủ file hoặc không còn cờ script.

## Nội dung nhờ coach xác nhận (nhóm tự chuyển tiếp)

Nhóm NhungAnhChang3Chan đã chuẩn bị3CR trong cr_form.csv: xác nhận hướng
trên camera, kiểm nền cục bộ và kiểm hình học sau đổi kích thước vật bị che.
Nhờ coach duyệt/khước từ từng CR và cho biết đơn đổi yêu cầu khách ở T6.
Hiện nhóm giữ v0 cho các CR chờ duyệt theo mục8.4. Nhờ coach xác nhận cách
bàn giao L2/L3 bằng bản sao local trên máy MINH và xử lý việc thiếu r0 L3
lịch sử. Nhóm chưa ghi coach đã duyệt hoặc tự dựng r0.
