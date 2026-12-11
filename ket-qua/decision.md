# Quyết định QC5: HOLD sau khi áp dụng phiếu Minh duyệt

Đầu vào hiện tại203hộp/18frame (48/65/90), xuất từ server thật sau6sửaoccluded
và2xóa. Mọi hình học/lớp của hộp sống sót giữ nguyên. Xem completion-status.md,
qc5-current-input-manifest.json và qc5-MINH-approval-provenance.json.

qc5.csv có60hộp đúng đầu vào,20mỗiL; giữ58mẫu trước và bổ sung2mẫuL3 được
chọn trước khi xem. qc5-frames.csv có3frame. SáuE8 trước sửa đã xử lý; nhật ký
đầu vào205 và hai sự kiện xóa giữ riêng. Minh đã đóng quyết định giữ/xóa/không
thêm; không bắt người dùng phân xử lại các thao tác này.

Chưa đủ căn cứ Release: chưa xác minh quota6hộp từframekhócoach chỉ định;
20mẫu còn thiếu số đo hình học khuất để tự kết luậnQCđúng/sai. Không điền tỷ lệ
lỗi chính bằng0 khi mẫu chưa có đầy đủ kết luận. Chưa có lỗi nặng mới được
xác minh để tự kết luậnRework; vùng xanh không được thêm theo Minh quyết định.

Gold không có theo coach quaMinh, chỉ tiêuGold=N/A; không còn chờ tìmGold.
Thiếu r0L3/ngoại lệ dùng POST_REVIEW vàbản sao local cần ghi đúng thực tế.
BaCRchờphản hồi tiếp tục phầnv0còn hiệu lực theo mục8.4. Không suy việc
coach không cóGold thành miễn toàn bộ tiêu chíQC hoặc tự kýRelease.
