# Văn bàn giao lượt T vòng 2 L3 cho Vũ K1

Ngày 11/12/2026. Nhánh riêng từ origin/main `a8ddacc`:
`lab24/van-r2-l3-t`. Task 44/job 43 trên máy Minh.

Đã đọc round2-handoff, round2-baselines, guideline_v1 và schedule_r2.
Đầu vào đúng `r1_L3_POST_REVIEW.csv`: 93 hộp; SHA256 bản CRLF trên máy
`c82fe6cc4092ab45db348550435b96e5e0e56bb33e267947327d4d585a85609a`.
Đã đối chiếu ID, frame, lớp, hình học và occluded với trạng thái server thật.
Không import bản K2 cũ. Quy tắc hiệu lực là v0 trong guideline_v1;
không áp dụng CR-MINH-01..03 đang chờ coach.

## Phần đã thực hiện

AI dựng lại ảnh kiểm từ POST_REVIEW mới, xem đủ 6 frame / 42 ảnh camera và
6 BEV: s01f27, s02f07, s02f42, s03f24, s04f10, s05f01.
Rà chi tiết 7291,7353,7357,7374 bằng camera và lát LiDAR BEV/dọc/ngang thân.
Chạy 6 luật trên trạng thái server; còn 3 cờ ứng viên, không tự coi là lỗi thật.
Không thấy đủ căn cứ sửa thêm trong lượt hỗ trợ này; giữ nguyên 93 hộp.
Chưa rà từng hộp ở mọi góc hoặc chứng nhận đã loại hết lỗi/thiếu vật.

Đã lưu bằng SDK PATCH Truck7374 với toàn bộ trường giữ nguyên đúng giá trị
hiện tại (không nạp hình học từ snapshot lịch sử), rồi GET đọc lại xác minh
toàn bộ 93 shape dictionary không đổi. Xuất ngay từ annotation server sau lưu
thành `ket-qua/snapshots/r2_L3_T.csv`, giữ thêm rx/ry để truy vết thẳng đứng.
Đây là xuất server thật, không copy snapshot để tạo lượt mới.

## Những ca Vũ cần lưu ý khi K1

| ID local | Kết quả hỗ trợ lượt T | Trạng thái cần lưu ý |
| --- | --- | --- |
| 7291 | Giữ occluded=1, 247 điểm trong hộp | Cờ E2 còn; vòng điểm nền không phải mặt đường ngay dưới xe bị che, chưa đủ căn cứ sửa z/kích thước |
| 7353 | Giữ yaw=4,75, 669 điểm | Cờ R_REVERSE không đủ để xoay; camera đầu/đuôi ủng hộ giữ quyết định bàn giao |
| 7357 | Giữ tâm và occluded=1, 227 điểm | Cờ E7 còn; điểm tập trung một phía có thể do che khuất, chưa xác minh lệch tâm |
| 7374 | Giữ L=7 m và tâm x=-0,2482419745/y=11,2500098450; 2.910 điểm | Mặt trước được giữ; phần đuôi thiếu căn cứ đo, LOW_VISIBILITY chiều dài; không ký toàn hình học đạt |
| 7313 | Vẫn không có trong server/snapshot | Đã xóa trước vòng 2; không khôi phục từ K2 cũ |

Đây là quan sát và thao tác do AI hỗ trợ. Chưa nhận xác nhận ca mới độc lập
của Văn trong lượt này; các quyết định bàn giao trước được giữ đúng phạm vi,
không ghi lại thành Văn mới kiểm xác nhận. Nhật ký tác giả ở
`round2-author-log.csv`; không dựng audit K1/K2 chưa diễn ra.
Cờ script ở `round2-L3-T-flags.csv`, số đo và hash ở `round2-L3-T-manifest.json`.
Ảnh camera/LiDAR và bản sao kỹ thuật chỉ nằm trong local, không commit public.

## Bàn giao

Vũ nhận `r2_L3_T.csv` để kiểm K1 L3 task44/job43; dùng ID bản T vòng 2,
audit round=2,luot=2, xuất `r2_L3_K1.csv` rồi bàn giao Minh K2.
Không đổi trạng thái lượt của Vũ/Minh thành đã xong.

Văn nhận K1 L1 sau khi Minh đã Save/xuất/push `r2_L1_T.csv` và kết thúc thao tác
task43. Văn nhận K2 L2 sau khi Minh bàn giao `r2_L2_K1.csv`.
Chưa tự thực hiện hai lượt phụ thuộc này. Không sửa root guideline, trạng thái
nhóm, QC/Gold hoặc chuyển HOLD thành Release. Bàn giao qua nhánh, chưa gửi
tin nhắn trực tiếp thay người dùng.
