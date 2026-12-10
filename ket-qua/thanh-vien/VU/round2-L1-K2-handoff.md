# VU bàn giao lượt hỗ trợ K2 L1 vòng 2

Đầu vào nhận từ VAN commit `0351518`, nhánh `lab24/van-r2-l1-k1`: `r2_L1_K1.csv`, **47 hộp/6 frame**, task43/job42 máy MINH. Đã fetch main đến `2be6c88`, ghép commit bàn giao trong worktree riêng, nhánh `vu-round2-l1-k2-20261211`.

## Trạng thái lưu và xuất

- Server được đọc và đối chiếu toàn bộ ID/frame/lớp/hình học/occluded với K1 trước thao tác. Bốn ID7244/7245/7279/7446 vẫn xóa; 7243/7255/7280 giữ; Bus7445 L10,2m, Car7450 tâm48,865m.
- AI rà lại42 ảnh camera/6 BEV dựng mới từ K1, xem11 ảnh chi tiết2–3 camera cùng BEV/lát dọc/lát ngang. Bốn ảnh vùng xóa dùng hình học T chỉ làm mốc tìm vật, ghi rõ DELETED; không khôi phục nhãn hoặc import lại T51hộp/snapshot cũ.
- Chưa nhận quyết định ca mới của Vũ trong lượt K2. Giữ nhãn hiện tại và phân xử các ca dưới đây; không gọi toàn bộ47hộp đạt hoặc khẳng định không cònE5.
- Lưu qua CVAT SDK PATCH Bus7445 với đúng các trường hiện hành giữ nguyên; GET xác nhận toàn bộ47 shape dictionary không đổi. Token kỹ thuật5 phút đã thu hồi. Trình duyệt chat không khả dụng nên không ghi đã thao tác UI.
- Xuất annotation server sau lưu thành `ket-qua/snapshots/r2_L1_K2.csv`, **47 hộp/6 frame**, rx=ry=0, tâm≤50m. SHA256 LF: `ce6457fd81d5acaf13993d299f6a467ee04c42b9e2e6fa4bdbddfe8dd5dc451e`. Hash giống K1 vì không có sửa; đây là export thực từ server, không copy K1 để dựng lượt.
- Cờ trên đầu vào K1 có9 dòng, giữ tại `round2-L1-K2-flags-K1.csv`; không tự coi là9 lỗi thật. Audit lỗi `audit_log_r2.csv` chưa thêm dòng lỗi chưa xác minh. Nhật ký K2 riêng `round2-L1-K2-review-audit.csv`, round2/luot3, người được giaoVU, quan sátAI; ID hộp hiện hữu theo K1.

## Quét E5 sau xóa — ưu tiên Minh/Vũ phân xử

| Frame / vùng cũ | Bằng chứng rà lại | Xử lý hiện tại |
| --- | --- | --- |
| **s02f23 / cũ7446** | Camera cam01/cam07 thấy người mặc đen rõ và không có hộp trên montage K1; tâm hình học cũ18,199m,109 điểm. Đây là ứng viên E5 mạnh cần kiểm lại quyết định xóa và căn toàn thân/chân. | Chưa khôi phục. Đã hỏi Vũ trong chat, chưa có câu trả lời lúc xuất. Chờ Minh/Vũ duyệt; không ghi người kiểm đã xác nhận. Nếu xác minh thiếu thật thì E5≤30m/nang, nguồnK1, box_id để trống vì không có ID trong bảnK1; ghi7446 chỉ là ID lịch sử trong ghi chú. |
| s04f52 / cũ7244 |13 điểm ở bán kính35,469m; cam09/cam05 bị lan can/trụ che, chưa phân biệt người/trụ chắc chắn.|Giữ xóa theo Văn; ứng viên tái định danh, chưaE5/E6.|
| s04f52 / cũ7245 |272 điểm hình học cũ ở12,147m; cam07/cam08 hộp chiếu lên vùng đuôiSUV/rào; chưa chắc vật riêng hay ghép sai chiều sâu.|Giữ xóa; cần xác định cụm điểm/vật độc lập trước khôi phục, chưaE5/E6.|
| s05f32 / cũ7279 |66 điểm hình học cũ ở31,263m; camera cam09/cam05 bị cây/rào che, thiếu nhận diện vật riêng.|Giữ xóa; chưa kết luận hộp ma hoặc thiếu xe.|

Không áp mã E6 cho bốn quyết định xóa. Quét ngoài bốn vùng xóa còn giới hạn: s02f23 có các xe máy/người bên vỉa hè cần phân biệt xe dựng không người, người dắt xe và người lái; chưa bổ sung hộp khi chưa ghép cụm điểm/độ sâu đúng. Chưa chứng nhận quét hết E5.

## Các hộp giữ cần Minh đối chiếu

| ID K1 | Nhận xét hỗ trợ / giữ nguyên |
| --- | --- |
|7243|Người áo phản quang có thật, SUV che thân dưới;103 điểm. L×W×H≈0,37×1,12×1,34m, cờE2/E3 chưa chứng minh số đo toàn thân; giữoccluded1.|
|7255|270 điểm, bán kính14,008m; hình chiếu chồng taxi nhưng chưa chứng minh đúng vật ở chiều sâu đó. Giữ theo Văn, cần đối chiếu cụm điểm/xe riêng; không gọiE6/E7 chỉ vì chồng hình chiếu.|
|7280|Van thật,359 điểm. Camera chủ yếu mặt trước chưa đủ phân biệt van chở người/hàng; giữCar theo Văn, không đổiTruck chỉ vì cờE3.|
|7445|Bus thật,355 điểm; giữL10,2m đã duyệt. Phần đầu bị che, chiều dài đã duyệt chưa phải phép đo toàn thân/Gold; cờR_OFFSET chưa đủ dịch tâm.|
|7450|Xe trắng xa,36 điểm,48,865m; giữ tâm trong50m, không tự dịch ra ngoài phạm vi để bỏ hộp.|
|7448|Đáy đã căn ởT=-1,780m,223 điểm,occluded1; giữ thay đổi Minh đã duyệt, chưa ký toàn hình học.|
|7449|Người áo xanh tại trạm,36 điểm,occluded1; camera xác nhận vật thật, phần bị bảng che vẫn cần thận trọng khi đo.|

Ảnh và dữ liệu gốc chỉ ở `local/r2-L1-K2-review/` trong worktreeVU, không push public. Quy tắc hiệu lực là v0 của guideline_v1; CR chờ coach không áp dụng. Không sửaL2/L3, không ghiGold/QC/Release. MINH fetch nhánh để nhận snapshot và danh sách chưa rõ; đây là bản xuất sau rà hỗ trợ có giới hạn, ca7446 còn chờ quyết định và chưa sign-off độc lập toàn task.
