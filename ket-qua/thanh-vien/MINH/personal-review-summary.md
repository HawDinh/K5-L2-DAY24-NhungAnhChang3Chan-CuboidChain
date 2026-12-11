> Cập nhật 11/12/2026: bộ nhãn hiện tại sau phiếu Minh duyệt là203hộp (48/65/90). Bản dưới giữ bằng chứng cá nhân ở các mốc trước; số205/92 và trạng thái chờ ở các đoạn lịch sử không thay trạng thái hiện tại. Gold không có theo coach quaMinh. Xem ../../completion-status.md và ../../qc5-current-input-manifest.json. Chưa phải chữ ký nghiệm thu cá nhân.

# Hồ sơ cá nhân Minh — bản cục bộ chờ Minh duyệt

Đinh Hữu Minh — 2A202603129. Nhóm NhungAnhChang3Chan, Lab24, L2.
Tài liệu ghi phần việc được giao, bằng chứng và các quyết định Minh đã xác nhận.
Phạm vi từng lượt được dẫn theo snapshot và nhật ký; bản này chưa gửi coach/LMS.

Các thành viên trực tiếp xem bằng chứng và quyết định giữ, sửa, xóa nhãn; AI hỗ trợ phân tích và thực thi thay đổi đã duyệt.

## Vai theo lịch và phần đã có hồ sơ

| Vòng | Tác giả | K1 | K2 |
| --- | --- | --- | --- |
| 1 | L1 | L3 | L2 |
| 2 | L1 | L2 | L3 |

Ngoài lịch, Minh phụ trách tích hợp Git, gom audit và script. Luật đóng góp
R_OFFSET nằm ở ket-qua/thanh-vien/MINH/rule_offset.py; test và giải thích đi kèm.
Không đổi các sửa bổ sung sau K2 thành lượt kiểm lịch sử của Vũ/Văn.

Các duyệt cụ thể của Minh đã có trong chat/provenance: D/G/O tác giả L1;
O7 ở K1 L2; D1/O6 ở K2 L3; G1/G2/O1 sau K2. Bộ sau sửa:205 hộp,48/65/92.
Các thao tác dựng hình, đo điểm, Save và xuất CSV được đối chiếu bằng nhật ký
SDK. Các quyết định được ghi đúng người đã xác nhận.

## Điểm yếu và hành động — đề xuất để Minh tự xác nhận

Audit vòng1 nguồnT của Minh ghi3E5 và1E6; K1 L3 của Minh còn2lỗi nguồnT doK2
ghi nhận. Vòng2 K1 L2 của Minh còn1E4+1E8 doVăn phát hiện. Số này từ audit,
không phải Gold hoặc phép đo chất lượng toàn diện; không so tổng lỗi hai vòng
như tỷ lệ cải thiện vì phạm vi rà khác nhau.

Đề xuất điểm yếu: tập trung vào hộp/script làm sót vật hoặc thuộc tính/lớp.
Hành động đề xuất: quét cả vùng không có hộp, đối chiếu camera với độ sâu,
ghi cờ che khuất và phân xử lớp riêng; giữ snapshot trước/sau để biết nguồn lỗi.
Mục tiêu có thể kiểm: đủ6frameL1 có log quét; mỗi ca thêm/xóa có bằng chứng
camera+LiDAR; không còn E5nặng đã xác minh chưa xử lý trước nghiệm thu.
Đây là mục tiêu đề xuất để Minh tự xác nhận; chưa ghi mục tiêu đã được chốt trước vòng 2.

## Lượt kiểm cục bộ hiện tại

Đối chiếu8tệp với commit nguồn7c39eb6; API cả3task khớp205hộp. Chọn60hộp
trước khi rà,seed2026121005,20mỗiL,códảixa vàTruck/Bus. Đã đối chiếu60mẫu và
8ca ngoài mẫu để rà đủ13cờ. Có6ứng viên sửaE8 rõ trên ảnh,1vùngE5 chưa định
danh;9cờ còn thiếu căn cứ,4cờ chưa xác minh lỗi sau đối chiếu cục bộ.
Chưa có xác nhận người dùng cho60kết quả này; chưa Save vì chưa xác nhận quyền
sửa độc quyền và phải giữ đầu vào QC. Không công bố kết quả hoặc sửa hồ sơ Văn/Vũ.

## Minh cần xem trước khi ký hồ sơ cá nhân

- Kiểm lại6caE8 và các ca mơ hồ trong gallery.html; riêng vùng xanhE5 phải định
  danh trước khi ghi lỗi nặng hoặc thêm hộp.
- Xác nhận bằng lời của mình điểm yếu, hành động và mục tiêu ở trên.
- Chờ Vũ bổ sung Gold/r0 và Văn phụ trách báo cáo/PDF; không tự điền kết quả.
- Xác nhận cách dùng bản sauK2/ngoại lệ máy với coach và bổ sung framekhó.

## Phiếu cá nhân và exit ticket

Theo SUBMISSION.md, phiếu ảnh cá nhân là bài tự luyện, cần Minh tự trả lời
trước khi mở gợi ý. Chưa nhận câu trả lời thật củaMinh nên không ghi phiếu
đã hoàn thành thay người học. Exit ticket3câu do coach phát/thu; chưa có
bằng chứng Minh làm/nộp hoặc điểm. Phần thực hành nhóm và hồsơ bằng chứng
ở trên có thể duyệt ngay; các xác nhận cá nhân này vẫn để Minh thực hiện.

Đã dẫn chiếu hồsơ Vũ và Văn trong TEAM-LOCAL-HANDOFF.md; không sửa báo cáo
của họ. Bản PDF doVăn phụ trách,Gold/r0 doVũ tìm; đều chưa công bố trong lượt này.
