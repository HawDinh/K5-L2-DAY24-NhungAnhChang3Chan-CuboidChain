> Cập nhật sau MINH duyệt D/G/O: đã lưu và xuất r2_L1_T.csv từ CVAT,51hộp. Tác giả đã bàn giao VAN nhận K1; các câu “chưa áp dụng/chờ quyết định” bên dưới giữ làm lịch sử. Nguồn chính xác tại round2-L1-T-provenance.json; prompt tiếp nhận tại round2-L1-T-handoff.md. Còn9cờscript, chưa ký đạt chất lượng toàn task.

# L1 - lượt tác giả vòng 2 - MINH rà, chờ quyết định

Task43/job42: http://localhost:8080/tasks/43/jobs/42.
Đầu vào `r1_L1_POST_REVIEW.csv`:57 hộp/6 frame,47Car,5Cyclist,1Bus,4Pedestrian.
Chưa sửa CVAT trong lượt T này. Chưa xuất `r2_L1_T.csv` cuối hoặc bàn giao
VAN kiểm K1 vì cần MINH quyết định các thay đổi bên dưới.

## Phạm vi đã làm

AI hỗ trợ MINH đã xem đủ6 montage hiện tại/42 camera và BEV; xem ảnh cắt
theo từng ID của cả57 hộp qua3 contact sheet; soi riêng các ca nghi vấn trên
2-3 camera và lát cắt dọc/ngang/BEV. Đã dựng chẩn đoán điểm trong hộp cho57
hộp,fit nền cho9 ca. Không dùng Gold, không áp dụng3CR đang chờ coach, không
coi số điểm lớn là vật đúng hoặc montage là kiểm đầy đủ từng điểm hình học.
Không tuyên bố đã loại trừ hết E5 trên6frame hoặc đạt chất lượng toàn task.

Đọc lại API task43 và so với đầu vào: xem `round2-L1-T-readback.json`.
Ảnh riêng: `local/r2-L1-T-review/duyet.html`, không đưa ảnh VF/BEV lên GitHub.
Ledger57 ID: `round2-L1-T-review-ledger.csv`; mọi kết luận là quan sát AI để
MINH duyệt, chưa gán thành xác nhận độc lập của người kiểm khác.

## Ba nhóm đề nghị MINH duyệt

| Nhóm | ID / frame | Thao tác đề nghị | Bằng chứng và giới hạn |
| --- | --- | --- | --- |
| D - xóa6 hộp |7191,7194 /s01f15;7227,7229,7233 /s03f06;7257 /s05f32|Xóa khỏi nhãn tác giả vòng2|7191/7194 làCyclist chiếu lên cây/hàng rào, không nhận diện người và xe.7227/7229/7233 làCar phủ dải cây/tường; lát ngang cho điểm cây/vỉa hè, không có thân xe trên camera đối chiếu.7257 làCar phủ cây/rào; thiếu vật thật tương ứng. Nhiều ca có hàng trăm điểm vì cây/rào, R_PTS không bắt được. Đây là đề nghị theo bằng chứng nhìn thấy, không chứng minh không có vật khuất hoàn toàn.|
| G - căn đáy1 hộp |7448 /s04f52|Giữ đỉnh và footprint, đặt đáy=-1,7800m; z=-0,82785,h=1,9043|Đáy cũ=-1,3061m, nền fit=-1,7816m.45/45ô nền đồng thuận,sai số trung vị0,00324m. Cam03/cam01 cho hộp cũ chỉ bao phần trên xe; phần dưới bị xe trước che. Hình nháp giữ x/y/L/W/yaw/occluded và đỉnh cũ;223 điểm trước/sau, không tự coi kích thước mới làGold.|
| O - occluded3 hộp |7201/s02f23;7271,7272/s05f59|Đổi0→1,giữ hình học|7201 bị xe gần che đáng kể trong cam09/cam05;7271 có xe thật trên cam01 nhưng bị cây/dải phân cách che trong cam06;7272 lộ phần xe qua hàng cây cam09 và bị cây che trên cam05. MINH xác nhận mức che trước khi áp dụng.|

Tất cả thao tác trên chưa áp dụng. Duyệt cả3nhóm sẽ dự kiến còn51hộp, nếu không
có thay đổi ngoài bảng. Giữ snapshot đầu vào làm mốc. Xuất bảnT thực tế sau
thao tác/readback và ghi thay đổi vào nhật ký tác giả; không ghi lượtT thành
auditK1/K2 của VAN/VU.

## Những ca giữ nguyên hoặc chuyển K1 xem tiếp

| ID | Kết luận hiện tại |
| --- | --- |
|7187|Giữ hình học/occluded1. Fit nền có slope lớn sau refit, không dùng để chốt E2; không hạ/nâng z theo ring percentile.|
|7197,7201|Giữ đáy. Fit cho gap0,278/0,272m, dưới ngưỡng0,30m;7201 chỉ đề nghị đổioccluded.|
|7223|Giữ yaw4,6181:camera nhìn rõ đầu xe đỏ, hướng hiện tại phù hợp dù trước cóR_REVERSE.|
|7234|Giữ tâm/occluded1;54điểm một phía do bị xe gần che, chưa xác minhE7.|
|7445|Giữ Bus10,2m theo VAN đã duyệt. CờE7 từ điểm tập trung mặt đuôi; không dịch tâm theo centroid mặt nhìn thấy. Chiều dài đã chốt giữ nhưng chưa đo toàn thân.|
|7243|Giữ hình học/occluded1, chuyển K1 ràW1,1175m/H1,3396m trên người áo phản quang. Fit đáy gap0,2967m sát ngưỡng; không tự hạz hoặc thuW theo chuẩn khi chân bịSUV che.|
|7446|Giữ nhãn Pedestrian, cần K1 xác định chân/nền vỉa hè; fit rộng có thể lẫn mặt đường thấp hơn và cho lệch≈0,304m. Không tự nângz trên fit rộng.|
|7449|Giữ Pedestrian áo xanh/occluded1. Cụm đồng thời2camera hỗ trợ vật;fit nền gap0,014m.|
|7447|Giữ Cyclist gồm người+xe;cam03/cam01/cam07 đúng vật,53điểm,tâm30,633m.|
|7250|Giữ tâm/occluded1. Fit nền cho gap0,111m, không xác minhE2.|
|7450|Giữ Car trắng tâm48,865m. Fit nền quá ítô và slope lớn, loại phép fit; không sửaz theo đó. Theo mặt đuôi, chiều dài4,4m còn ước lượng.|
|7280|Giữ Car tạm;camera trước chưa đủ cửa sổ/thân hông để phân biệt van chở người/hàng. Không đổiTruck chỉ để hết cờW2,494m. Chờ người xác nhận lớp hoặc bằng chứng hông.|
|7244|Pedestrian13điểm ở35,47m,cam09/cam05 bị lan can che; chưa nhận diện rõ người so với trụ. Giữ phân xử, chưa đề nghị xóa cùng6ca rõ hơn.|
|7245|Car có272điểm và tương ứng ảnh lẫnSUV trước/tường sau; cần xác định tia/độ sâu giữa xe và hàng rào trước khi giữ/xóa. Không biến ảnh chiếu vào tường từ một camera thành kết luận hộp ma.|
|7279|Car66điểm trong vùng cây phía sau; chưa thấy đủ thânxe, giữ LOW_VISIBILITY chờ định danh. Không áp dụng quyết định của6ca khác lên ca này.|
|7255|Hộp trong vùng taxi phía trước, cần K1 xác định xe xa bị taxi gần che hoặc sai tương ứng; không kết luận trùng chỉ vì hai hộp chiếu lên cùng xe trên ảnh.|

## Quét vật thiếu

Đã xem vùng ngoài hộp ở cả6montage. Các vật đã thêm7445/7446/7447/7449/7450
được kiểm lại để không thêm trùng. Xe máy dựng không người s02f23 không gán
Cyclist. Chưa có số đo/định danh đủ để tạo hộp mới trong lượt này.

Ứng viên cần tiếp tục đo khi K1: nhóm người/xe máy trái cam08 s02f23; xe tải nhỏ
phía trước s03f06 và xe xa/che khuất s05f32. Cần kiểm tâm≤50m và đúng vật/cụm
điểm trước khi ghi E5. Đây chưa phải danh sách lỗi đã xác minh, không tuyên bố
6frame không còn vật thiếu.

## Trạng thái phối hợp

Đã nhận VU T L2 tạibf0c904 (65hộp) và VAN T L3 tại8f6e926 (93hộp), tích hợp
trênmain. VU có thể nhận K1L3 sau khi tabVAN kết thúc task44; MINH sẽ nhận
K1L2 sau khi xong T L1. VAN chờ `r2_L1_T.csv` cuối; không mở Save task43 khi
MINH còn chờ duyệt/ap dụng. LượtT L1 hiện: **reviewed_pending_MINH_decisions**.
