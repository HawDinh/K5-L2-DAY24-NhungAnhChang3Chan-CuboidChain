> **Đã áp dụng G1/G2/O1 sau Minh duyệt:** #7392 L0,8m/occluded1; #7243 L0,6m/W0,7m. Đã xuất POST_REVIEW thật, tổng205hộp, còn13cờ ứng viên. Snapshot K2 và audit gốc giữ nguyên; nguồn tại post-K2-approved-provenance.json và actions.csv. Các đoạn chờ duyệt dưới đây giữ lịch sử đề xuất.

# Rà bổ sung 15 cờ sau K2 — Minh chờ duyệt

Ngày 11/12/2026. Đã nhận main `001ecba` và quyết định L1 `37c8aca` của Vũ.
**15 quyết định L1** trong hồ sơ Vũ khác với **15 dòng cờ trên 14 hộp của ba L**
đang rà ở đây. Giữ các quyết định đã chốt; G2 là đề nghị kích thước mới theo
yêu cầu rà sâu, chưa thay thế quyết định giữ trước đó khi chưa được Minh duyệt.

Đã xem camera đối chiếu và BEV/lát dọc/ngang cho đủ 14 hộp, kiểm nền 10 ca,
đo footprint/thân nhìn thấy của hai Pedestrian và dựng hai ảnh nháp trước/sau.
API xác nhận task43/45/44 vẫn khớp K2:48/65/92 hộp, tổng205. **Chưa sửa CVAT,
chưa đổi snapshot/audit K2 hoặc ghi lỗi mới như thể Vũ/Văn đã xác nhận.**
Các fit và mô phỏng là chẩn đoán, không phải Gold hoặc CR đã được coach duyệt.

## Đề nghị mới để Minh duyệt

| Nhóm | ID / phần | Trường đổi | Bằng chứng và giới hạn |
| --- | --- | --- | --- |
| G1 | #7392 / L2 / s01f44 | L:1.5567818293→0.8m | Giữ132/132 điểm cũ. Điểm thân phía trên theo trụcL ở khoảng-0.274..0.335m, hộp0.8m chừa khoảng đệm; camera cam01/cam07 cho hình hộp gọn theo người. Giữ x/y/z/W/H/yaw và lớpPedestrian đã Văn duyệt. |
| G2 | #7243 / L1 / s04f52 | L:0.3695229814→0.6m;W:1.1174876993→0.7m | Thân nhìn thấy theo trục ngang khoảng-0.292..0.304m. Giữ103/103 điểm cũ,bao thêm4 điểm. Hai camera hỗ trợ footprint; giữ z/H/yaw/occluded1 vì chân bịSUV che và nền sát ngưỡng. Không gọi toàn thân đã đo đạt. |
| O1 | #7392 / L2 / s01f44 | occluded:0→1 | Khi rà kích thước thấy chân/thân dưới bị cây thấp và xe đạp phía trước che đáng kể trên cam01/cam07. Đây là ứng viênE8 mới phát hiện, ngoài15cờscript; Minh xác nhận mức che trước khi bật. |

Không đổi số hộp nếu duyệt cả ba nhóm: vẫn48/65/92. Ảnh đỏ là hiện tại,
xanh là hình học đề nghị; các hình nháp chưa được nạp lênCVAT.
Giữ đủ điểm không chứng minh toàn bộ hộp đúng; phải xem cùng camera và vùng khuất.

## Kết luận từng cờ

| Phần / ID | Cờ | Kết luận |
| --- | --- | --- |
|L1 / #7187|E2 / R_DAY|Giữ z/occluded1 đã duyệt. Fit rộng chỉ12/24 ô đồng thuận; slope sau refit≈0.205, chưa chắc đúng nền dưới xe. Không dùng gap0.026m của fit này để tuyên bố đạt hoặc sửa z.|
|L1 / #7445|E7 / R_OFFSET|Giữ Bus L10.2m đã duyệt.355 điểm chủ yếu ở đuôi xe nhìn thấy; mặt đầu khuất nên không dịch tâm theo centroid mặt đuôi.|
|L1 / #7197|E2 / R_DAY|Nền cục bộ76/92 ô,gap≈0.278m,nhỏ hơn0.30m tại tâm; ring percentile lẫn vùng thấp hơn. Giữ z, không coi fit là Gold toàn mặt đáy.|
|L1 / #7201|E2 / R_DAY|Nền27/30 ô,gap≈0.272m tại tâm; giữ z/occluded1. Không hạ theo đường nền ước lượng của script.|
|L1 / #7234|E7 / R_OFFSET|Giữ tâm/occluded1.54 điểm dồn một mặt; camera chồng xe gần nên còn giới hạn ghép đúng chiều sâu. Chưa chứng minh lệch tâm.|
|L1 / #7243|E2 / R_DAY|Fit35/39 ô,gap≈0.297m sát ngưỡng0.30m; chân bị SUV che. Giữ z/H, chưa chứng nhận đạt hoặc sửa theo E2.|
|L1 / #7243|E3 / R_SIZE|Đề nghị L0.3695→0.6m,W1.1175→0.7m; giữ tâm/z/H/yaw/occluded.103 điểm cũ giữ đủ, bản nháp107 điểm. Chưa đo chắc toàn thân.|
|L1 / #7250|E2 / R_DAY|Nền13/13 ô,gap≈0.111m tại tâm. Camera có xe thật sau cây/rào; giữ hình học/occluded1, không dịch z theo ring percentile.|
|L1 / #7280|E3 / R_SIZE|Giữ Car theo quyết định Minh/Văn; W2.494m vượt khoảng chuẩn script nhưng camera chủ yếu mặt trước. Chưa phân biệt van người/hàng hoặc đo đủ thân; không đổi Truck/thuW chỉ để hết cờ.|
|L2 / #7392|E3 / R_SIZE|Giữ lớp Pedestrian theo Văn. Đề nghị chỉ L1.5568→0.8m; giữ đủ132/132 điểm cũ. Ảnh hai góc hỗ trợ hộp gọn theo người, không bao chiều dài xe.|
|L2 / #7451|E7 / R_OFFSET|Giữ tâm/occluded1 theo Văn.51 điểm dồn phần nhìn thấy và xe gần che; chưa xác minh lệch tâm. Nền fit gap0.013m không cung cấp tâm đầy đủ của vật.|
|L2 / #7452|E2 / R_DAY|Giữ đáy/occluded1 theo Văn.0 ô nền đủ dùng; mặt đường phía bên kia không được suy từ nền gần xe thu dữ liệu.|
|L3 / #7291|E2 / R_DAY|Giữ quyết định trước. Chỉ1 ô nền đủ mẫu,247 điểm và hình ảnh khuất; ring≈-0.816m không chứng minh nền thật dưới xe. Không tự nâng/hạ z.|
|L3 / #7353|E1 / R_REVERSE|Cam03/cam01/cam07 thấy đuôi xe trước LiDAR; yaw4.75rad phù hợp đầu xe đi ra xa. Giữ yaw, không xoay180độ từ hướng láng giềng.|
|L3 / #7357|E7 / R_OFFSET|Giữ tâm/occluded1.227 điểm dồn mặt nhìn thấy do rào/xe khác che; chưa đủ chứng minh E7. Fit nền30/35 ô,gap-0.131m,không tạo lý do dời tâm.|

## Sau khi được duyệt

Đọc lại server đối chiếu hashes đầu vào, chỉ sửa các trường thuộc nhóm được
Minh chấp thuận. Giữ snapshot K2 gốc và audit17 dòng làm lịch sử; xuất bản
POST_REVIEW mới cho phần có sửa, ghi log bổ sung sauK2 của MINH riêng.
Không chèn thao tác bổ sung này vào audit VU/VAN hoặc gọi đây là Gold/QC đã đạt.
Khi khóa bộ QC cần chọn đúng bản sau sửa và ghi cùng manifest/commit, không
lấy mẫu trên K2 cũ rồi dùng nhãn mới để nghiệm thu.

Các cờ giữ/chờ không đồng nghĩa đã sửa hoặc không còn lỗi. Không dịch tâm
theo centroid một mặt xe, không hạ z theo ring percentile, không xoay7353
hoặc đổi lớp7280 chỉ để hết cờ. Không hỏi duyệt lại các quyết định giữ đã có.

Ảnh riêng: `local/K2-flag-review/duyet.html`; không đưa ảnhVF/BEV lênGitHub.
Hồ sơ công khai: post-K2-flags-approval.json, post-K2-flags-review.csv,
post-K2-flags-diagnostics.json và post-K2-flags-readback.json trong phầnMINH.

Mô phỏng trong bộ nhớ:15cờ hiện tại → 13cờ nếu áp dụng các nhóm; đây không phải kết quả sửa/lưu/xuất.
