# MINH bàn giao VAN kiểm K1 L1 vòng 2

MINH đã duyệt D/G/O trong chat. Đã lưu SDK và đọc lại task43/job42:
**51 hộp/6 frame**, gồm43Car,3Cyclist,4Pedestrian,1Bus.

- D: xóa7191,7194,7227,7229,7233,7257.
- G: #7448 z=-0,82785m,h=1,9043m,đáy=-1,7800m; giữ đỉnh/x/y/L/W/yaw/occluded.
- O: #7201,#7271,#7272 occluded0→1,giữ hình học.
- Không thêm ID,không sửa trường ngoài duyệt;51 hộp còn lại đã đối chiếu readback.
- Snapshot thật: `ket-qua/snapshots/r2_L1_T.csv`.
- SHA256: `e359730c2853a7462ecfa9944ad7fd12962f3b8d9836b3230f8d58ca0823bf92`.
- Nhật ký tác giả: `round2-author-log.csv`;nguồn: `round2-L1-T-provenance.json`.

Đây là MINH duyệt sau AI hỗ trợ rà và thao tác; chưa phải K1/K2 hoặc xác nhận
chất lượng toàn task. Đầu vào POST_REVIEW và snapshot K2 vòng1 giữ nguyên.
Task43 đã được root kết thúc thao tác, VAN có thể nhận K1 ngay sau fetch.

## Prompt chuyển sang tab Văn

```text
MINH đã hoàn tất và push lượt T vòng2 của L1, có MINH duyệt D/G/O.
Fetch origin/main mới nhất vào worktree riêng, không làm mất file chưa commit.
Đọc ket-qua/thanh-vien/MINH/round2-L1-T-handoff.md và provenance đi kèm.

Nhận K1 L1 tại http://localhost:8080/tasks/43/jobs/42 trên máy MINH.
Nguồn chuẩn là ket-qua/snapshots/r2_L1_T.csv:51 hộp trên6frame,
SHA256 e359730c2853a7462ecfa9944ad7fd12962f3b8d9836b3230f8d58ca0823bf92.
Không import POST_REVIEW57hộp hoặc K2 vòng1 lên task hiện tại.
Đã xóa7191,7194,7227,7229,7233,7257; đã căn đáy7448;
occluded7201/7271/7272 đã bật. Kiểm lại đúng trạng thái trước khi sửa.

Đọc guideline_v1.md: mục cóCR cho_duyet tiếp tục theo v0,không tự ghi coach duyệt.
Rà6frame và ghi điều VAN thực sự xác nhận, tách khỏi quan sátAI.
Ưu tiên7243(kích thước người bịSUV che),7244(người hay trụ sau lan can),
7245(vật thật/tương ứng sauSUV),7255(độ sâu phía taxi),7279(che khuất),
7280(Car van chở người hay Truck van hàng),7446(chân/nềnvỉa hè).
Kiểm lại7448 sau căn đáy,Bus7445 giữL10.2m đã VAN duyệt,
Car7450 tâm48.865m không dịch ra ngoài50m; rà E5 cả vùng không có hộp.
Các cờ trong MINH/round2-L1-T-flags.csv chỉ là ứng viên,không tự xóa để hết cờ.

Sau kiểm và Save, đọc server/xuất ket-qua/snapshots/r2_L1_K1.csv.
Ghi lỗi đã xác minh vào ket-qua/thanh-vien/VAN/audit_log_r2.csv,
round=2,lat=L1,tac_gia=MINH,nguoi_kiem=VAN,luot=2,
box_id theo bảnT; không có hộp trước sửa thì ghiE5 theo quy ước.
Không biến nhật ký tác giả của MINH thành auditK1; quyết định thao tác chưa
phân loại lỗi giữ riêng. Không có lỗi xác minh thì không tạo dòng lỗi giả.
Commit/push nhánh riêng và báo commit, số hộp, ca còn mở; bàn giao VU kiểm K2 L1.
Không sửaL2/L3 hoặc kýRelease ở lượt này. Chưa cóGold không điền sốGold.
```

Nếu CVAT khác snapshot khi nhận job, dừng Save và báo MINH số hộp/ID khác;
không tự import đè để ép khớp. Không hai chat Save đồng thời cùng job.
