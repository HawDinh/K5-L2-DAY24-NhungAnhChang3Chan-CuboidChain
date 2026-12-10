# VAN bàn giao VU kiểm K2 L1 vòng 2

Ngày 11/12/2026. Nhánh riêng `lab24/van-r2-l1-k1` từ main `5e6de50`.
Task 43/job 42, máy Minh. Nguồn đúng `r2_L1_T.csv` 51 hộp, đã đọc server
đối chiếu toàn bộ ID/frame/lớp/hình học/occluded trước sửa. Không import
POST_REVIEW 57 hộp hoặc K2 vòng 1. Đọc bàn giao/provenance của Minh và
guideline_v1; chỉ dùng phần v0 hiệu lực, không áp dụng CR chờ coach.

## Quyết định của Văn

Văn xem 7 ảnh ưu tiên theo thứ tự 7243,7244,7245,7255,7279,7280,7446.
Người dùng chuyển 5 quyết định rồi 2 quyết định, xác nhận cả 7 lệnh tương ứng
đúng thứ tự ảnh: giữ / bỏ / bỏ / giữ / bỏ / giữ / bỏ.

| ID bản T | Frame | Văn chốt | Thao tác AI |
| --- | --- | --- | --- |
| 7243 | s04f52 | Giữ | Không đổi |
| 7244 | s04f52 | Xóa | Đã xóa |
| 7245 | s04f52 | Xóa | Đã xóa |
| 7255 | s05f32 | Giữ | Không đổi |
| 7279 | s05f32 | Xóa | Đã xóa; không bật occluded theo đề xuất ban đầu |
| 7280 | s05f59 | Giữ | Giữ lớp Car và toàn bộ hình học |
| 7446 | s02f23 | Xóa | Đã xóa |

Đây là xác nhận quyết định xử lý, chưa phải xác minh E6 cho bốn hộp bị xóa
hoặc chứng minh ba hộp giữ lại đạt hình học. Không suy diễn “bỏ” thành một
mã lỗi cụ thể. Quyết định tác giả Minh ở lượt T vẫn giữ riêng.

## Phần AI hỗ trợ và kết quả lưu

AI đã rà 6 montage dựng mới từ bản T: 42 camera và 6 BEV, quét cả vùng
không có hộp để tìm E5; chưa xác minh vật thiếu mới. Đã xem chi tiết camera,
BEV/lát dọc/lát ngang cho 10 ID ưu tiên (7 ca trên và 7448/7445/7450), cộng
5 hộp có cờ 7187/7197/7201/7234/7250. Đây là rà hỗ trợ có giới hạn,
không khẳng định mọi hộp đã được Văn quan sát độc lập hoặc không còn E5.

Đã kiểm trạng thái T: nhóm D cũ vẫn xóa; đáy7448=-1,780m;
occluded7201/7271/7272=1; Bus7445 giữL10,2m đã Văn duyệt;
Car7450 tâm48,865m giữ vị trí. Không sửa các trường này.

Đã Save qua CVAT SDK DELETE và GET đọc lại: đúng bốn ID bị xóa,
47 hộp giữ lại không đổi toàn bộ trường. Xuất trực tiếp annotation sau Save
thành `ket-qua/snapshots/r2_L1_K1.csv`, 47 hộp / 6 frame, ID local theo bản T,
Shape,rx=ry=0,tâm≤50m. Có cột rx/ry để truy vết. Không copy snapshot làm đầu ra.

- `round2-L1-K1-decisions.csv`: 7 quyết định giữ/xóa của Văn, không dùng làm
  ground truth lỗi E1–E8 khi chưa phân loại.
- `round2-L1-K1-flags-T.csv`: 9 cờ ứng viên trên bản T, không phải kết luận lỗi.
- `round2-L1-K1-manifest.json`: hash, nguồn, số đếm, phạm vi người/AI và save.
- `audit_log_r2.csv`: giữ nguyên; chưa có lỗi mới được phân loại xác minh để
  thêm audit. Không tạo dòng lỗi giả hoặc ghi quyết định xóa thành E6.
- Ảnh/data và backup trước sửa nằm local của worktree, không push public.

## Vũ tiếp tục K2

VAN đã kết thúc thao tác task43/job42. VU dùng `r2_L1_K1.csv` 47 hộp làm đầu
vào K2, audit round=2,lat=L1,nguoi_kiem=VU,luot=3,ID theo bản K1.
Không import lại bản T 51 hộp hoặc snapshot cũ. Save/xuất `r2_L1_K2.csv`,
commit/push và bàn giao Minh tích hợp. Không ghi K2 đã xong ở lượt này.

Các ca chất lượng còn cần chú ý: 7243 kích thước người bị che; 7255 tương ứng
độ sâu; 7280 còn nghi van chở người/hàng dù Văn chốt giữ; Bus7445 chiều dài
đã duyệt nhưng ban đầu là ước lượng; Car7450 gần50m và thưa điểm.
Quét lại E5 sau bốn quyết định xóa; quyết định bỏ không chứng minh vật không
đủ điều kiện gán. Chưa ký chất lượng toàn task/Release, không có số Gold.
Không sửa L2/L3; không thực hiện K2 thay Vũ. Bàn giao qua nhánh, chưa gửi
tin nhắn trực tiếp thay người dùng.
