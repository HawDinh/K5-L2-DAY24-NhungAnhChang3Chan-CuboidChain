# Rà hỗ trợ guideline owner VU — 11/12/2026

Nguồn: main `a8ddacc`, `guideline_v1.md`, `cr_form.csv`, guideline_v0 và bàn giao vòng2. Đây là ý kiến phân tích AI theo yêu cầu thực hiện prompt VU; chưa có xác nhận riêng Vũ duyệt ba CR và chưa có phản hồi coach. Không sửa root guideline/cr_form khi MINH đang tổng hợp.

## Phần đang có hiệu lực

Đồng bộ cách thực hiện với bàn giao: tiếp tục v0 ở cả ba mục CR chờ duyệt. Không đưa ngưỡng mới thành điều kiện đạt trong audit, không ghi coach đã duyệt. Nhãn POST_REVIEW do MINH duyệt là đầu vào đã sửa, không phải bằng chứng CR được coach chấp thuận.

| CR | Ý kiến rà hỗ trợ | Cần làm rõ trước khi duyệt |
| --- | --- | --- |
| CR-MINH-01 — hướng | Đề xuất có bằng chứng ca #7223/#7353: dùng camera nhận diện đầu/đuôi giúp tránh xoay nhầm theo hướng xe lân cận. Phù hợp yêu cầu xem camera đã có trong R-NAC-03. | Phân biệt bổ sung cách ghi bằng chứng với đổi quy tắc; không coi cờ R_REVERSE là lỗi thật. Khi không thấy rõ hướng, giữ phân xử; không tự quy định ca đó đúng. |
| CR-MINH-02 — nền | Không sửa z chỉ theo percentile là hướng rà hợp lý, nhưng ngưỡng12 ô/0,5m/sai số0,10m/slope0,20 là đề xuất chưa được kiểm định đủ trên các frame. | Làm rõ slope tính theo độ dốc không thứ nguyên hay đơn vị khác, ô nền phân bố quanh hộp và loại điểm thân xe thế nào. Xác minh trên ca nền dốc/che khuất và giữ ngưỡng đáy0,30m của v0. Thiếu ô nền nghĩa thiếu bằng chứng, không phải nhãn đạt. |
| CR-MINH-03 — vật bị che | Ca Truck7374 cho thấy đổi L giữ tâm có thể làm mất điểm khỏi hộp; cần kiểm lại mặt nhìn thấy và tâm sau đổi kích thước. | Ngưỡng mặt0,10m cần coach xác nhận cách đo. Số điểm cao không chứng minh chiều dài phần khuất đúng; không rút hộp về phần thấy được hoặc xóa xe thật để hết cờ. L2#7453 vẫn cần kiểm phần khuất dù có226 điểm. |

## Đề nghị gửi MINH/coach

- Trong `cr_form.csv`, mô tả quy tắc hiện tại ở CR02/CR03 đang kết thúc giữa câu/ký hiệu; đề nghị MINH chép đủ nội dung liên quan từ v0 khi cập nhật, để coach thấy rõ trước/sau. Không tự thay ở lượt này.
- Giữ cả ba trạng thái `cho_duyet`, cột người duyệt trống cho đến khi có phản hồi thật. Lưu ngày và nội dung duyệt/khước từ khi nhận được.
- Cần xác nhận ngoại lệ kiểm trên bản sao L2/L3 máy MINH và thiếu r0 L3 riêng; không lấy việc coach duyệt CR thay cho chấp thuận các ngoại lệ đó.
- Kết luận hiện tại chỉ là sẵn sàng đưa đề xuất cho coach xem; chưa đạt điều kiện có ít nhất một CR được coach duyệt, chưa khóa guideline cuối hoặc Release.
