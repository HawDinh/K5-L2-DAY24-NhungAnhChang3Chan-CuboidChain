# Lab24 - đã áp dụng phiếu Minh duyệt

Ngày 11/12/2026. Nhãn CVAT đã Save, đọc lại và xuất: **203 hộp / 18 frame**,
L1/L2/L3 = **48/65/90**. AI thao tác qua SDK theo JSON và Minh xác nhận trong chat.

- Bật occluded cho 7226, 7239, 7381, 7383, 7418, 7422; chỉ đổi thuộc tính này.
- Xóa L3 7299 và 7343 theo ghi chú Minh; không tự tính hai sự kiện xóa thành E6.
- Giữ 28 hộp còn lại theo ghi chú và câu trả lời làm rõ của Minh.
- Bỏ đề xuất thêm vật xanh s01f15; chưa có hộp ở đó nên không xóa nhãn khác.
- Không thay lịch sử T/K1/K2, PRE_QC_CONFIRM hoặc audit hai vòng.

## QC và báo cáo

Đã ghi qc5.csv đủ 60 hộp thuộc bản203 (20 mỗi L); giữ58mẫu sống sót và chọn
thêm7361/7325 bằng seed2026121102 trước khi xem. Hai mẫu mới chưa thấy lỗi mới
trên phần nhìn thấy; không yêu cầu sửa nhãn. Mẫu/6E8 ở đầu vào205 giữ ở nhật ký
lịch sử, không thay mẫu để xóa dấu vết phát hiện. Đã ghi qc5-frames.csv đủ3frame.

Các quyết định thao tác Minh đã đóng; không hỏi lại các ca giữ. Tuy nhiên có
20mẫu thiếu số đo hình học khuất để tự điền kết luận QC đúng/sai; giữ rõ giới hạn,
không tự biến quyết định giữ thành số đo đạt. Chưa tính tỷ lệ lỗi chính để Release.

Gold không có theo coach qua Minh: mọi chỉ tiêu so Gold là N/A. Hồ sơ QC/PDF
đã cập nhật số203. Bản cũ205 chỉ còn làm lịch sử; đầu vào hiện tại và SHA256
nằm tại qc5-current-input-manifest.json; phiên bản là commit chứa tệp manifest này.

## Còn thiếu ngoài các sửa nhãn đã duyệt

- Coach chỉ định frame khó hoặc chấp nhận ngoại lệ hạn ngạch6hộp khó.
- Thiếu r0 L3 lịch sử: cần nguồn gốc hoặc coach chấp nhận ghi thiếu; không dựng.
- Phản hồi3CR và việc dùng POST_REVIEW/bản sao local; phần v0 còn hiệu lực.
- Hồ sơ cá nhân, chứng cứ mục tiêu trước vòng2, exit ticket/LMS do từng người
  tự xác nhận/thực hiện; không ký thay hoặc tạo mục tiêu hồi tố.

**HOLD**, chưa ký Release. Đã hoàn tất Save và xuất các thay đổi được duyệt;
không tiếp tục rà hoặc sửa thêm nhãn trong lượt này. Commit và push theo Minh cho phép; chưa gửi coach hoặc nộp LMS.
