# Bàn giao K2 L3 sau Vũ duyệt — 11/12/2026

## Cập nhật cuối: Truck 7374 dài 7 m; 7291 chốt không sửa

Hai xác nhận mới thay thế trạng thái chờ bên dưới: người dùng chốt **“7374 chốt truck dài 7m”**, sau đó **“7291 chốt không sửa”**.

- AI đã sửa riêng chiều dài local #7374 từ 13,9 xuống **7,0 m** trên task44/job43, Save, đọc lại dữ liệu đã lưu và xuất lại K2. Tâm, yaw, rộng 2,86 m, cao 3,45 m và occluded=1 giữ nguyên.
- #7291 giữ nguyên hình học/thuộc tính theo quyết định chốt không sửa. Không ghi E2 là lỗi xác nhận.
- #7313 vẫn đã xóa; #7357 giữ; #7353 giữ hướng. **Không còn ca chờ trong năm ca ưu tiên này.** Điều đó không xác nhận toàn bộ 93 hộp đạt hoặc hoàn tất quét E5.
- Audit VU hiện có hai lỗi K2 L3: E6 #7313 và E3 #7374, đều lượt 3, ID local K1. Ba lỗi K1 L1 giữ nguyên.
- K2 vẫn **93 hộp / 6 frame**. So với bản 40ef8d3 chỉ trường l của #7374 đổi 13,9 → 7,0; mọi trường khác không đổi trong sai số <1e-9. So với K1 thêm khác biệt xóa #7313.
- SHA256 snapshot K2 hiện tại: `32722e36432218ad136ed46a0ec3c9d692a43d9890af0d157bc5afcad3ad2150`. Bản trước 7 m còn trong lịch sử commit `40ef8d3`; dữ liệu đọc lại và bản sao trước/sau giữ ở local.
- Nhật ký quyết định, provenance và cờ script sau sửa đã cập nhật. Cờ còn lại không tự biến thành lỗi thật; giới hạn quan sát trước đó vẫn được lưu trong lịch sử.
- **Cờ mới sau sửa #7374:** R_PTS/E6, hộp 7 m giữ tâm cũ chứa dưới 5 điểm LiDAR. Camera có xe tải thật; cờ chưa phải lỗi E6 được xác nhận. Ghi ứng viên hậu kiểm trong provenance để MINH đối chiếu vị trí/cụm điểm. Không tự dịch tâm, không xóa xe, không tự đổi lại chiều dài người dùng đã chốt. Các quyết định chờ trước đó đã được người dùng chốt; cờ mới này vẫn chưa được xác minh.

MINH fetch nhánh `vu-k2-l3-20261210` để nhận cập nhật rồi gom audit và chạy lại báo cáo phụ thuộc. Không sửa file MINH hoặc các báo cáo nhóm trong lần này; bản online của VAN không đổi.

## Lịch sử sau duyệt lần đầu — thay thế bởi cập nhật cuối ở trên

**Trạng thái hiện tại thay thế phần lịch sử bên dưới.** Vũ đã duyệt trong chat: “7291 chờ; 7313 xóa; 7357 giữ; 7374 chờ; 7353 giữ hướng.”

| ID local K1 | Quyết định Vũ | Kết quả đã lưu |
| --- | --- | --- |
| 7291 | Chờ | Giữ hình học và occluded=1; chưa chốt đáy/kích thước. |
| 7313 | Xóa | AI xóa đúng hộp s02f07 trên task44/job43 rồi Save. |
| 7357 | Giữ | Giữ tâm và occluded=1; không ghi E7 là lỗi xác nhận. |
| 7374 | Chờ | Giữ Truck dài 13,9 m và LOW_VISIBILITY chờ phân xử. |
| 7353 | Giữ hướng | Giữ yaw=4,75 rad. |

Đã xuất lại `r1_L3_K2.csv` từ dữ liệu CVAT local sau Save: **93 hộp / 6 frame**. So với K1: chỉ xóa ID 7313, không thêm hộp, toàn bộ trường CSV của 93 hộp còn lại không đổi (sai số <1e-9), rx=ry=0. SHA256 bản hiện tại: `67eb90990cf881a72e5edd2353524886e1f5abf7cd5f33574667467ecfbc58c4`.

`audit_log_r1.csv` thêm đúng một dòng E6/chinh cho s02f07 #7313, tác giả VAN, người kiểm VU, lượt 3. Ghi nguồn T vì có trong T và không đổi ở K1; r0 L3 thiếu nên chưa truy nguồn PL. Không ghi E7 cũ của script thành lỗi thật. Ba dòng K1 L1 giữ nguyên. Nhật ký quyết định năm ca cập nhật trong `K2-L3-review-audit.csv`; provenance và cờ sau sửa đã cập nhật.

Chỉ còn **7291 và 7374** chờ phân xử. Xác nhận năm ca không đồng nghĩa toàn bộ 93 hộp đạt hoặc đã quét đủ E5. Không ghi Gold/Release, không làm K2 L1 thay Văn. Task online của VAN không đổi; ngoại lệ bản sao local chưa có xác nhận coach.

Bản K2 94 hộp trước duyệt giữ trong lịch sử commit `f637d04`; bản sao local trước/sau và JSON đọc lại không push. Nhánh này đã fetch/ghép main đến `c518cc1` trước cập nhật. Không sửa file MINH hoặc L1/L2 trong lần này.

**MINH tiếp nhận:** fetch nhánh `vu-k2-l3-20261210`, tích hợp snapshot/audit mới rồi gom audit nhóm và chạy lại báo cáo phụ thuộc. Báo cáo/audit nhóm trên main trước cập nhật này chưa phản ánh lần xóa 7313; không coi các số cũ là đã được cập nhật.

## Lịch sử trước khi Vũ duyệt (được thay thế bởi cập nhật phía trên)

Đã đọc `MINH/NEXT-HANDOFF.md` và provenance K1 từ commit `09c9cc0`. K1 L1 đã push vào main tại merge commit `5d2b3e4` trước khi mở K2 L3. Công việc K2 ở nhánh riêng `vu-k2-l3-20261210` trong worktree riêng; không đổi nhánh ở checkout chat khác.

## Kết quả thực tế

- Task local 44 / job 43 trên máy MINH; snapshot đầu vào `r1_L3_K1.csv` có 94 hộp.
- Theo yêu cầu ưu tiên tốc độ, AI rà nhanh năm ca ưu tiên, mở trực tiếp từng ID local trên CVAT và Top/Side/Front. Đối chiếu thêm ảnh focus camera và BEV/Side local đã có, dùng bảng ánh xạ source/local của MINH. Không tuyên bố rà đầy đủ 94 hộp hoặc quét đủ E5.
- Không có thay đổi nhãn mới. Đã bấm Save trên job 43, đọc lại toàn bộ dữ liệu đã lưu qua Django ORM CVAT local và xuất `ket-qua/snapshots/r1_L3_K2.csv` thật; không sao chép K1 để giả xuất.
- K2 có 94 hộp / 6 frame. Đối chiếu theo ID local: không thêm/xóa hộp, mọi trường CSV giữ nguyên so với K1 (sai số số thực <1e-9); tất cả cuboid rx=ry=0. Giữ cả ba sửa đổi MINH đã duyệt ở K1.
- Chạy lại 6 luật: 5 cờ, lưu `K2-L3-script-flags.csv`. Cờ không phải lỗi đã xác minh.
- Snapshot K2 SHA256: `c7cb11f25fd24771ceb17630836b77db0c92fbdb1085e2fbbcf48420e4597b57`.

## Audit và ca chờ

Nhật ký lượt rà ở `K2-L3-review-audit.csv`, dùng ID LOCAL của bản K1, lượt 3, vai được giao VU; cột observed_by ghi rõ AI. Chưa nhận xác nhận từng ca của Vũ trong chat cho L3. Không gán nhận xét AI thành Vũ đã xác nhận.

Không có lỗi mới được xác minh nên không thêm dòng vào `audit_log_r1.csv`; ba dòng E6 K1 L1 của Vũ giữ nguyên. Không ghi dòng lỗi rỗng hoặc biến các cờ thành lỗi để đủ hồ sơ. Số lỗi mới chưa xác minh không có nghĩa toàn bộ nhãn đúng.

| Frame | ID local K1 | Kết quả rà nhanh |
| --- | --- | --- |
| s01f27 | 7291 | Giữ occluded=1. Chưa đủ căn cứ sửa đáy/tâm/kích thước trên nền dốc và phần thân bị cây che. |
| s02f07 | 7313 | Giữ chờ phân xử vật thật sau hàng rào; 32 điểm dồn góc chưa đủ kết luận hộp ma hay lệch tâm. |
| s04f10 | 7357 | Giữ xe thật bị che và occluded=1; chưa dời tâm theo cụm điểm một phía. |
| s05f01 | 7374 | LOW_VISIBILITY; giữ Truck dài 13,9 m, chưa thấy đuôi để chốt chiều dài/rơ-moóc. |
| s04f10 | 7353 | Giữ yaw=4,75 rad; camera thấy đuôi xe, cờ R_REVERSE có khả năng báo nhầm. |

Đây là bản xuất sau lượt rà nhanh có giới hạn, chưa phải xác nhận đạt chất lượng hoặc Vũ sign-off độc lập đầy đủ. Bốn ca chưa rõ vẫn mở; chưa có kết luận Gold/Release. L3 tiếp tục dùng bản sao local theo MINH chọn, task online của VAN không đổi; ngoại lệ quy trình chưa có xác nhận coach.

Không sửa L1/L2 trong lượt K2 này, không sửa file MINH, không làm K2 L1 thay Văn hoặc tạo vòng 2. MINH có thể fetch nhánh trên để tích hợp snapshot và nhật ký, đồng thời giữ các ca chờ trong báo cáo.
