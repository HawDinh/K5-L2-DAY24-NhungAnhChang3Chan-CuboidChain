# Quyết định QC5: HOLD

Ngày ghi nhận: 10/12/2026. Người tổng hợp: VAN, có AI hỗ trợ chuẩn bị hồ sơ.
Đây là quyết định giữ lô do thiếu bằng chứng, chưa phải biên bản nghiệm thu hoàn tất.

## Phạm vi và căn cứ

Lô cần nghiệm thu gồm L1, L2 và L3, tổng 18 frame theo `schedule.csv`.
QC5 phải dùng cùng bộ `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv` đã khóa,
guideline v1, lịch vòng 2 và commit chứa bộ nhãn đó. Hiện chưa có bộ này.

L3 có 94 cuboid Shape trên CVAT online sau tự kiểm tác giả, theo số đếm giao diện
20, 30, 9, 8, 16, 11. Số hộp này không phải số mẫu QC5 đã đạt.
L1 đã có bản tác giả T gồm 58 hộp từ r0 95 hộp; L2 có bản tác giả T 70 hộp.
L3 bản sao local đã được MINH duyệt 3 sửa đổi, vẫn 94 hộp. Đây chưa phải bộ
K2 vòng 2 đã khóa, nên chưa dùng các bản này để nghiệm thu chính thức.

Hai CSV QC5 hiện chỉ có tiêu đề: **0 mẫu cuboid chính thức, 0 frame quét chính thức**.
Không hiểu các số 0 này là không có lỗi. Tỷ lệ lỗi, tỷ lệ bỏ sót, precision và recall
đều chưa xác định. Việc tự kiểm L3 chưa thay thế K1/K2 hoặc quét trên v1 đã khóa.

## Những điều kiện chưa đạt

- Chưa có guideline v0/v1 được duyệt và bộ snapshot cuối của cả ba phần việc.
- Chưa xác minh đủ hai lượt kiểm chéo độc lập theo lịch.
- Chưa rút ít nhất 60 hộp duy nhất, ít nhất 10 mỗi L và 6 ở frame khó coach chỉ định.
- Chưa xác nhận hạn ngạch Truck/Bus và dải trên 30 đến 50 m trên bộ v1 cuối.
- Chưa quét danh sách frame QC đã chốt để tìm E5.
- Xe tải #97 ở frame 5 của L3 còn chiều dài phần sau suy ra dưới che khuất.
- Đã xuất r1_L3_T.csv theo sự cho phép mới của người dùng. Chưa có r0 và các bản K1/K2 thực.

## Điều kiện xét lại

1. Nhóm cung cấp guideline đã duyệt, hoàn tất các lượt T/K1/K2 và khóa cùng bộ v1.
2. Đã xuất bản tác giả L3 hiện tại. Các lượt kiểm tiếp theo phải xuất đúng bản đã lưu. Không
   dùng tệp dự đoán/import làm snapshot CVAT và không tạo lùi một bản r0 không tồn tại.
3. Thực hiện kế hoạch lấy mẫu trong `thanh-vien/VAN/qc5-plan.md`, ghi bằng chứng vào
   hai CSV QC5. Chỉ dùng dữ liệu kiểm thực, không điền kết quả dự kiến.
4. Xử lý ca mơ hồ và đối chiếu các ngưỡng của mục 8.5, `docs/lab-day24.html`.

Ưu tiên quyết định: lỗi nặng đã xác minh trong mẫu hoặc E5 nặng đã xác minh dẫn tới
**Rework**. Thiếu dữ liệu, thiếu hạn ngạch hoặc còn ca chờ phân xử dẫn tới **Hold**.
Chỉ **Release** khi đủ các điều kiện còn lại và tỷ lệ lỗi chính không vượt 5%.

Hiện không có đủ bằng chứng để ký Release hoặc kết luận lô đạt chất lượng.

## Cập nhật xe tải sau rà bổ sung

Đã sửa phần mái: H 3,15 m thành 3,45 m, căn đáy và Save/reload trên CVAT.
Đối tượng có serverID `2013981826`, frame 5 (ID hiển thị từng là #97, hiện #84).
Chiều dài 13,9 m chưa xác minh sau khi đã rà camera lân cận và LiDAR; không ghi đạt.
Xem `thanh-vien/VAN/truck97-review.md` để đọc bằng chứng và kết luận LOW_VISIBILITY.

## Bản bàn giao mới nhất

Đã được người dùng cho phép xuất. Bản `snapshots/r1_L3_T.csv` có 94 hộp, ID server thật, kèm rx/ry để giữ thông tin nghiêng. Xem ghi chú và manifest trong thư mục VAN. Các số đếm 96/97 ở phần lịch sử là mốc cũ, không phải bản hiện tại.
