# VU bàn giao lượt T vòng 2 L2 cho MINH

Đã fetch main `a8ddacc` và làm trong worktree riêng, nhánh `vu-round2-l2-t-20261211`. Nguồn đúng là POST_REVIEW **65 hộp** trên máy MINH, task45/job44; không nạp lại K1/K2 cũ 62 hộp và không thao tác task39 máy Vũ.

Đã mở lần lượt cả sáu frame trên CVAT, rà nhanh camera cam01/cam03/cam05 và toàn cảnh LiDAR; soi riêng Truck7453 bằng Top/Side/Front và kích thước hiện hành. Đọc ảnh camera phân tích A2/A3/A4 có sẵn, đối chiếu với hình học POST_REVIEW bằng ID phục hồi và đếm điểm thực. Chưa rà sâu từng hộp hoặc xác nhận quét E5 đầy đủ; không ghi AI rà thành Vũ đã xác nhận độc lập.

## Đầu ra sau Save

- `snapshots/r2_L2_T.csv`: **65 hộp / 6 frame**, Car45/Cyclist15/Truck4/Bus1.
- Đã bấm Save, rồi đọc toàn bộ nhãn thực đã lưu qua Django ORM CVAT local. Không tạo snapshot bằng cách copy baseline.
- Dữ liệu server đọc trước/sau Save khớp POST_REVIEW: đủ ID, mọi trường CSV chuẩn không đổi trong sai số <1e-9; không thêm/xóa/sửa nhãn. Cuboid thẳng đứng, không Track/Tag. SHA256 baseline được kiểm với `round2-baselines.json`.
- SHA256 T vòng 2: `a08c70070a43543d57225d50c7df28e95b9b762cf31a47ccc178696eb38c4632`.
- Nhật ký tác giả thật ở `round2-author-log.csv`; không thêm dòng vào audit kiểm chéo vòng 2 cho lượt chưa diễn ra.
- Chạy 6 luật trên bản T: **2 cờ**, ở `round2-L2-T-flags.csv`; không coi số cờ là số lỗi đã xác minh.

## MINH ưu tiên khi kiểm K1 L2

| Frame | ID local bản T | Nội dung còn mở |
| --- | --- | --- |
| s01f44 | 7451 | Car phục hồi từ nguồn4729; occluded1, 51 điểm. Camera thấy xe trắng nhưng phần nhìn thấy dồn phía đuôi; E7 chưa đủ để dời tâm hoặc xóa. |
| s05f19 | 7452 | Car phục hồi từ nguồn4836; occluded1, 236 điểm. Cam09/cam08 thấy xe sau cây; cờ E2 chưa xác nhận nền/đáy thực. |
| s05f19 | 7453 | Truck phục hồi từ nguồn4837; W2,8m, tâm x=-4,349447911449718/y=46,97626716812692, 226 điểm. Giữ L11,972394219222522m; camera chưa cho căn cứ đo toàn bộ phần khuất. Không ký toàn hình học đạt dù không có cờ. |

MINH được nhận lượt K1 L2 sau khi fetch commit này; task45/job44 đã kết thúc thao tác lượt T của chat VU. Áp dụng phần hiệu lực của guideline_v1 (v0), không áp dụng các ngưỡng CR chờ coach. Khi kiểm K1, dùng ID bản T, round2/luot2 và audit của MINH; không đổi trạng thái lượt khác thành đã xong.

## Phụ thuộc tiếp theo của VU

- K1 L3: chờ VAN bàn giao `r2_L3_T.csv` và commit sau Save; không làm trước hoặc import r1_K2 cũ làm mất tâm7374 mới.
- K2 L1: chờ VAN bàn giao `r2_L1_K1.csv` và commit sau Save.
- Khi kiểm lúc chốt lượt T này, main `a8ddacc` chưa có hai tệp trên. Không tự làm thay VAN/MINH.

Đã ghi ý kiến rà hỗ trợ guideline owner trong `guideline-v1-review.md`; chưa ghi Vũ hoặc coach duyệt CR. Bản sao local L2 trên máy MINH là ngoại lệ quy trình đã ghi; chưa có xác nhận coach. Chưa Gold, QC hoặc Release.
