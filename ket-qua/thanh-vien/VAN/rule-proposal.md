# Đề xuất luật phát hiện hộp trùng

Trạng thái: đề xuất cho MINH tích hợp, chưa duyệt thành guideline hoặc luật chung.
Mã hàm: `rule_duplicate`. Tệp triển khai: `rule_duplicate.py`.

## Căn cứ và phạm vi

Khi tự kiểm L3 trên CVAT, hai hộp #1 và #2 ở `s01f27` phủ cùng xe trắng phía trước.
Ẩn/hiện từng hộp xác nhận hai đường bao tại cùng xe. Đã bỏ hộp mới #2 và giữ hộp #1.
Đây là bằng chứng thực cho nhu cầu cảnh báo trùng, không phải kết quả K1/K2.
Không đọc được tọa độ hộp #1 qua bản snapshot vì người dùng không cho xuất dữ liệu.
Do đó chưa thể nói luật đã bắt được đúng cặp thực này.

## Tiêu chí đề xuất

Hai hộp cùng lớp, BEV-IoU ít nhất 0,8 và phần chiều cao giao nhau ít nhất 50% chiều
cao hộp thấp hơn thì gắn cờ E6 để người kiểm xem lại. Không tự xóa hộp theo cờ.
Ngưỡng chặt nhằm hạn chế bắt nhầm xe đứng sát hoặc vật ở hai cao độ khác nhau.
Đây là ngưỡng script thử nghiệm, cần coach/nhóm duyệt và đo trên audit thật.

## Kiểm chứng

Chạy từ gốc repo:

```sh
python -m unittest discover -s ket-qua/thanh-vien/VAN -p 'test_rule_duplicate.py' -v
```

Sáu ca hình học tự tạo kiểm hộp gần trùng, hộp chỉ chạm nhau, hai cao độ, quay nửa
vòng, giao vuông góc và khác lớp. Kết quả test không tính vào precision/recall lab.
Chưa có audit và bộ snapshot trước lượt kiểm đầy đủ, nên precision và recall là
`null` (chưa đo), không báo 0% hay 100%.

Luật không phát hiện E5. Vẫn phải quét camera/LiDAR theo frame để tìm vật thiếu.
