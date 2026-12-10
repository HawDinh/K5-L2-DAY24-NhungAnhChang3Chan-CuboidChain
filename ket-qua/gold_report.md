> Cập nhật 11/12/2026: đã đủ chuỗi T/K1/K2 và xuất bộ POST_REVIEW 205 hộp sau Minh duyệt. Phiên bản chuẩn bị QC tại qc5-input-manifest.json; vẫn chưa có Gold coach công bố. Các mô tả thiếu snapshot ở hồ sơ cũ dưới đây giữ làm lịch sử, không thay trạng thái mới này.

# Báo cáo Gold: chưa có kết quả coach công bố

Ngày ghi nhận: 10/12/2026. Người phụ trách: VAN.

Chưa nhận bảng Gold hoặc số đo coach công bố trên bộ snapshot K2 vòng 2 đã khóa.
Không dùng nhãn tham chiếu, dữ liệu Gold hoặc kết quả model làm đáp án Gold.

| Chỉ tiêu cần coach công bố | Giá trị | Tình trạng |
| --- | --- | --- |
| Bộ snapshot v1 và commit đối chiếu | Chưa xác định | Chưa khóa bộ v1 |
| F1 theo Car, Truck, Bus, Cyclist, Pedestrian | Chưa có | Chờ coach |
| F1 có trọng số và cách đặt trọng số | Chưa có | Chờ coach |
| Ca ngược đầu, sai đáy, sai kích thước còn lại | Chưa có | Chờ coach |
| Bắt thật, gây thêm, bỏ lọt theo cặp T/K1/K2 | Chưa có | Thiếu snapshot và đối chiếu Gold |

## Ba nhận xét cần hoàn thiện sau khi coach công bố

1. Lỗi còn sót sau v1: ghi lớp, mã lỗi, số lỗi trên số hộp được chấm và một ca cụ thể.
2. Thao tác kiểm có thể gây thêm lỗi: ghi cặp snapshot, frame/ID, số chuyển tiếp
   đúng thành sai và biện pháp phòng tránh.
3. Pre-label sai mà các lượt vẫn giữ nguyên: ghi một ca coach xác minh, frame/ID,
   bằng chứng và thay đổi cách kiểm.

Các mục trên là yêu cầu thu thập bằng chứng, chưa phải kết luận có số.
Số hộp L3 và kết quả kiểm hình học bằng script không thay cho số đo Gold.
