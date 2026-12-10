> **Phiên bản hiện tại:** đã áp dụng G1/G2/O1 và tích hợp Văn a6910c3. Dùng ba snapshot POST_REVIEW 48/65/92 hộp, còn13cờ ứng viên; xem [bản sau sửa](post-review-summary.md). K2 và PRE_QC_CONFIRM bên dưới giữ lịch sử trước sửa, không phải nhãn live mới.

> Đã nhận main001ecba và15quyết địnhL1 tại37c8aca; snapshotK2 vẫn48/65/92. Rà bổ sung15cờ có đề nghị G1/G2/O1 chờMinh duyệt, xem [bảng rà](thanh-vien/MINH/post-K2-flags-review.md). Chưa thay bộK2 hoặc audit bên dưới.

# Tích hợp kết quả vòng 2 — 11/12/2026

Đã có đủ chín snapshot T/K1/K2 vòng 2, gồm **205 hộp K2**. API xác nhận cả ba
task khớp snapshot: không Track/Tag, rx = ry = 0, tâm trong 50 m. Đây là xác
minh lưu/xuất và tiếp nhận hồ sơ; **chưa khóa chất lượng, chưa hoàn tất QC5,
Gold hoặc Release**. Hồ sơ giữ rõ phạm vi AI hỗ trợ và các quyết định con người.

| Phần | Task/job máy Minh | T | K1 | K2 | Thay đổi ở K2 |
| --- | --- | ---: | ---: | ---: | --- |
| L1 | 43/42 | 51 | 47 | 48 | Vũ de5dd00: thêm #7454 thay người cũ #7446 sau Minh duyệt; 47 hộp khác không đổi. |
| L2 | 45/44 | 65 | 65 | 65 | Văn dc27414: #7377 bật occluded; #7392 Cyclist → Pedestrian; hình học không đổi. |
| L3 | 44/43 | 93 | 93 | 92 | Minh duyệt D1/O6: xóa #7326; bật occluded cho #7284, #7285, #7287, #7297, #7346, #7351; hình học còn lại không đổi. |

K1 L1 của Văn (0351518) xóa #7244, #7245, #7279, #7446. Các thao tác lúc đó
chưa phân loại lỗi nằm ở log riêng, không tự gán E6. Người ở vùng #7446 đã được
khôi phục thành #7454. Ba vùng xóa còn lại và một số ca giữ vẫn thiếu bằng chứng.
Tám quyết định K2 L2 của Văn đã đóng; không yêu cầu duyệt lại các quyết định đó.

## Snapshot và truy vết

`round2-integration.json` lưu commit nguồn, thay đổi K1 → K2 và số hộp theo lớp.
`round2-final-verification.json` lưu lần đọc API; tên “final” chỉ bản K2 hiện tại,
không phải ký nghiệm thu. SHA256 chuẩn hóa LF để tránh nhầm Git đổi CRLF/LF:

| Snapshot trong ket-qua/snapshots/ | SHA256 chuẩn hóa LF |
| --- | --- |
| r2_L1_K2.csv | `3228ea6b6f206241c4ed3da824d5b4ad69a0f94dcba693e75af5780a76be9bf3` |
| r2_L2_K2.csv | `1e084c65000786302b644e79dcb98a91783ceb1ee21e3d497baf6c37b66d5bc2` |
| r2_L3_K2.csv | `9b96f2f8d5b9a82d67e8b6a3138df2fe58184a06dcbfad788942d475872bdbf3` |

## Audit và script

`audit_log_r2.csv` gồm **17 dòng: 14 E8, 1 E6, 1 E4, 1 E5**; không chứa thao tác
chưa phân loại. Có 16 dòng nguồn T và một E5 nguồn K1: người cũ #7446 bị xóa
rồi khôi phục thành #7454. E5 để trống box_id vì đầu vào K1 không có hộp.

Đã chạy audit_report.py và script_eval.py trên sáu snapshot T/K1 trước sửa:
so được 16 lỗi, một E5 ngoài mẫu, 28 cờ, không khớp lỗi nào; recall và precision
tối thiểu bằng 0 trên audit này. Đây không phải Gold hoặc độ chính xác nhãn.
Các luật chưa phát hiện sai occluded/sai lớp; hộp cây #7326 có 29 điểm nên
luật ít điểm không bắt được. Không coi 28 cờ chưa có audit là 28 cờ sai.

Quét riêng K2 còn **15 cờ ứng viên**: L1 có 9, L2 có 3, L3 có 3; xem
`round2-K2-flags.csv`. #7392 có cờ mới E3 sau khi đổi sang Pedestrian: chiều
dài vẫn 1,5568 m theo quyết định Văn giữ hình học. Chưa xác minh lỗi kích thước;
cần đối chiếu người/xe khi QC. Giữ lớp đã duyệt, không tự thu hộp về kích thước chuẩn.

## Việc còn trước khi nộp bản cuối

1. Phân xử các giới hạn bằng chứng, nhất là ba vùng xóa L1 và hình học #7392.
   Quyết định giữ không thay phép đo toàn thân hoặc Gold.
2. Nhận coach duyệt ít nhất một CR, frame khó/bẫy và Gold thật. Guideline v1
   tiếp tục quy tắc v0 ở các mục có CR chờ duyệt.
3. Chốt cùng bộ snapshot/guideline/commit, lấy QC5 ít nhất 60 cuboid theo hạn
   ngạch và quét frame tìm E5. Hai CSV QC hiện chỉ có tiêu đề.
4. Tìm r0 L3 lịch sử hoặc xin coach chấp nhận thiếu; không dựng r0 từ T.
5. Đối chiếu Gold, cập nhật quyết định, slide và báo cáo cuối. PDF nộp trước
   giữ làm mốc lịch sử, chưa thay bằng báo cáo hoàn tất sau QC/Gold.

Cổng kiểm cấu trúc không kiểm thay chất lượng hoặc xác nhận coach. Hiện **HOLD**.
