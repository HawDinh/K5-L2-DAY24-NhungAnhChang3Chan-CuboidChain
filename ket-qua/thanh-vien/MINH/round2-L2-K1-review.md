> **Đã áp dụng sau MINH duyệt O7:** task45/job44 đã lưu 7 cờ occluded và đọc lại toàn bộ 65 hộp; hình học/lớp/ID và mọi trường khác không đổi. Đã xuất `snapshots/r2_L2_K1.csv`, ghi 7 lỗi E8 vào audit MINH vòng2 lượt2. VAN có thể nhận K2 theo `round2-L2-K1-handoff.md`. Những câu chờ duyệt/chưa áp dụng bên dưới là hồ sơ lúc đề xuất; các ca giữ nguyên vẫn cần K2 rà, chưa ký đạt toàn task.

# K1 L2 vòng 2 — chờ MINH duyệt

Task 45 / job 44: http://localhost:8080/tasks/45/jobs/44.
Đầu vào VU: `snapshots/r2_L2_T.csv`, 65 hộp, 6 frame (45 Car, 15 Cyclist,
4 Truck, 1 Bus). API đọc lại khớp toàn bộ ID/hình học/occluded đầu vào;
không có track/tag. **Chưa sửa CVAT, chưa xuất K1 cuối, chưa bàn giao K2.**

## Phạm vi rà

AI hỗ trợ MINH đã xem 6 montage với 42 camera và BEV, ảnh cắt theo cả 65 ID;
soi camera đối chiếu/lát cắt điểm ở các ca nghi vấn. Có chẩn đoán điểm trong
hộp cho 65 ID và kiểm nền cho 5 ca. Không dùng Gold; các CR chưa được coach
duyệt không được coi là luật có hiệu lực. Đây không phải xác nhận độc lập
của người kiểm hoặc ký đạt chất lượng toàn task; chưa loại trừ hết vật thiếu.

Ảnh chỉ lưu riêng tại `local/r2-L2-K1-review/duyet.html`, không push dữ liệu VF.
Ledger đủ 65 ID: `round2-L2-K1-review-ledger.csv`. Nguồn API:
`round2-L2-K1-readback.json`. Số đo: `round2-L2-K1-diagnostics.json`.

## Đề nghị duyệt nhóm O — bật che khuất 7 hộp

Đổi riêng `occluded=0` thành `1`; giữ lớp, tâm, kích thước, yaw và số lượng.
E8 chỉ được ghi là lỗi đã quyết định sau khi MINH duyệt, không đưa ứng viên
chưa duyệt vào thống kê E1–E8.

| ID | Frame | Quan sát |
| --- | --- | --- |
| 7379 | s01f44 | Car phía xa bị các xe gần che phần thân; còn vật thật tương ứng, không xóa hoặc gộp với 7377. |
| 7395 | s01f44 | Van/Truck phía xa bị xe trắng phía trước che phần thân. Chỉ đề nghị occluded; lớp chở hàng/chở người chưa đủ rõ. |
| 7413 | s03f50 | Car phía xa bị hatchback trắng gần hơn che; giữ tâm và kích thước. |
| 7417 | s03f50 | Người và xe đạp có thật; lan can che phần chân/bánh trên camera đối chiếu. |
| 7419 | s03f50 | Người/xe bị Car trắng và lan can che một phần đáng kể; không xóa do ít điểm. |
| 7421 | s04f38 | Car bị lan can che phần thân ở góc camera bên; đối chiếu góc khác xác nhận xe, không sửa hình học. |
| 7437 | s05f19 | Car đen bị cây/cột và dải cây che trên các góc bên; còn phần thân xe nhận diện được. |

## Các ca giữ nguyên, cần phân xử hoặc K2 xem tiếp

| ID | Quyết định tạm và giới hạn |
| --- | --- |
| 7377 | Mức che tại góc xe gần chưa đủ chắc vượt ngưỡng; giữ occluded=0, không tính E8 đã xác minh. |
| 7385 | Cyclist phía xa trùng vùng cây/người khuất; chưa đủ phân biệt rider với cây, giữ chờ phân xử. |
| 7386 | Cyclist phía xa bị cây che; chưa đủ bằng chứng xóa hoặc đổi lớp. |
| 7392 | Cần phân biệt người đang đi xe với người đứng cạnh/dắt xe; giữ Cyclist, chưa chốt E4. |
| 7395 | Giữ Truck hiện tại: chưa thấy đủ thân hông/cửa sổ để phân biệt van chở hàng với van chở người. |
| 7451 | Giữ Car/occluded=1. 51 điểm, bị xe gần che; chưa xác minh E7. Fit nền 51/58 ô, gap 0.0131 m nên không đề nghị sửa đáy. |
| 7452 | Giữ Car/occluded=1. Cờ R_DAY/E2 chưa xác minh: không có ô nền đủ dùng; không sửa z theo ring percentile. |
| 7453 | Giữ Truck L=11.9724 m/W=2.8 m. Mặt trước có thật nhưng đuôi khuất; chỉ 2 ô nền, không tự rút chiều dài hoặc dịch tâm. |

Đặc biệt: không dịch tâm 7451 theo centroid mặt nhìn thấy, không hạ z 7452
theo nền phía đường khác, không suy chiều dài 7453 từ Truck L3 ở frame khác.
Hai cờ script hiện có (7451/E7, 7452/E2) vẫn là ứng viên, chưa được xác minh.

## Kiểm vật thiếu và bước sau duyệt

Xe trắng phía trước ở s03f36/cam03 chưa có hộp: chiếu LiDAR vào ROI cho 15
điểm, 14 điểm ở khoảng 63.4–63.7 m và một điểm nền xa hơn. Không thêm xe này
vì cụm quan sát ở ngoài 50 m; số đo ROI không phải phép xác định chính xác tâm.
Không tuyên bố những vật khác ngoài hộp đều đã được loại trừ E5.

Sau MINH duyệt nhóm O: đọc lại task45 để kiểm thay đổi đồng thời, chỉ áp dụng
7 cờ, Save, xuất `r2_L2_K1.csv` thực từ server; đối chiếu phải còn 65 hộp và
không đổi hình học. Ghi audit MINH lượt2 vòng2 theo ID trong bản T, rồi push
và bàn giao VAN kiểm K2 L2. Nếu đầu vào đã đổi ngoài kế hoạch, đối chiếu trước
khi ghi. Root không sửa task43 (VAN K1 L1) hoặc task44 (VU K1 L3).
