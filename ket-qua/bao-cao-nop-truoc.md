LAB24 - CUBOID CHAIN

NhungAnhChang3Chan | K5 - L2

<b>BÁO CÁO NỘP TRƯỚC - HOLD</b>
Cập nhật: 11/12/2026 00:02 (UTC+7). Nguồn tích hợp trước báo cáo: 227e8c6.

Báo cáo ghi nhận kết quả hiện có. Chưa hoàn tất vòng 2, QC5 và đối chiếu Gold; không xác nhận bộ nhãn đã đạt chất lượng.

| Thành viên | Mã sinh viên | Phần tác giả |
| --- | --- | --- |
| Đinh Hữu Minh | 2A202603129 | L1 |
| Tạ Xuân Anh Vũ | 2A202603173 | L2 |
| Trần Anh Văn | 2A202603058 | L3 |

1. Phạm vi và thiết lập

Dữ liệu Data-VF do coach cung cấp; 18 frame không trùng, chia 6 frame/người, SEED 20261210. Mỗi frame có point cloud và 7 camera. Gán cuboid Shape, 5 lớp Car/Truck/Bus/Cyclist/Pedestrian; phạm vi tâm ngang không quá 50 m.

Môi trường local: CVAT 2.83.0 và SDK 2.83.0. L1 task43/job42; L2 bản sao task45/job44; L3 bản sao task44/job43. Quy trình bản sao khác RULES.md và chưa có xác nhận coach. Task gốc online của Văn chưa được đồng bộ.

Pre-label: PointPillars, score_thr=0.4, min_points=5, 4 lượt quay, phạm vi 50 m. Không dùng Gold làm đầu vào. Không đưa ảnh, BIN/PCD hoặc thông tin đăng nhập vào báo cáo public.

Kho nhóm: github.com/HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain

2. Kết quả nhãn và kiểm chéo

| Phần | T | K1 | K2 | Chuỗi vòng 1 |
| --- | --- | --- | --- | --- |
| L1 | 58 | 55 | Chưa có | MINH → VU → VAN |
| L2 | 70 | 62 | 62 | VU → VAN → MINH |
| L3 | 94 | 94 | 94 | VAN → MINH → VU |

Tổng bản tác giả: 222 cuboid. Các bản mới nhất hiện có: L1 K1=55, L2 K2=62, L3 K2=94. Số hộp là số nhãn đã xuất, không phải số vật đúng hoặc số mẫu QC đạt.

<b>L1:</b> Từ 58 còn 55 hộp sau khi Vũ xác nhận xóa ba hộp xe mang cảm biến: 7230, 7246, 7277. Rà nhanh có giới hạn, còn các cờ cần kiểm. Chưa nhận K2 của Văn.

<b>L2:</b> Từ 70 còn 62 hộp. Văn xóa sáu ứng viên theo quyết định đã được Minh xác nhận và hai hộp ngoài 50 m. Không gán mã E2/E3/E7 đã xác minh khi chỉ có quyết định xóa. K2 Minh đọc trực tiếp API: 62 hộp khớp K1, kích thước dương, số hữu hạn, rx=ry=0, trong 50 m; không sửa thêm. Chưa đo hình học từng vật hoặc loại trừ E5 sau xóa.

<b>L3:</b> Giữ 94 hộp; K1 sửa rx về 0, bật occluded và xoay yaw 180° cho ba trường hợp đã duyệt. K2 xuất từ server, không sửa thêm; provenance ghi AI hỗ trợ rà nhanh, chưa có xác nhận độc lập của Vũ cho từng ca. Còn bốn ca mơ hồ, gồm Truck dài 13,9 m.

3. Nhật ký lỗi đã có mã

Audit tổng có 5 dòng lỗi đã xác minh: 3 E6 ở L1, 1 E1 và 1 E8 ở L3. Tám sự kiện xóa của Văn được giữ trong nhật ký cá nhân, không đưa vào ground truth E1-E8. Sửa rx được ghi riêng theo yêu cầu cuboid thẳng đứng.

Nguồn: snapshots/r1_L*_T/K1/K2.csv; audit_log_r1.csv; provenance và biên bản trong thanh-vien/MINH, VU, VAN. Các snapshot thiếu không được tạo bằng cách sao chép phiên bản trước.

4. Script và giới hạn số đo

Đã tích hợp 6 luật: R_DAY, R_SIZE, R_PTS, R_DUPLICATE, R_REVERSE, R_OFFSET. Các ca kiểm thử tự tạo trước đó đạt 18/18; kết quả này không chứng minh nhãn thực tế đạt.

| Chỉ số trên audit hiện có | Giá trị |
| --- | --- |
| Snapshot trước lượt kiểm đã chạy | 6 |
| Lỗi audit so được | 5 |
| Cờ / khớp audit | 45 / 1 |
| Recall trên audit hiện có | 0.2 |
| Precision tối thiểu trên audit hiện có | 0.022 |

Các chỉ số chỉ dựa vào 5 lỗi có mã và bộ audit chưa đầy đủ. Không đại diện chất lượng toàn nhóm, không phải độ chính xác Gold và không chứng minh mọi cờ chưa khớp là báo nhầm. Cờ script chỉ dùng để ưu tiên kiểm.

5. Các mục chưa hoàn tất khi nộp trước

• K2 L1 của Văn và r0 L3 lịch sử còn thiếu.
• Chưa hoàn tất CR/guideline v1 đã duyệt và vòng 2 theo schedule_r2.
• Chưa khóa bộ v1, lấy mẫu và quét QC5 đúng hạn ngạch.
• Chưa có số Gold coach công bố và exit ticket cá nhân.
• Còn ca hình học/che khuất cần phân xử; chưa đủ căn cứ ký Release.

<b>Quyết định hiện tại: HOLD.</b> Ưu tiên tiếp theo: nhận K2 L1, bổ sung nguồn r0 L3 nếu tồn tại, chốt guideline v1 rồi thực hiện vòng 2, khóa v1 và làm QC5/Gold. Giữ nguyên bằng chứng thực tế; không tạo số bù vào mục thiếu.

AI hỗ trợ kiểm script, rà ảnh tổng quan, thao tác SDK và tổng hợp. Những xác nhận của người được ghi riêng trong biên bản; không quy kết công việc AI thành lượt kiểm độc lập của thành viên.
