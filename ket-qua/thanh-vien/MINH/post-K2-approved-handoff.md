# Minh bàn giao bản sau G1/G2/O1

Đã kết thúc sửa task43/job42 và task45/job44. Bộ hiện tại gồm ba snapshot
POST_REVIEW: L1 48 hộp, L2 65, L3 92. L3 chỉ xuất lại, không sửa nhãn.
#7392 L = 0,8 m và occluded = 1; #7243 L = 0,6 m, W = 0,7 m.
Mọi trường khác giữ nguyên; giữ #7454 và giữ xóa #7244/#7245/#7279.

Đã tích hợp Văn a6910c3. PRE_QC_CONFIRM là bản trước duyệt G1/G2/O1 của Minh;
không import bản đó lên CVAT hiện tại hoặc nói Văn đã duyệt hình học mới.
Audit T/K1/K2 không đổi. Log sửa bổ sung của Minh riêng, không tính như lượt
K2 của Văn/Vũ. Còn 13 cờ ứng viên; chưa xác nhận toàn thân/Gold hoặc Release.

Nguồn chuẩn: ket-qua/post-review-summary.md, post-review-state.json,
qc5-input-manifest.json và qc5-input.md. Khi nhận bước QC, kiểm đúng hashes
đầu vào và guideline; không dùng K2 cũ thay bộ POST_REVIEW.
