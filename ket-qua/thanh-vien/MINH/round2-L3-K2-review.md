> **Đã áp dụng sau MINH duyệt D1/O6:** xóa7326,bậtoccluded7284/7285/7287/7297/7346/7351. Đã lưu và xuất thật snapshots/r2_L3_K2.csv:92hộp; readback xác nhận hình học/lớp/mọi trường khác của các hộp còn lại giữ nguyên. Audit MINH thêm1E6+6E8,lượt3,nguồnT. Các câu chờ duyệt bên dưới là hồ sơ đề xuất; ca giới hạn bằng chứng vẫn giữ, chưa khóaQC/Release.

# MINH rà K2 L3 vòng 2 — chờ duyệt D1/O6

Đã nhận VU K1 commit `fee30ea` và cập nhật checkout từ `origin/main`
(`2be6c88` có chứa bàn giao). VU xuất thật93 hộp, không sửa nhãn so vớiT;
audit lỗi mới còn0 dòng, lượt AI hỗ trợ có giới hạn, chưa VU ký đạt toàn task.
Đây là tiếp nhận snapshot để rà K2, không suy ra chất lượng từ0 dòng lỗi.

Task44/job43: http://localhost:8080/tasks/44/jobs/43.
Đầu vào `snapshots/r2_L3_K1.csv`: **93 hộp/6frame**,65Car,18Pedestrian,
4Cyclist,4Bus,2Truck. SHA256 chuẩn hóaLF:
`f27edaecf4e8d2df25d07dbb3f32aceaac8771d6876808617a85bdb605c47236`.
API đối chiếu đúngID/frame/class/occluded/rx/ry/hình học; khôngTrack/Tag.
**Chưa sửa task44, chưa xuất K2 cuối, chưa khóa bộ nhãn.**

## Phạm vi đã rà

AI hỗ trợ MINH đã xem đủ6montage/42camera vàBEV, ảnh cắt của93ID qua5contact
sheet; soi riêng18ca trên camera đối chiếu và látBEV/dọc/ngang. Đã tính điểm
cho93hộp, kiểm nền3ca và kiểm toàn chiều cao trong footprint3ca. Có đo LiDAR
ứng viên rider s04f10 để không thêm vật ngoài50m. Không dùngGold, không áp
dụngCR chưa coach duyệt, không chứng nhận đã tìm hếtE5 hoặc mọi trường hình
học của93hộp. Thao tác ghi/sửa chờ MINH quyết định.

Ảnh riêng: `local/r2-L3-K2-review/duyet.html`, không push ảnhVF/BEV.
Ledger93ID: `round2-L3-K2-review-ledger.csv`; số đo:
`round2-L3-K2-diagnostics.json`; API: `round2-L3-K2-readback.json`.

## Đề nghị MINH duyệt hai nhóm

| Nhóm | ID / frame | Đề nghị và căn cứ |
| --- | --- | --- |
|D1|7326/s02f07|Pedestrian chiếu vào gốc cây trên cam05/cam06, chưa thấy người tương ứng. Footprint có75 điểm từ z=-1.200 đến4.590m,46 điểm trên đỉnh hộp; chuỗi thẳng đứng nối lên thân cây. Đề nghị xóa E6, chờ MINH xác nhận ảnh.|
|O6|7284/s01f27|Đổi occluded0→1. Car trắng phía đối diện bị dải cây che phần dưới ở cam05 và xe khác che một phần ở cam09; giữ toàn bộ hình học.|
|O6|7285/s01f27|Đổi occluded0→1. Car/MPV đen có thật trên cam06/cam05; dải cây che phần dưới thân/bánh đáng kể.|
|O6|7287/s01f27|Đổi occluded0→1. Car đen phía đối diện bị dải cây che phần dưới thân và bánh; xác nhận thân xe ở cam06, không xóa.|
|O6|7297/s01f27|Đổi occluded0→1. Pedestrian áo xanh/xám có thật cạnh bãi xe; cây thấp che phần chân trên cam01/cam07, không tự đổi lớp sang Cyclist.|
|O6|7346/s03f24|Đổi occluded0→1. Pedestrian có thật trên cam09; lan can che phần dưới người ở cam08, đề nghị occluded1.|
|O6|7351/s04f10|Đổi occluded0→1. Car đen phía đối diện bị lan can vàng che phần thân dưới trên cam09/cam05.|

Duyệt cảhai nhóm dự kiến còn92hộp:65Car,17Pedestrian,4Cyclist,4Bus,2Truck.
Không có đề nghị sửa hình học hoặc chiều dài Truck7374. Các mãE6/E8 ở bảng
là đề nghị chưa áp dụng, chưa đưa vào audit lỗi đã xác nhận. Nếu MINH duyệt,
đọc lại server để tránh thay đổi đồng thời, áp dụng đúngD1/O6, Save/xuấtK2
thật rồi đối chiếu và ghi audit round2/luot3,ID theo bảnK1. Lỗi đã có trongT
ghi nguồnT; thao tác chưa phân loại giữ ở log riêng, không trộn vàoE1–E8.

## Giữ nguyên và giới hạn bằng chứng

| ID | Kết luận hiện tại |
| --- | --- |
|7291|Giữ quyết định trước: Car/occluded1, không sửa z hoặc kích thước. Chỉ1 ô nền đủ mẫu; ring q05=-0.816m không phải nền dưới xe đã xác minh. 247 điểm và hình ảnh bị xe/cây che.|
|7353|Giữ yaw4.75rad. Cam03/cam01/cam07 thấy đuôi xe trước LiDAR; cờ R_REVERSE/E1 chưa được camera xác nhận.|
|7357|Giữ tâm/occluded1 theo quyết định trước. 227 điểm dồn phía nhìn thấy; nền fit30/35 ô cho gap=-0.13054m, dưới ngưỡng0.30m. Không tự dịch tâm theo centroid.|
|7374|Giữ L7m và tâm(-0.2482419745,11.2500098450) đã duyệt;2910 điểm. Fit nền148/154 ô cho gap=-0.03265m. Chưa thấy đuôi nên không xác nhận chiều dài toàn thân/Gold và không xin duyệt lại quyết định cũ.|
|7288|Car47.477m/43 điểm, phần lớn bị xe gần che; chỉ một camera có hình chiếu đủ. Giữ LOW_VISIBILITY, chưa đủ căn cứ xóa hay đổi lớp.|
|7327|Pedestrian29 điểm; các điểm trong footprint chỉ cao từ-1.750 đến-0.231m, khác cây7326 có chuỗi tới4.59m. Giữ tạm, không xóa theo cùng quyết định với7326.|
|7329|Giữ Pedestrian39.277m/15 điểm. Một camera chồng với Cyclist trắng gần hơn (7314); không đổi lớp theo ảnh chồng một góc. Cần phân biệt độ sâu/đúng vật.|
|7335|Car47.404m chỉ5 điểm, đangoccluded1; chưa đủ nhận dạng toàn thân, không xóa chỉ theo số điểm.|
|7343|Car36.339m/27 điểm, đáy+0.345m ở vùng lối vào/cây/công trình. Chưa phân biệt xe trên nền cao với cây/công trình; không tự hạ về mặt đường xe thu dữ liệu hoặc xóa.|

Ba cờ script7291/E2,7353/E1,7357/E7 chưa biến thành lỗi đã xác minh. Giữ
quyết định trước về7291/7357/7374, không hỏi duyệt lại chiều dài7m. Mọi ca
LOW_VISIBILITY ở bảng không đồng nghĩa kích thước/định danh đã đạtGold.

## Quét vật thiếu

Rider phía trước ởs04f10/cam09 chưa có hộp:23điểmROI,21điểm trong ôx2..4m,
y50..52m; cụm gần ở khoảng51–52m,2điểm nền xa. Không thêm cụm này vì ngoài
50m; ROI không phải phép đo tâm xe chính xác. Xe dựng không người không
gánCyclist. Các nhóm người xa/xe sau cây vẫn cần thận trọng; lượt này không
chứng nhậnE5=0 hoặc đủ điều kiện khóaQC/Gold/Release.

MINH đang giữ lượtK2L3/task44; VAN kiểmK2L2/task45 và VU kiểmK2L1/task43
theo bàn giao riêng. KhôngSave chồng task hoặc importK2 vòng1 lên bản hiện tại.
