# Bàn giao phần Văn - Lab24

Ngày ghi nhận: 10/12/2026. Nhánh `lab24/van`, đã cập nhật bộ phân công đến commit
`c0ff911`. Người thực hiện: Văn, có AI hỗ trợ tạo nhãn và tự kiểm. Đây là hồ sơ
chuẩn bị, chưa phải xác nhận nộp đủ bài nhóm.

## Đã thực hiện

- Tạo task L3 trên CVAT online theo yêu cầu người dùng:
  https://app.cvat.ai/tasks/2827260/jobs/4813559
- Gán cuboid Shape cho đúng 6 frame, giữ danh sách và SEED 20261210.
- Bản xuất tác giả hiện có 94 hộp, theo thứ tự frame là 20, 30, 9, 8, 16, 11.
- Đối chiếu camera và LiDAR, loại các ứng viên nhầm bụi cây, hàng rào, xe đạp đỗ
  không có người và công trình trạm bus. Các ảnh và dữ liệu dựng để kiểm nằm trong
  `local/`, không nằm trong hồ sơ Public.
- Kiểm trực tiếp hộp #1/#2 ở frame đầu. Bỏ hộp mới #2 bị trùng, giữ hộp người dùng
  đã vẽ và căn kích thước hộp #1 thành 4,60 x 1,80 x 1,50 m. Đã bấm Save trên CVAT.
- Chuẩn bị đề xuất luật hộp trùng và 6 ca kiểm hình học tự tạo. Minh tích hợp khi
  nhóm duyệt; chưa sửa bản chính `ket-qua/checks.py` do Minh phụ trách.
- Chuẩn bị hai phiếu QC5, kế hoạch mẫu, quyết định Hold, báo cáo Gold chờ coach và
  PDF đủ 5 trang theo khuôn bài. PDF chỉ có bảng, biểu đồ và sơ đồ.

## Tệp bàn giao

| Tệp | Nội dung và tình trạng |
| --- | --- |
| `../../present.pdf` | Bản trình bày 5 trang, chờ số liệu vòng 2 và Gold |
| `../../decision.md` | Hold do thiếu bộ v1, lượt kiểm và mẫu QC chính thức |
| `../../qc5.csv`, `../../qc5-frames.csv` | Đúng tiêu đề, chưa có dòng kết quả kiểm chính thức |
| `../../gold_report.md` | Ghi rõ chưa có số coach công bố, không điền F1 giả |
| `qc5-plan.md` | Hạn ngạch 60 hộp, cách khóa mẫu và kế hoạch quét E5 |
| `self-review.csv` | Tự kiểm tác giả, tách khỏi audit K1/K2 |
| `rule_duplicate.py`, `test_rule_duplicate.py` | Luật đề xuất và 6 ca hình học tự tạo |
| `rule-proposal.md` | Căn cứ, giới hạn và cách tích hợp luật |
| `truck97-review.md` | Rà mái/cabin, đường dẫn serverID và giới hạn chiều dài |
| `member-report.md` | Đầu vào model, việc đã làm và mục tiêu lượt sau |

## Những phần chưa thể xác nhận hoàn tất

1. Vũ chưa đưa guideline v0/v1 được duyệt vào bộ hồ sơ hiện có.
2. Chưa có bằng chứng Minh/Vũ đã kiểm L3 theo vai K1/K2. Không ghi AI tự kiểm thành
   hai lượt kiểm độc lập. Nhật ký audit cá nhân của VAN giữ nguyên tiêu đề vì chưa
   kiểm chéo trên task L1/L2 ở máy tác giả.
3. L1 hiện chỉ có `r0_L1.csv`; thiếu bộ cuối L1/L2 và toàn bộ bộ K2 vòng 2 đã khóa.
4. Đã xuất snapshot tác giả L3 thật. Còn thiếu r0 lịch sử và các snapshot K1/K2 chưa diễn ra; không tạo giả các bản này.
5. Xe tải #97, `s05f01`, cần xác minh chiều dài phần sau đang bị che. Chiều dài
   13,9 m hiện là ước lượng. Những vật xa/thưa điểm vẫn cần lượt kiểm độc lập.
6. Chưa có kết quả Gold của coach. Chưa thể ghi ba nhận xét có số hoặc F1 cuối.

## Kết quả kiểm hồ sơ

- Luật đề xuất: 6/6 test tự tạo đạt. Đây không phải recall/precision trên dữ liệu lab.
- PDF: đã render và kiểm trực quan đủ 5 trang; không nhúng ảnh VF/CVAT/BEV.
- Checkpoint nhóm: còn thiếu snapshot, guideline và các đầu ra người khác phụ trách.
  Xem `submission-check.txt` để đối chiếu kết quả kiểm cấu trúc.
- Không ký Release, không đánh dấu đã hoàn tất K1/K2, chưa nộp LMS hay push bài hoàn chỉnh.

Các báo cáo chỉ phản ánh bằng chứng hiện có. Nhóm cần bổ sung đầu vào còn thiếu
trước khi đóng bài nộp, thay các mục chờ bằng kết quả thực rồi chạy lại checkpoint.

## Cập nhật xe tải sau rà bổ sung

Đã sửa phần mái: H 3,15 m thành 3,45 m, căn đáy và Save/reload trên CVAT.
Đối tượng có serverID `2013981826`, frame 5 (ID hiển thị từng là #97, hiện #84).
Chiều dài 13,9 m chưa xác minh sau khi đã rà camera lân cận và LiDAR; không ghi đạt.
Xem `truck97-review.md` để đọc bằng chứng và kết luận LOW_VISIBILITY.

## Bản bàn giao mới nhất

Đã được người dùng cho phép xuất. Bản `snapshots/r1_L3_T.csv` có 94 hộp, ID server thật, kèm rx/ry để giữ thông tin nghiêng. Xem ghi chú và manifest trong thư mục VAN. Các số đếm 96/97 ở phần lịch sử là mốc cũ, không phải bản hiện tại.

Bản bàn giao tác giả đã đóng gói ở `local/VAN-L3-handoff.zip`. Tin nhắn để người dùng tự gửi: `tin-nhan-ban-giao.txt`. Chưa gửi tin nhắn thay người dùng.
