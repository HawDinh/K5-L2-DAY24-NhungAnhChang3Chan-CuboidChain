> Phiên bản nhãn chuẩn bị QC5 được chốt tại commit **[7c39eb6](https://github.com/HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain/commit/7c39eb6287493cdb432dd4d4089ff123c789b027)**. Kiểm đúng hashes trong qc5-input-manifest.json; chưa thực hiện QC5 hoặc ký chất lượng.

# Bản sau sửa và đầu vào chuẩn bị QC5 — 11/12/2026

Đã tích hợp Văn `a6910c3` và áp dụng G1/G2/O1 theo Minh duyệt. Đã Save qua SDK,
đọc lại toàn bộ shape và xuất trực tiếp từ CVAT. **Tổng vẫn 205 hộp**.

| Phần | Task/job | Snapshot đang dùng | Hộp | Thay đổi mới |
| --- | --- | --- | ---: | --- |
| L1 | 43/42 | snapshots/r2_L1_POST_REVIEW.csv | 48 | #7243: L = 0,6 m; W = 0,7 m. |
| L2 | 45/44 | snapshots/r2_L2_POST_REVIEW.csv | 65 | #7392: L = 0,8 m; occluded = 1. |
| L3 | 44/43 | snapshots/r2_L3_POST_REVIEW.csv | 92 | Không sửa nhãn; xuất lại từ server để cùng bộ đầu vào. |

Chỉ đổi bốn trường trên hai hộp. Các trường khác, lớp, ID và số lượng giữ
nguyên. #7454 vẫn có; #7244, #7245, #7279 vẫn xóa. #7243 có 107 điểm trong hộp
(giữ đủ 103 điểm cũ), #7392 giữ đủ 132 điểm. Chưa chứng nhận toàn thân hoặc Gold.

## Mốc xác nhận của Văn

Văn chốt giữ xóa ba vùng L1 và giữ hình học #7392 ở bản **trước G1/O1**, khi
L còn 1,5567818293 m. Hai snapshot PRE_QC_CONFIRM giữ nguyên làm bằng chứng
cho mốc đó. Duyệt mới của Minh thay riêng L/occluded của #7392, không gán thành
Văn đã xác nhận hình học mới. Ba quyết định giữ xóa vẫn có hiệu lực; quyết định
giữ/xóa chưa phải phép đo Gold hoặc chứng nhận đã loại trừ hết E5.

## Lịch sử và số liệu

- Snapshot T/K1/K2, PRE_QC_CONFIRM và audit vòng 2 đều giữ nguyên.
- Audit vòng 2 vẫn 17 dòng có mã; script_eval_r2 vẫn đo đúng T/K1 trước sửa.
  Các thay đổi bổ sung không được ghi như một lượt K2 mới của Vũ/Văn.
- Bốn trường mới được ghi riêng tại MINH/post-K2-approved-actions.csv;
  API, hashes và phạm vi xác nhận tại MINH/post-K2-approved-provenance.json.
- Bộ K2 lịch sử có 15 cờ; bộ POST_REVIEW hiện tại còn **13 cờ ứng viên**:
  L1 có 8, L2 có 2, L3 có 3. Hai cờ E3 của #7243/#7392 đã hết sau sửa.
  Đây không phải 13 lỗi đã xác minh; các giới hạn nền, chiều sâu và phần khuất
  vẫn theo bảng rà, không sửa chỉ để hết cờ.

## Dùng đúng bộ đầu vào QC5

Chốt phiên bản nhãn bằng ba file POST_REVIEW trên, cùng guideline_v1.md,
schedule_r2.csv và frames.txt. Mốc commit/hashes sẽ nằm trong
`qc5-input-manifest.json`; bản hướng dẫn tại `qc5-input.md`.
Không dùng K2 hoặc PRE_QC_CONFIRM cũ thay cho nhãn sau sửa trên CVAT hiện tại.
Nếu sửa nhãn hoặc guideline tiếp, phải tạo phiên bản và manifest mới trước
khi lấy mẫu; không âm thầm thay đầu vào của cùng một lượt QC.

Chưa thực hiện QC5, chưa điền hai CSV QC hoặc số Gold. Vẫn HOLD ở nghiệm thu:
chưa có coach duyệt CR, frame khó/bẫy, Gold và cách xử lý r0 L3 lịch sử.
Chốt phiên bản đầu vào không đồng nghĩa đã đạt chất lượng hoặc ký Release.
