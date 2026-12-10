# VU bàn giao K1 L3 vòng 2 cho MINH K2

Nguồn main `be5d665`, đã nhận bàn giao VAN. Nhánh riêng `vu-round2-l3-k1-20261211`, không đổi checkout chat khác. Đầu vào `r2_L3_T.csv` có 93 hộp trên task44/job43 máy MINH. Không import lại K2 vòng1, không dùng tâm Truck7374 cũ.

## Đã kiểm và xuất

- Đối chiếu trạng thái CVAT thật với T theo toàn bộ ID/frame/class/hình học/occluded; đủ93 cuboid, không Track/Tag, rx=ry=0, tâm trong50m. Lưu bản đọc trước vào local.
- Dựng mới từ đúng T và dữ liệu VF, xem42 camera/6 BEV cho đủ sáu frame, soi riêng7291/7353/7357/7374 trên2–3 camera và lát dọc/ngang/BEV. Chưa kiểm mọi hộp ở mọi góc hoặc quét E5 có chứng nhận đầy đủ.
- Kết quả: chưa xác minh lỗi mới đủ căn cứ để sửa. Giữ toàn bộ93 hộp theo T và quyết định bàn giao; không coi cờ script là lỗi thật. Đặc biệt Truck7374 **L7m, x=-0,2482419744873713, y=11,250009844962372**, có2910 điểm. 7313 vẫn không có.
- Trình duyệt chat không truy cập được trong lượt này. Đã lưu bằng SDK PATCH đúng shape7374 hiện hành với các trường giữ nguyên, rồi GET xác nhận toàn bộ93 shape dictionary không đổi; không thao tác trực tiếp database. Token kỹ thuật5 phút đã thu hồi sau thao tác.
- Xuất ngay từ server sau lưu thành `ket-qua/snapshots/r2_L3_K1.csv`, giữrx/ry. SHA256 LF: `f27edaecf4e8d2df25d07dbb3f32aceaac8771d6876808617a85bdb605c47236`. Hash giống T vì không có sửa nhãn; tệp được xuất từ server, không copy T để tạo lượt.
- Chạy6 luật: còn3 cờ7291/E2,7353/E1,7357/E7. `round2-L3-K1-flags.csv` là ứng viên, không phải audit lỗi thật.

## Audit vòng2 lượt2 trong phần VU

Nhật ký lượt kiểm ở `round2-L3-K1-review-audit.csv`: round2,luot2, tác giảVAN, người được giao kiểmVU, observed_by=AI, dùng đúng ID bảnT. Ghi riêng sáu frame và bốn ca ưu tiên cùng kết quả thao tác.

`audit_log_r2.csv` là nhật ký **lỗi đã xác minh**, hiện giữ tiêu đề, không thêm dòng giả. Lượt này chưa nhận xác nhận ca mới của Vũ và chưa xác minh lỗi mới; không ghi lại lỗi đã sửa ở vòng1 hoặc tự chép3 cờ script thành3 lỗi. Không coi0 dòng lỗi mới là toàn bộ nhãn đạt. Đây là lượt hỗ trợ K1 có giới hạn, chưa sign-off độc lập toàn bộ93 hộp.

## Minh cần duyệt/đối chiếu

Danh sách máy đọc được ở `round2-L3-K1-pending.csv`.

| ID bảnT | Quan sát | Giữ hiện tại / việc cần Minh xem |
| --- | --- | --- |
|7291|247 điểm; cam05/cam06 xe bị cây che; hình chiếu chưa bao rõ toàn thân. Nền vòng điểm≈-0,816m không phải nền dưới xe đã xác minh.|Giữ **7291 không sửa**, occluded1 như Vũ đã chốt; Minh đối chiếu đáy/kích thước nếu có bằng chứng mới. Chưa ghiE2.|
|7357|227 điểm dồn một phía; cam09/cam05 có xe thật sau rào và xe khác.|Giữ tâm/occluded1 như Vũ đã chốt; Minh phân biệt che khuất với lệch tâm, chưa ghiE7.|
|7374|2910 điểm tập trung mặt trước; cam09/cam05/cam08 xác nhận xe tải thật nhưng không thấy đuôi.|Giữ **7m và tâm đã sửa**; LOW_VISIBILITY phần đuôi cần Minh duyệt/đối chiếu, chưa gọi chiều dài7m là số đo toàn thân/Gold.|
|7353|669 điểm; camera thấy đuôi xe trước LiDAR.|Giữ yaw4,75 theo bàn giao; không xoay từ R_REVERSE. Không đưa thành lỗi sai hướng cần sửa.|

Ảnh mới tại `local/r2-L3-K1-review/` trong worktree chatVU, không push ảnh dữ liệu lên public. Các quyết định giữ trước đó không bị đảo; danh sách trên chỉ nêu giới hạn bằng chứng và nội dung Minh cần kiểm khi K2.

MINH có thể fetch commit của nhánh này để nhận K2 L3 trên task44/job43; lượt hỗ trợ K1 đã kết thúc lưu/xuất. Audit K2 dùng ID bảnK1, không tự đổi lượt khác thành hoàn thành. Giữ v0 trong phần hiệu lực guideline_v1; CR đang chờ coach không áp dụng. Ngoại lệ bản sao local và thiếu r0 lịch sử vẫn chưa có coach chấp thuận. Không ký QC/Gold/Release.
