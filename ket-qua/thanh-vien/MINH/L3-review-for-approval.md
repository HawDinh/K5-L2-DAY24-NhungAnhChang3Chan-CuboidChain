> Cập nhật thay thế hướng dẫn chờ đồng bộ trước đây: MINH đã chọn tiếp tục local và yêu cầu chốt nhanh K1. Đã đọc lại API và xuất `snapshots/r1_L3_K1.csv` từ task44/job43, 94 hộp; audit K1 nằm tại `thanh-vien/MINH/audit_log_r1.csv`. Task online không đổi. Đây là K1 local có ngoại lệ quy trình được ghi trong `L3-K1-provenance.json`, chưa phải xác nhận coach hay đạt chất lượng. VU tiếp tục K2 trên task44 sau khi xong K1 L1; xem `NEXT-HANDOFF.md`.

# L3 · Kết quả rà AI để MINH duyệt

Trạng thái: **MINH đã duyệt trong chat, đã áp dụng đúng ba thay đổi trên bản sao local**. Task bản sao:
http://localhost:8080/tasks/44/jobs/43. Không coi đây là snapshot K1 chính thức
của task online, chưa ký đạt hoặc Release.

## Phạm vi và bằng chứng

- Nguồn: r1_L3_T.csv của VAN, 94 hộp trên 6 frame; dữ liệu gốc Data-VF và calib.json từng sequence.
- Đã rà tổng quan cả 6 frame qua 42 ảnh camera có chiếu hộp bằng calibration và BEV; cả 94 hộp có phép chiếu vào ít nhất một camera. Điều này không có nghĩa 94 hộp đều đúng.
- Soi riêng 7 đối tượng bên dưới trên hai camera phù hợp nhất và đối chiếu hình BEV/Side đã tạo. Các vật xa/che khuất chưa được chứng nhận đúng toàn bộ hình học.
- Trước khi sửa đã đọc lại task local 44, đủ 94 hộp khớp bản gốc. Sau khi MINH duyệt, đã lưu bằng API và đọc lại: đúng 3 trường thay đổi, giữ 94 hộp, mọi hình học/thuộc tính còn lại không đổi. Snapshot tác giả và task online không bị sửa.
- Ảnh bằng chứng nằm trong `local/L3-visual-review/`, không push ảnh lên fork Public. Tên ảnh chi tiết là `<source_server_id>_focus.jpg`; các ảnh tổng quan có tên frame.
- Phép chiếu QA dùng yaw và hộp thẳng đứng; roll/pitch nhỏ không được thể hiện chính xác trong hình chiếu. Lỗi rx=0,03 được xác minh trực tiếp từ CSV/API, không suy ra từ ảnh vẽ.

## A. Ba thay đổi cụ thể đề nghị duyệt

| Frame | ID local / ID nguồn | Đề xuất | Bằng chứng và độ chắc chắn |
| --- | --- | --- | --- |
| s01f27 | 7295 / 2013981746 | Đặt rx từ 0,03 về 0; giữ ry=0, yaw, tâm và kích thước | Vi phạm yêu cầu cuboid thẳng rx=ry=0. Camera cam01/cam06 xác nhận xe tải thật và hướng cabin hiện phù hợp. Chắc chắn cao về lỗi định dạng; sau dựng thẳng cần kiểm lại đáy. |
| s01f27 | 7291 / 2013981742 | Đổi occluded từ 0 sang 1 | Cam05/cam06: hàng cây/dải phân cách che phần dưới thân xe, vượt ngưỡng che khuất của R-NAC-01. Chắc chắn khá cao. Không tự đổi z theo cờ E2; hộp chiếu còn có dấu hiệu chưa bao khớp toàn thân, cần giữ ca hình học mở. |
| s02f42 | 7334 / 2013981786 | Xoay yaw 180°: 1,47 → 4,611592653589793 rad (84,2° → 264,2°), giữ tâm/kích thước | Xe trắng trong cam09/cam05 nhìn rõ mặt trước hướng về LiDAR; nó nằm phía y dương nhưng yaw hiện hướng +y, tức xa LiDAR. Đề xuất đổi về -y. Chắc chắn khá cao, cần MINH xem ảnh focus trước khi duyệt. |

Các giá trị đã duyệt lưu riêng ở `L3-review-proposals.json`. Đã áp dụng ba thay
đổi đã liệt kê trên bản sao; đọc lại API và so sánh trước/sau thành công.
Không tự ghi đè file T của VAN. Nếu cần chuyển về task gốc, dùng ID nguồn và
thống nhất cách bàn giao/chấp nhận lượt kiểm với nhóm/coach.

## B. Các ca giữ nguyên hoặc cần phân xử

| ID local / nguồn | Kết luận sau rà |
| --- | --- |
| 7353 / 2013981805, s04f10 | **Đề nghị giữ yaw 4,75 rad.** Camera cam03/cam01 cho thấy đuôi xe phía trước LiDAR; đầu xe đi theo -y, phù hợp yaw hiện tại. R_REVERSE có khả năng báo nhầm vì dùng hướng lân cận khác làn. Không xoay chỉ để hết cờ. |
| 7313 / 2013981764, s02f07 | **Chờ xác minh vật thật.** Cam09/cam08 vị trí hộp nằm sau hàng rào/cây, không thấy rõ thân xe; LiDAR chỉ 32 điểm trong hộp, dồn một góc. Có thể là vật bị che hoặc hộp ma/lệch tâm. Không xóa, không dời tâm theo R_OFFSET khi chưa phân biệt được. |
| 7357 / 2013981809, s04f10 | **Giữ chờ kiểm hình học.** Cam09/cam05 có xe thật sau hàng rào, bị xe khác/xe bus che một phần; cụm điểm dồn phía nhìn thấy có thể do che khuất. Giữ occluded=1, chưa đủ căn cứ dời tâm hoặc đổi chiều dài. |
| 7374 / 2013981826, s05f01 | **LOW_VISIBILITY, chưa chốt chiều dài 13,9 m.** Cam09/cam05 thấy rõ cabin/mặt trước xe tải, nhưng không thấy đuôi; Side có điểm chủ yếu tại một đầu. Không rút hộp về cabin hoặc xóa xe thật; chuyển phân xử chiều dài và khả năng có rơ-moóc. |
| 7291 / 2013981742, s01f27 | **Chưa sửa E2/kích thước.** Nền có độ dốc, đường đất ước lượng từ vòng điểm có thể lệch; ảnh chiếu cho thấy hộp chưa bao khớp xe nhưng chưa đủ căn cứ chọn tâm/z/kích thước thay thế chính xác. |

## C. Giới hạn và cách ghi hồ sơ

- Đây là rà tổng quan toàn bộ 94 hộp và rà sâu các ca nghi vấn, không phải kiểm Gold hoặc đo recall E5. Chưa thể kết luận mọi vật đủ điều kiện đều đã có hộp.
- Không chép toàn bộ cờ script thành lỗi trong audit. Chỉ ghi các lỗi đã xác minh, ghi người rà là AI hỗ trợ/MINH duyệt, và giữ ca chưa rõ ở danh sách phân xử.
- Bản local đã xuất ở `L3-local-approved.csv` (ID local kèm source_server_id), nhật ký hỗ trợ ở `L3-local-approved-audit.csv`. Lỗi rx lưu riêng trong JSON vì không tự đặt mã E9/E10 chưa thống nhất. Chưa xuất r1_L3_K1.csv vì task online chưa được cập nhật và nhóm chưa xác nhận cách tiếp nhận lượt rà bản sao. Không thay lượt K2 độc lập của VU.
- Số hộp dự kiến vẫn 94 nếu chỉ áp dụng ba thay đổi ở mục A; chưa đề nghị thêm/xóa hộp nào.
