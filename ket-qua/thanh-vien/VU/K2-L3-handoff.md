# Bàn giao K2 L3 rà nhanh cho MINH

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
