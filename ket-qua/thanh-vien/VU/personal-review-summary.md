> Cập nhật 11/12/2026: bộ nhãn hiện tại sau phiếu Minh duyệt là203hộp (48/65/90). Bản dưới giữ bằng chứng cá nhân ở các mốc trước; số205/92 và trạng thái chờ ở các đoạn lịch sử không thay trạng thái hiện tại. Gold không có theo coach quaMinh. Xem ../../completion-status.md và ../../qc5-current-input-manifest.json. Chưa phải chữ ký nghiệm thu cá nhân.

# Bằng chứng cá nhân Vũ, bản nháp để Minh duyệt

Thành viên: Tạ Xuân Anh Vũ, VU, 2A202603173. Nguồn chính là hồ sơ đã có ở HEAD `78af897`; hash từng nguồn trong `verification.json`. Tổng hợp ngày 11/12/2026. Chưa phải bài tự nhận xét hoặc chữ ký cá nhân của Vũ.

Các thành viên trực tiếp xem bằng chứng và quyết định giữ, sửa, xóa nhãn; AI hỗ trợ phân tích và thực thi thay đổi đã duyệt.

## Vai theo lịch

| Vòng | T | K1 | K2 |
| --- | --- | --- | --- |
| 1 | Vũ tác giả L2 | Vũ kiểm L1 của Minh | Vũ kiểm L3 của Văn |
| 2 | Vũ tác giả L2 | Vũ kiểm L3 của Văn | Vũ kiểm L1 của Minh |

Nguồn: `ket-qua/schedule.csv`, `schedule_r2.csv`. L2 task39/job37 trong hồ sơ gốc của Vũ khác task45/job44 là bản local trên máy Minh. Quy trình dùng bản sao là ngoại lệ chưa thấy coach chấp thuận, không ghi thành kiểm trên máy tác giả đúng đề.

## Việc đã có bằng chứng và người xác nhận

| Phần việc | Bằng chứng đang có | Phạm vi xác nhận |
| --- | --- | --- |
| Guideline v0 và luật hướng | VU/README.md, rule-proposal.md, rule_reverse.py | Hồ sơ giao Vũ phụ trách. Log tái kiểm code/test được lưu; chưa có chữ ký mới của Vũ cho ba CR. |
| r0 L2 và T vòng 1 | r0_L2.csv 123 hộp; r1_L2_T.csv 70 hộp | Tái chạy cost được kept40, edited16, deleted67, added14; 0,3×67+14+0,5×16=42,1. Hai hộp T ngoài 50m có trong lịch sử, không gọi T70 là bộ hiện tại. |
| K1 L1 vòng 1 | VU/audit_log_r1.csv và K1-L1-review-20261210.md | Vũ đã chốt xóa #7230/#7246/#7277 là xe thu dữ liệu; thao tác được lưu trong nhật ký kỹ thuật. Nguồn #7230/#7246=PL vì hình học r0/T không đổi; #7277=T vì tâm/kích thước đã thay. |
| K2 L3 vòng 1 | VU/K2-L3-provenance.json và audit | Vũ chốt xóa #7313, giữ #7357, giữ hướng #7353, #7374 dài7m, #7291 không sửa. Thao tác được lưu trong nhật ký kỹ thuật. Tâm #7374 được Minh sửa sau đó, không gán cho quyết định ban đầu của Vũ. |
| T L2 vòng 2 | VU/round2-author-log.csv và provenance | Có hồ sơ rà tổng quan 6 frame, Save/xuất 65 hộp từ POST_REVIEW, không import lại K2 cũ; chưa có xác nhận độc lập từng ca của Vũ. |
| K1 L3 vòng 2 | VU/round2-L3-K1-provenance.json, review-audit, pending | T93→K1 93, không sửa, không thêm lỗi xác nhận. MINH K2 sau đó xóa #7326 và bật occluded; POST hiện92. Không nói Vũ đã xác nhận cả93 hộp. |
| K2 L1 vòng 2 | VU/audit_log_r2.csv, restoration.json, MINH-decisions.csv | K1 47→K2 48: Minh duyệt khôi phục người cũ7446 thành7454; Thao tác thuộc lượt được giao VU, theo nhật ký. E5 nặng nguồn K1; box_id ở dòng lỗi để trống vì bản trước không có hộp. Không ghi Vũ tự xác nhận người này. |
| Bổ sung sau K2 | MINH/post-K2-approved-provenance.json, post-review-summary.md | Minh duyệt #7243 L0,6/W0,7; #7392 L0,8/occluded1. Không ghi lại thành lượt K2 của Vũ/Văn hoặc sửa audit lịch sử. |

Audit cá nhân đã có: vòng1 5 dòng (4E6, 1E3), nguồn PL2/T3; vòng2 1E5 nguồn K1. Các dòng không phải toàn bộ phạm vi nhóm đã rà. Số0 trong bảng tổng chỉ nghĩa chưa có dòng mã tương ứng, không chứng minh nhãn sạch lỗi.

## Điểm yếu và mục tiêu đề xuất, chưa ký thay Vũ

Báo cáo nhóm v0 nêu ba hộp L2 bị xóa rồi Minh duyệt khôi phục (#7451/#7452/#7453). Báo cáo v1 ghi lỗi nguồn T của L2: 1E4 và8E8, cùng7 lỗi nguồn T của L3 còn sau K1 do Vũ được phân lịch. Đây là tổng hợp từ audit hiện có, không dùng xếp hạng hoặc suy ra tỷ lệ cải thiện khi chưa có Gold cùng mẫu.

Đề xuất để Vũ tự chọn/xác nhận: (1) kiểm đúng vật trước khi xóa, ghi lý do rõ cho7451/7452/7453; (2) rà lớp và occluded trên camera, đặc biệt vật giống cây/người và vùng che; (3) sau đổi kích thước kiểm tâm và mặt thân quan sát được như ca7374; (4) quét vùng chưa có hộp để tìm E5, không chỉ đi theo cờ script.

Chưa ghi Vũ tự học xong phiếu `ngay-24/phieu-ca-nhan.md`, tự chốt mục tiêu, duyệt CR, rà độc lập đủ65 hộp T L2 hoặc ký QC5. Các việc này cần xác nhận thật của thành viên và đúng dữ liệu coach.

## Nhật ký hỗ trợ kỹ thuật trong lượt bổ sung

Tạo worktree riêng, chỉ đọc lịch sử/tệp, tìm nguồn r0/Gold, kiểm hash và cấu trúc, chạy8 test tự tạo, tái lập cost, chạy6 luật và đếm điểm14 ca khó. Soạn các tài liệu trong `local/VU-evidence-20261211/`. Không thay tệp MINH/VAN/VU đã commit, không điều khiển nhãn CVAT, không tạo xác nhận con người mới, không công bố.
