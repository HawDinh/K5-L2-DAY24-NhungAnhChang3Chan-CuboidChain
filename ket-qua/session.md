> Hiện tại: đã Save phiếu Minh duyệt, xuất203hộp (48/65/90),6occluded+2xóa; các thao tác giữ đã đóng. qc5.csv có60mẫu,3frame; GoldN/A, HOLD. Xem completion-status.md và qc5-current-input-manifest.json. Các đoạn dưới giữ lịch sử.

> Cập nhật 11/12/2026: Minh truyền đạt coach xác nhận không có Gold; các chỉ tiêu Gold là N/A, xem gold_report.md. Đã chuẩn bị cục bộ 60 mẫu AI / 3 frame và ảnh duyệt, chưa sửa nhãn hoặc đưa vào QC chính thức. Trạng thái HOLD; xem thanh-vien/MINH/final-review-status.md. Các cập nhật dưới giữ lịch sử.

> Đã áp dụng G1/G2/O1 Minh duyệt, tích hợp Văn a6910c3 và xuất POST_REVIEW thật: L1=48,L2=65,L3=92,tổng205. #7243 L0,6/W0,7m;#7392 L0,8m/occluded1;mọi trường khác giữ. K2/PRE_QC_CONFIRM và audit17dòng không đổi; log bổ sung củaMINH riêng. Còn13cờ ứng viên. Phiên bản đầu vào chuẩn bịQC5 tại qc5-input-manifest.json; chưa QC5/Gold/Release. Xác nhận Văn về hình học7392 là mốc trước sửa, không gán thành duyệt bản mới.

> Rà bổ sung sauK2 đã nhận001ecba/37c8aca (15quyết địnhL1 củaMINH). Đã rà15cờ trên14ID; đề nghị G1:7392 L0.8m,G2:7243 L0.6/W0.7m,O1:7392 occluded1. ChờMINH duyệt tại thanh-vien/MINH/post-K2-flags-review.md; chưa sửaCVAT/snapshot/audit. Giữ205hộp và các quyết định cũ. Các giới hạn bằng chứng vẫn còn, chưa khóaQC/Gold/Release.

> Đã tích hợp đủ snapshot T/K1/K2 vòng2:K2L1=48(VUde5dd00,thêm7454 sauMINH duyệt),L2=65(VANdc27414,sửa7377/7392),L3=92(MINH duyệtD1/O6),tổng205hộp. API cả3task khớp snapshot; audit_r2=17dòng cómã,không trộnlogthao tác. K2còn15cờ ứng viên, gồm7392/E3 sau đổiPedestrian; giữ hình học theoVAN,chưa xác minhE3. Đã có member_report_v1.md,script_eval_r2.json và round2-integration.md. Chưa khóaQC,thiếucoachCR/framekhó/Gold,r0L3;HOLD,khôngkýRelease. Các cập nhật dưới đây là lịch sử.

> K2L3 vòng2: đã nhận VU K1 fee30ea/93hộp qua origin/main2be6c88; API task44/job43 khớp. AI hỗ trợ MINH đã rà93ID/6frame và18ca sâu; đề nghị D1:xóaPedestrian7326 nghi cây, O6:bậtoccluded7284/7285/7287/7297/7346/7351. Chờ MINH duyệt tại thanh-vien/MINH/round2-L3-K2-review.md; chưa sửa task44/chưa xuấtK2cuối. Giữ các quyết định cũ7291/7357/Truck7374L7m+tâm đã sửa; chưa ký đạt/khóaQC.

> K1 L2 vòng2 đã bàn giao: MINH duyệt O7, đã lưu task45/job44 và xuất snapshots/r2_L2_K1.csv thật,65hộp/6frame. Chỉ đổi occluded7ID7379/7395/7413/7417/7419/7421/7437; readback xác nhận hình học/lớp/ID và mọi trường khác không đổi. Audit MINH có7E8 lượt2; VAN nhận K2L2 theo thanh-vien/MINH/round2-L2-K1-handoff.md sau khi bàn giao K1L1. Root kết thúc sửa task45; các ca khuất/chưa rõ giữ choK2, chưa ký đạt/Release.

> K1 L2 vòng2: AI hỗ trợ MINH đã rà65hộp/6frame, API khớp bảnT của VU. Đề nghị bật occluded7ID:7379/7395/7413/7417/7419/7421/7437; chờ MINH duyệt tại thanh-vien/MINH/round2-L2-K1-review.md. Chưa sửa task45/job44, chưa xuất K1 cuối, VAN chưa nhận K2L2. Các ca khuất/không rõ lớp giữ riêng; không ký đạt. VAN kiểm K1L1/task43, VU có thể kiểm K1L3/task44 song song.

> Vòng2L1 T đã hoàn tất sau MINH duyệtD/G/O:57→51hộp,xóa6ID7191/7194/7227/7229/7233/7257;căn7448 z=-0.82785,h=1.9043;occluded7201/7271/7272=1. APIreadback đúng thay đổi,không sửaL2/L3; xuất snapshots/r2_L1_T.csv thật. VAN nhận K1 task43/job42 theo MINH/round2-L1-T-handoff.md sau fetch. Root đã kết thúc thao tác task43. Các ca còn phân xử và9cờscript giữ rõ,không ký đạt hoặcRelease.

> Vòng2: đã tích hợp VU T L2 bf0c904 (65hộp) và VAN T L3 8f6e926 (93hộp). MINH đã rà57hộpL1 trên6frame/42camera và ca nghi vấn, API xác nhận task43 giữ nguyên đầu vào. L1 T chờ MINH duyệt3nhóm trong thanh-vien/MINH/round2-L1-T-approval.json: xóa6hộp,cănđáy7448,bậtoccluded3xe. Chưa xuất r2_L1_T.csv cuối;VAN chưa nhận K1L1 để tránh sửa chồng. Các ca chưa rõ giữ riêng, không ký đạt chất lượng toàntask.

> Chuẩn bị vòng2 sau MINH duyệt bảng rà: đã khôi phục4 hộp với ID7448/7451/7452/7453, thêm Pedestrian7449 vàCar7450, bậtoccluded7187/7234/7243/7250. L1=57,L2=65,L3=93; đọc lại cả3task khớp POST_REVIEW, K2 lịch sử không đổi. guideline_v1.md giữ phần hiệu lực v0,3CR cho_duyet; chưa có coach xác nhận CR. Phân việc tại round2-handoff.md, schedule_r2.csv và round2-workplan.csv. Các lượt vòng2 chưa diễn ra, không tạo snapshot r2 bằng sao chép đầu vào.

> Sửa bổ sung MINH sau K2: đã nhận VU df5c952 (Truck7374 giữL7m), rồi MINH yêu cầu sửa lệch tâm. Đã sửa riêng x/y về(-0,2482419745;11,2500098450), giữ93 hộp và mọi trường khác;0→2910 điểm. Nguồn làm việc L3 hiện là snapshots/r1_L3_POST_REVIEW.csv; r1_L3_K2.csv giữ nguyên làm mốc VU. Audit hậu kiểm MINH riêng, không tính như lượt VU hoặc lỗi trong K1. Báo cáo rà sâu và gallery riêng đã sẵn sàng; còn4 đề nghị khôi phục,4 thuộc tính che khuất và2 ứng viên E5 cần MINH duyệt/định vị tiếp. Root audit có10 dòng có mã từ các thành viên; dòngE3 chiều dài do VU chốt giá trị, chưa có đo toàn thân.

> Cập nhật tích hợp/rà bổ sung11/12/2026: đã nhận VAN đến40a19e0 (K2 L1:54 hộp, thêm Bus7445/Pedestrian7446/Cyclist7447) và VU đến40ef8d3 (K2 L3:93 hộp, xóa7313 đã duyệt). K2 L2:62 hộp; tổng209 hộp. Báo cáo rà sâu và bảng duyệt tại thanh-vien/MINH/round1-deep-review.md, round1-approval-plan.json; các đề nghị thêm/sửa trùng với phần VAN/VU mới làm đã được loại khỏi danh sách chờ. Root audit gồm9 dòng có mã; các ACTION_LOG_ONLY vẫn ở nhật ký cá nhân. Những thông tin51/94 hộp ở cập nhật cũ dưới đây là lịch sử.

> Rà bổ sung 11/12/2026: đã tích hợp VAN K2 L1 đến d77f214, còn51 hộp; đủ bản K2 vòng1 của L1/L2/L3 (51/62/94). Giữ đủ20 sự kiện thao tác của VAN khi xử lý xung đột audit; chưa phân loại chúng thành lỗi. AI rà sâu23 ca và dò các vật nghi thiếu, tạo round1-deep-review.md cùng round1-approval-plan.json trong thư mục MINH. Đề nghị khôi phục4 hộp, bật che khuất4 hộp và căn thêm5 vật; tất cả chờ MINH duyệt, chưa sửa CVAT trong lượt bổ sung. Báo cáo PDF nộp trước giữ nguyên làm lịch sử. Còn thiếu r0 L3 lịch sử; vòng2/QC/Gold chưa xong, HOLD.

> Cập nhật nộp trước 11/12/2026: tích hợp VU K1 L1 (55 hộp), VAN K1 L2 (62 hộp, b423110 xác nhận giữ xóa), VU K2 L3 (94 hộp, rà AI có giới hạn), và MINH K2 L2 (62 hộp đọc server, không sửa thêm). PDF hiện tại: bao-cao-nop-truoc.pdf. Còn thiếu K2 L1, r0 L3, vòng2 và QC5/Gold; HOLD. Thông tin trạng thái cũ bên dưới không thay thế cập nhật này.

> Trạng thái mới nhất 10/12/2026: MINH chọn làm tiếp trên máy MINH. VU kiểm K1 L1 task43/job42; VAN kiểm K1 L2 task45/job44 (bản sao 70 hộp/42 ảnh). MINH đã xuất K1 L3 task44/job43: 94 hộp, ba sửa đổi đã duyệt, hai lỗi E1/E8 đã xác minh. Snapshot `r1_L3_K1.csv`, audit riêng MINH và provenance giữ nguồn AI hỗ trợ. Chờ VU K2 L3, VAN K2 L1 và VAN bàn giao K1 L2 cho MINH K2. Các mô tả chờ K1 L3 online hoặc L2 trên máy VU phía dưới là lịch sử; task online chưa đổi. Chuyển bản sao là ngoại lệ RULES.md, chưa có xác nhận coach. Chưa hoàn tất vòng1 hoặc Release.

# Session Day 24 · NhungAnhChang3Chan

Trạng thái: đã có snapshot tác giả L1/L2/L3 (58/70/94 hộp); đang rà ngoại tuyến và chờ hoàn tất các lượt kiểm chéo trực tiếp. Xem [kết quả rà và bước tiếp theo](REVIEW_NEXT_STEPS.md).

Cập nhật L3: MINH đã duyệt và AI đã áp dụng đúng 3 thay đổi trên bản sao local
task 44/job 43, giữ 94 hộp. Bản xuất và nhật ký hỗ trợ đã lưu riêng; task online
của VAN chưa đồng bộ, chưa chốt snapshot K1 chính thức. Xem
[bàn giao L3 đã duyệt](thanh-vien/MINH/L3-approved-handoff.md).

- Level: L2
- Thành viên theo thứ tự session.py: MINH, VU, VAN
- Phân vai: xem TEAM.md và PHAN_CONG.md trong thư mục này.
- Dữ liệu: gói Data-VF coach chỉ định; giữ ngoài repo, cấu hình đường dẫn máy MINH trong `local/data-vf.ps1`.
- Kiểm cấu trúc dữ liệu: 5 sequence, 60 BIN mỗi sequence (300 BIN tổng cộng); mỗi sequence có 7 thư mục camera và 420 tệp camera. Không có BIN rỗng hoặc sai bội số 16 byte. `check_setup.py --data-vf` đã đạt; chưa đánh giá chất lượng nội dung ảnh/đám mây điểm.
- Cập nhật môi trường máy MINH: CVAT backend/UI 2.83.0, SDK 2.83.0; URL http://localhost:8080 (8090 cũng hoạt động). UI/API và SDK xác thực đã đạt. Đã tạo task lab24 L1 như bảng dưới; quyền ghi tạm thời dùng khi tạo task đã thu hồi.
- Quyền chọn frame: coach cho nhóm tự chọn frame và SEED (theo thông tin nhóm cung cấp trong chat).
- SEED nhóm chọn: **20261210**, theo ngày chốt danh sách 10/12/2026, không thử nhiều SEED để chọn cảnh dễ.
- Danh sách chính: [frames.txt](frames.txt), 18 dòng, thứ tự L1 → L2 → L3. Bản local/frames.txt là bản sao để tương thích lệnh lab.
- SHA256 danh sách frame do session.py in (UTF-8, mỗi mã một dòng, kết thúc LF): `b596b35ea99393386131a0b6e832120dda38e032929f001e92c935be63029940`.
- Lịch: [vòng 1](schedule.csv), [vòng 2](schedule_r2.csv); giữ tác giả/frame, đổi K1/K2 ở vòng 2.
- Cấu hình pre-label L1, đề xuất dùng chung cho nhóm: [prelabel_config.json](prelabel_config.json), sao chép nguyên bản `best_config.json` Day14 của MINH; đây là cấu hình duy nhất nhóm đã cung cấp lúc tạo L1. Trong báo cáo Day14, cấu hình này có chi phí sửa 33,0 trên tập A so với 36,2 của cấu hình gốc; chưa có phép so cấu hình giữa các thành viên trên cùng một frame. VU/VAN cần dùng cùng file cho L2/L3 hoặc thống nhất và ghi lại thay đổi trước khi nạp pre-label; không tự ghi đè r0 đã lưu.
- Guideline v0 đã được nhóm thống nhất: CHƯA

| Phần việc | Máy tác giả | Task ID | Frame theo schedule.csv |
| --- | --- | --- | --- |
| L1 | MINH | 43, job 42 | s01f15 s02f23 s03f06 s04f52 s05f32 s05f59 |
| L2 | VU, CVAT local máy VU | Task 39 / Job 37, http://localhost:8080/tasks/39/jobs/37 trên máy VU | s01f44 s02f54 s03f36 s03f50 s04f38 s05f19 |
| L3 | VAN, CVAT online | https://app.cvat.ai/tasks/2827260/jobs/4813559 | s01f27 s02f07 s02f42 s03f24 s04f10 s05f01 |

## Nhận bàn giao từ VU và VAN

Đã nhận L1 T tại `1eed1a1`; fetch và ghép VU đến `fd434ee`, VAN đến `24ce0b0`, MINH đến `4276b40`.
Đây là tiếp nhận hồ sơ, chưa phải xác nhận nhãn đạt hoặc hoàn thành kiểm chéo.

- VU: r0 L2 123 hộp, r1 L2 T 70 hộp; 2 hộp ngoài phạm vi 50 m cần rà (#4830, #4831). Các cờ starter #4778, #4824, #4836 (E2), #4837 (E3) là đầu vào cho VAN kiểm K1, chưa tự coi là lỗi đã xác minh. Trên nhánh `lab24/vu` (`fd434ee`), VU đã sửa làm rõ `R-NAC-01` trong `guideline_v0.md` và lập checklist K1 L1.
- MINH: đã xong lượt tác giả L1 trên job 42 và đẩy [r1_L1_T.csv](snapshots/r1_L1_T.csv) (`1eed1a1`, 58 cuboid trên đủ 6 frame: `51 Car, 5 Cyclist, 2 Pedestrian`; chi phí sửa so với `r0_L1.csv` là `14,2`, tiết kiệm `75,5%`). Chờ VU kiểm K1 L1 trên máy MINH, sau đó VAN kiểm K2 L1.
- VAN: r1 L3 T 94 hộp, còn thiếu r0 lịch sử. Không dựng r0 từ bản tác giả. Lưu ý s05f01 #2013981826 LOW_VISIBILITY, s01f27 #2013981746 có rx/ry khác 0, #2013981742 có cờ E2. Phải xem camera/LiDAR trước khi sửa và ghi audit.
- Script `ket-qua/checks.py` (trên nhánh `lab24/minh`): đã tích hợp **6 luật** (`R_DAY`, `R_SIZE`, `R_PTS`, `R_DUPLICATE`, `R_REVERSE`, `R_OFFSET`) và chạy kiểm thử không lỗi trên các bản tác giả; `script_report.md` ghi nhận `recall`/`precision_toi_thieu` là `null` cho tới khi đủ snapshot K1 và `audit_log_r1.csv`.
- L3 dùng CVAT online khác quy trình local trong RULES.md. Ghi rõ ngoại lệ thực tế, cần coach xác nhận cách kiểm/bàn giao; localhost trên máy MINH không mở task local của VU.

Trạng thái các lượt kiểm chéo còn thiếu (cần làm thật trên CVAT, không tạo giả):
1. Vòng 1: `K1 L1` (VU trên máy MINH), `K2 L1` (VAN trên máy MINH), `K1 L2` (VAN trên máy VU), `K2 L2` (MINH trên máy VU), `K1 L3` (MINH trên `app.cvat.ai`), `K2 L3` (VU trên `app.cvat.ai`).
2. Sau vòng 1: gom `audit_log_r1.csv`, chạy `script_eval.py` và `audit_report.py`, chốt `member_report_v0.md`, `cr_form.csv`, `guideline_v1.md`, rồi chạy Vòng 2 và QC5.

## Task L1 sẵn sàng kiểm/sửa nhãn

- Task: `DAY24-NhungAnhChang3Chan-L1-MINH`, http://localhost:8080/tasks/43
- Job gán cho tài khoản CVAT `ongbin123` (cùng tài khoản đã làm Day14): http://localhost:8080/tasks/43/jobs/42
- PointPillars chạy mới trên đúng 6 frame, 4 lượt quay, `score_thr=0.4`, `min_points=5`, phạm vi 50 m; không dùng Gold hoặc nhãn tham chiếu làm đầu vào.
- Đã nạp **95 cuboid Shape**, nguồn `auto`, 5 lớp Car/Truck/Bus/Cyclist/Pedestrian; bản dự đoán hiện có 81 Car, 13 Cyclist, 1 Pedestrian, chưa có Truck/Bus. Đây là nhãn gợi ý cần người kiểm, không phải kết quả hoàn thành.
- Số hộp theo thứ tự frame: 13, 20, 18, 12, 23, 9. Hai hộp có cảnh báo kích thước từ detector cần kiểm lại; vẫn giữ nguyên dự đoán để làm r0.
- Đã đọc lại API để kiểm đủ 6 PCD và 42 ảnh camera, đúng thứ tự frame, 95 hình học cuboid khớp đầu ra model, không có Track/Tag.
- Snapshot trước khi người sửa: [snapshots/r0_L1.csv](snapshots/r0_L1.csv), dùng ID thực CVAT. Giữ nguyên tệp này; sau khi MINH sửa xong xuất tệp mới `r1_L1_T.csv` trước khi bàn giao K1.
- SHA256 JSON dự đoán gốc (giữ local): `a2b41d019436fdf83f941ad6109711de8f35d9508d951a367fc0b0bcd1e31ed6`.
- BIN/PCD/ZIP/ảnh và JSON dự đoán gốc nằm trong dữ liệu ngoài repo hoặc `local/`, không push lên GitHub.

## Phối hợp trong ngày 10/12/2026

Theo MINH cung cấp: đã gửi lời mời collaborator tới VAN và VU; chưa xác minh hai
bạn chấp nhận. VU làm vào chiều nay. MINH có thể làm lượt T của L1 trước và giữ
snapshot riêng; bàn giao K1 vòng 1 của L1 cho VU khi bạn có mặt, sau đó VAN kiểm K2.
Giữ nguyên lịch hai vòng và ghi thời gian thực tế, không coi lượt kiểm chờ là đã xong.

## Cách chọn và kiểm lại

Dùng Python 3.11, `random.Random(20261210)` trong
[scripts/select_team_frames.py](../scripts/select_team_frames.py). Mỗi người có
một frame từ mỗi sequence 01–05, cộng một frame từ sequence bổ sung khác nhau.
Ba sequence có 4 frame, hai sequence có 3 frame (thứ tự 01–05: 3, 4, 4, 3, 4).
Chọn một chỉ số trong mỗi đoạn thời gian bằng nhau; nếu khoảng cách giữa hai
chỉ số liên tiếp dưới 10 thì lấy lại bộ chỉ số của sequence đó. Sau đó xáo các
chỉ số để chia người và sắp tên frame tăng dần trong từng L. Chỉ số frame bắt
đầu từ 00, ánh xạ theo danh sách BIN sắp tên tăng dần, đúng cách repo Day 14 và
`checks_starter.py` đọc dữ liệu.

Đã kiểm 18 frame không trùng, đủ 6 frame/người, đủ cả 5 sequence/người và khoảng
cách tối thiểu 10 chỉ số trong cùng sequence. Từng BIN được đọc dạng float32
little-endian Nx4, không rỗng, không có NaN/Inf; từng frame có đủ 7 tệp camera
cùng timestamp, không rỗng (126 tệp). Đây là kiểm cấu trúc và tính khả dụng,
chưa đánh giá số vật, lớp vật, độ khó hoặc chất lượng ghép ảnh với LiDAR.

Tái lập mà không sửa bộ đã chốt:

```powershell
# Đặt DATA_VF theo thư mục thật trên mỗi máy trước khi chạy.
.\.venv\Scripts\python.exe -X utf8 scripts/select_team_frames.py --data-vf "$env:DATA_VF" --seed 20261210 --out-dir local/replay_frames
```

Kết quả SHA256 phải khớp mã trên. Các file `frames_L1.txt`, `frames_L2.txt`,
`frames_L3.txt` trong `ket-qua/` dùng trực tiếp cho `--frames` của công cụ Day 14.
SEED chọn frame không thay cho seed lấy mẫu cuboid QC5; seed QC5 ghi riêng sau
khi khóa snapshot v1. Chưa chỉ định frame khó/bẫy thay coach; cần xác nhận danh
sách đó trước khi lấy mẫu QC5 theo hạn ngạch của đề.

Trước QC: ghi commit chứa bộ v1, tên snapshot r2_L1_K2.csv, r2_L2_K2.csv,
r2_L3_K2.csv, guideline v1, lịch vòng 2 và seed lấy mẫu. Chưa khóa bộ v1.
