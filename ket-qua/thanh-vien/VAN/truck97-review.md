# Rà xe tải ở s05f01

Đã rà trên dữ liệu gốc và sửa trực tiếp trên CVAT, không xuất dữ liệu CVAT.

Liên kết đối tượng ổn định: https://app.cvat.ai/tasks/2827260/jobs/4813559?frame=5&type=shape&serverID=2013981826

## Kết quả đã xử lý

- Giữ class Truck và occluded. Không gọi xe là xe container vì chưa có bằng chứng cho phần thân sau.
- Sửa chiều cao từ 3,15 m thành 3,45 m và căn lại đáy bằng view Side phóng lớn.
- Giữ chiều rộng 2,86 m theo bề ngang các điểm cabin/gương quan sát được.
- Đã Save rồi tải lại job. Giao diện vẫn hiển thị L/W/H 13,9 / 2,86 / 3,45 m.
- ID hiển thị cũ #97 đổi thành #84 sau tải lại. Các ID này là client ID, không phải khóa bền. Dùng serverID 2013981826 và frame 5 để bàn giao.

## Bằng chứng và giới hạn

Đã kiểm ba camera cam05/cam08/cam09 theo sequence, soi kỹ đoạn frame 00-19. Xe
mang dấu hiệu số 3 trên kính vẫn xuất hiện phía sau trong lúc một xe tải xanh khác
lộ thân ngang ở frame 18. Không gán kích thước xe thứ hai cho xe đang rà.

Trong BIN s05f01, vùng đối chiếu x từ -1,8 đến 1,4 m, y từ 7 đến 24 m, z từ -1,3
đến 2 m có 2.558 điểm trong dải y 7-10,7 m, 2 điểm ở 10,7-14 m và 0 điểm ở hai
dải 14-18 m, 18-22 m. Biên z quan sát trong vùng này tới khoảng 1,62 m. Số đo này
hỗ trợ rà phần cabin và mái, không đo được vị trí đuôi xe. Không hiểu vùng không
có điểm là chứng minh vật kết thúc ở đó vì mặt trước đang che đường tia.

## Kết luận chiều dài

**13,9 m vẫn là giá trị tạm chưa xác minh, không phải số đo đúng đã chốt.**
Không đổi thành một con số suy đoán mới, không thu ngắn hộp xuống chỉ còn cabin
và không xóa vật thật nằm gần LiDAR để làm hết nghi vấn. Ghi LOW_VISIBILITY, giữ
ca mở để coach/người có bằng chứng tốt hơn phân xử chiều dài và khả năng có
rơ-moóc tách riêng. Không nghiệm thu hộp này là đạt.

Tài liệu tra nhanh Day14, mục 4, yêu cầu ghi nghi vấn và hỏi coach khi không chắc:
https://github.com/VinUni-AI20k/K5-L23-Day14-PointPillars-Prelabel/blob/main/docs/GUIDELINE.md
Day24 RULES.md cũng yêu cầu chuyển ca mơ hồ phân xử. Đây là giới hạn bằng chứng,
không phải một lượt K1/K2 đã hoàn tất. Workspace Review của job 3D hiện bị vô hiệu
hóa, nên ghi nhận ca này ở hồ sơ bàn giao, không giả là đã tạo issue trên CVAT.
