# Quyết định QC5: HOLD

Cập nhật 11/12/2026, Minh tổng hợp có AI hỗ trợ. Đủ T/K1/K2 vòng 2: K2 L1 có
48 hộp, L2 có 65, L3 có 92 — tổng 205 hộp trên 18 frame. Sau Minh duyệt G1/G2/O1,
API xác nhận cả ba task khớp POST_REVIEW. Phiên bản chuẩn bị QC được ghi tại
qc5-input-manifest.json; sửa đổi và hashes tại post-review-state.json.
Chốt phiên bản đầu vào không phải ký chất lượng hoặc hoàn tất QC.

## Căn cứ giữ lô

- Hai CSV QC mới có tiêu đề, chưa có mẫu/frame QC chính thức hoặc tỷ lệ nghiệm thu.
- Chưa nhận frame khó/bẫy do coach chốt, chưa lấy ít nhất 60 cuboid theo hạn ngạch.
- Chưa có coach duyệt ít nhất một CR. Guideline v1 tiếp tục v0 tại mục đang chờ.
- Chưa có Gold thật/kết quả chấm Gold. r0 L3 lịch sử còn thiếu; ngoại lệ kiểm
  trên bản sao local máy Minh chưa có coach chấp thuận.
- Văn đã chốt giữ xóa ba vùng L1. Minh đã sửa #7392 L = 0,8 m/occluded = 1
  và #7243 L = 0,6 m/W = 0,7 m. Hai cờ E3 hết; còn 13 cờ ứng viên và giới
  hạn bằng chứng ở các ca khuất. Không tự đếm cờ thành lỗi đã xác minh.
- Hồ sơ giữ phạm vi AI hỗ trợ và từng quyết định người xác nhận; chưa chứng
  minh đủ hai lượt kiểm độc lập bởi người cho mọi hộp.

## Điều kiện xét lại

1. Phân xử ca thiếu căn cứ, chốt cùng bộ snapshot/guideline/commit.
2. Nhận coach duyệt CR, frame khó, Gold và cách xử lý r0 L3/ngoại lệ quy trình.
3. Lấy QC5 ít nhất 60 hộp, ít nhất 10 mỗi L và 6 từ frame khó coach chỉ định;
   đủ hạn ngạch Truck/Bus và dải trên 30–50 m nếu có, không trùng khóa.
   Quét frame tìm E5 và ghi bằng chứng thật.
4. Áp dụng tiêu chí lab: lỗi nặng hoặc E5 nặng đã xác minh trong QC dẫn tới
   Rework; thiếu mẫu/căn cứ hoặc còn mơ hồ thì Hold. Chỉ Release khi đủ bằng
   chứng và tỷ lệ lỗi chính không vượt 5% cùng các điều kiện còn lại.

Mười bảy lỗi audit vòng 2 đã sửa trong các lượt tương ứng không tự trở thành
lỗi QC còn tồn. Chưa có QC/Gold thì không điền số dự kiến hoặc ký Release.
PDF nộp trước giữ mốc lịch sử; báo cáo cuối cập nhật khi có đủ bằng chứng.
