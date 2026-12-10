# Văn chốt bốn ca trước QC5 — 11/12/2026

Nhánh `lab24/van-pre-qc-confirm`, từ main mới nhất `001ecba`.
Sau khi xem đồng thời ba ảnh L1 trước xóa và ảnh Pedestrian7392 hiện tại,
Văn chốt qua người dùng đúng thứ tự: **giữ xóa / giữ xóa / giữ xóa / giữ hình học**.

| Phần/frame | ID | Quyết định Văn | Đọc server thực tế |
| --- | --- | --- | --- |
| L1/s04f52 | 7244 | Giữ xóa | Không có hộp; không khôi phục |
| L1/s04f52 | 7245 | Giữ xóa | Không có hộp; không khôi phục |
| L1/s05f32 | 7279 | Giữ xóa | Không có hộp; không khôi phục |
| L2/s01f44 | 7392 | Giữ hình học Pedestrian hiện tại | L=1,5567818292620632;W=0,49116960656951936;H=1,7285429933774645m,giữ nguyên tâm/yaw/occluded |

## Xác minh và xuất

AI đọc hai task43/job42 và task45/job44 bằng Django ORM của CVAT local
qua docker exec, chỉ đọc; không tạo token hoặc sửa nhãn/quyền.
Đã đối chiếu mọi ID/frame/lớp/hình học/occluded với hai snapshot K2 hiện hành
trên main,khớp đầy đủ. L1=48hộp,L2=65hộp;rx=ry=0,Shape,tâm≤50m.
Giữ nguyên người7454 do Minh/Vũ khôi phục; không phục hồi7446 hoặc nạp bản cũ.

Server đã đúng quyết định mới nên không phát sinh Save/chỉnh sửa nhãn.
Xuất lại trực tiếp từ server thành hai bản xác nhận riêng:

- `ket-qua/snapshots/r2_L1_PRE_QC_CONFIRM.csv`:48hộp/6frame.
- `ket-qua/snapshots/r2_L2_PRE_QC_CONFIRM.csv`:65hộp/6frame.

Giữ nguyên snapshot K2 đã bàn giao và lịch sử T/K1. Hai bản mới có cùng
nội dung nhãn với K2 hiện hành, córx/ry để truy vết; không dùng bảncopy
thay cho xuất server. Hash trong `pre-QC-four-case-confirmation.json`.
Không đọc/ghi taskL3. Ảnh/data/readback kỹ thuật ởlocal,không commit public.

## Phạm vi xác nhận / bàn giao Minh

Văn xác nhận quyết định xử lý sau xem ảnh. AI chuẩn bị ảnh,đọc server,
đối chiếu và xuất snapshot. Không tuyên bố Văn đo lại toàn thân hoặc độc lập
rà mọi hộp. Quyết định giữ xóa không tự xác nhận E6 hoặc loại trừ E5;
giữ hình học7392 không biến kích thước thành Gold hoặc làm mất cờscriptE3.
Không thêm dòng lỗi mới vào audit E1–E8 vì lượt này không sửa/phân loại lỗi mới.
Log riêng: `pre-QC-four-case-decisions.csv`.

Đã đóng bốn quyết định chờ Văn trong bộ ảnh này. Nhờ Minh tích hợp xác nhận
vào hồ sơ tổng hợp; phần giới hạn bằng chứng vẫn giữ khi lấy mẫu QC.
Chưa bắt đầu QC5,không điền qc5.csv/qc5-frames.csv hoặc kýRelease.
Việc khóa lô,guideline/CRcoach,framekhó,Gold và r0L3 lịch sử vẫn theo
`round2-integration.md` và `decision.md` của main. Không tự đổi trạng thái
chung từHOLD. Chưa gửi tin nhắn trực tiếp thay người dùng.
