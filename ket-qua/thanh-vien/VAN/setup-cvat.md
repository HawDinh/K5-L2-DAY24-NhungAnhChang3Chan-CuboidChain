# Chuẩn bị L3 · Văn · 10/12/2026

- Đã cập nhật origin theo tên repo nhóm và pull --ff-only đến d25f57a.
- Nhánh cá nhân: `lab24/van`.
- Data-VF: `/Users/trananhvan/Downloads/Data-VF` (chứa trực tiếp 5 sequence).
- Giữ SEED 20261210 và 6 frame: s01f27, s02f07, s02f42, s03f24, s04f10, s05f01.
- Đã chuẩn bị `local/DAY24-L3-VAN.zip`: 6 PCD và 42 ảnh camera (7/frame), 13.90 MB. Dữ liệu và manifest nằm trong local/, Git bỏ qua.
- SHA256 bundle: `1fbba31e96560ae17949c99359a51498605b94e6a225afb500d6c77afed12d94`.
- Server theo yêu cầu người dùng: https://app.cvat.ai (CVAT online).
- Tên task dự kiến: `DAY24-NhungAnhChang3Chan-L3-VAN`.
- 5 nhãn cuboid: Car, Truck, Bus, Cyclist, Pedestrian.
- Lần tạo đầu bị chặn bởi hạn mức task; sau khi người dùng xác nhận, đã xóa 3 task Day22 để giải phóng hạn mức.
- Đã tạo thành công task L3: https://app.cvat.ai/tasks/2827260
- Job 3D: https://app.cvat.ai/tasks/2827260/jobs/4813559
- Đã mở job, kiểm tra đủ 6 frame đúng thứ tự 0–5 trên CVAT; point cloud hiển thị và có cửa sổ camera cam01/cam03/cam05. Bundle chứa đủ 7 camera/frame.
- Khi vừa tạo, task rỗng (Items: 0), chưa có nhãn; các cập nhật gán nhãn nằm bên dưới.
- Đã xóa vĩnh viễn 3 task Day22 và dữ liệu/job/nhãn liên quan theo xác nhận người dùng: 2819150 (Independent-Pose), 2819106 (Primary-Pose), 2819102 (Primary-OMS). Danh sách task đã trống trước khi tạo task L3.
- Python hệ thống: 3.9.6, chưa đạt yêu cầu 3.11+ cho bộ lab/SDK; chưa xác minh phiên bản server/SDK. Bundle được chuyển bằng vf_common từ repo Day14.

## Lượt gán nhãn trên CVAT online

- Người dùng yêu cầu tiếp tục gán nhãn 6 frame và không xuất dữ liệu từ CVAT.
- Đã kiểm tra trước khi sửa: frame 0 có 1 Car do người dùng tạo; 5 frame còn lại trống.
- Dùng Append để giữ hộp có sẵn và thêm 96 cuboid Shape; CVAT Requests báo Finished và đã mở job xác minh.
- Số hộp theo thứ tự frame: s01f27=21 (gồm 1 có sẵn), s02f07=32, s02f42=9, s03f24=8, s04f10=16, s05f01=11. Tổng 97.
- Chuẩn bị nhãn từ PointPillars của Day14, đối chiếu camera và LiDAR cục bộ; bỏ các nhận nhầm cây, hàng rào, xe đạp đỗ và mái che trạm bus. Bổ sung xe lớn và người bị model bỏ sót, kiểm phạm vi 50 m và điểm hỗ trợ.
- Đã bấm Save, tải lại job và xác nhận nhãn còn tồn tại. Không dùng Export/download dataset hoặc xuất snapshot từ CVAT.
- Đây là bản tác giả có AI hỗ trợ, chưa qua K1/K2 hoặc QC5. Chưa đánh dấu job hoàn tất.
- Cần review tiếp hộp Car cũ #1 ở frame 0; chiều dài xe tải #97 ở frame 5 do phần sau bị che; hướng/kích thước các vật xa, thưa điểm, bị che khuất. Không coi số điểm hỗ trợ là bằng chứng mọi hộp đúng.
- Guideline v0/v1 của nhóm vẫn chưa có trong checkout; áp dụng quy định chung Day24 và ghi các ca chưa chắc chắn để kiểm chéo.

## Tự kiểm bổ sung và chuẩn bị bàn giao

- Đã cập nhật main đến c0ff911, nhận cấu hình model chung và r0 L1 của Minh.
- Đã phát hiện hộp #2 mới trùng hộp #1 có sẵn trên cùng xe trắng ở s01f27 bằng ẩn/hiện từng hộp.
- Bỏ hộp mới #2, giữ hộp #1 và sửa LWH thành 4.60/1.80/1.50 m. Đã bấm Save trên CVAT.
- Số hộp sau sửa: 20, 32, 9, 8, 16, 11, tổng 96. Đã mở từng frame và kiểm số đếm.
- Xe tải #97 vẫn cần phân xử chiều dài phần sau bị che; không xác nhận một kích thước suy ra là Gold.
- Môi trường hiện tại đã có Python 3.11.18 trong .venv, numpy 1.26.4 và PyTorch. Đã sửa xung đột numpy 2.x với PyTorch để chạy lại cấu hình chung.
- Tái chạy cấu hình chung cho 116 ứng viên, không nạp đè task; không coi đó là snapshot r0 CVAT.
- Đã chuẩn bị kế hoạch QC5, hai CSV chỉ có tiêu đề, quyết định Hold, báo cáo Gold chờ coach, luật đề xuất và PDF 5 trang.
- Không xuất dữ liệu hoặc snapshot từ CVAT theo yêu cầu người dùng. Chưa hoàn tất bài nộp nhóm, K1/K2, QC5 hay Gold.

- Ghi chú bàn giao được lưu trong README.md của VAN. Thử sửa Task description qua UI không tồn tại sau reload, nên không coi mô tả task là bằng chứng bàn giao đã lưu. Nhãn L3 đã kiểm lại sau reload, frame đầu còn đúng 20 hộp.

- Rà bổ sung xe tải: Save/reload xác nhận H=3.45 m, W=2.86 m, L=13.9 m tạm. Đối tượng serverID 2013981826, clientID hiện 84 thay cho 97 cũ. Đã rà dữ liệu lân cận và không có đủ bằng chứng chốt chiều dài; ghi LOW_VISIBILITY trong truck97-review.md. Không xuất dữ liệu CVAT.
