> MINH đã duyệt và đã áp dụng các đề nghị A1-A4, B1 và C3/C5 trong chat. Kết quả đọc lại: L1=57,L2=65,L3=93, tổng215 hộp. Bảng dưới giữ làm lịch sử căn cứ, không còn là yêu cầu duyệt các nhóm này. Xem round1-approved-result.json và round1-approved-changes.csv để lấy ID mới; nguồn vòng2 là các bản POST_REVIEW trong round2-baselines.json.

# Rà bổ sung vòng 1 để MINH duyệt - 11/12/2026

## Trạng thái và phạm vi

Đã tích hợp nhánh VAN đến `40a19e0`: K2 L1 có **54 hộp**, xóa 7189, 7216,
7231, 7241 theo quyết định được chuyển lại ở chat VAN. Giữ đủ 8 sự kiện L2 và
12 sự kiện L1 trong audit riêng VAN; 20 sự kiện thao tác này chưa có mã lỗi đã xác minh; VAN đã thêm3 dòng E5 có mã ở bước bổ sung sau đó.
VAN đã bổ sung Bus7445, Pedestrian7446 và Cyclist7447; chốt giữ Bus L10,2m.
K2 L2 có62 hộp; VU đến `df5c952` đã duyệt xóaL3#7313 và chốt Truck7374 dài7m, còn93 hộp.
Tổng bản K2 hiện có: **209 hộp/18 frame**. Ba nhãn mới và việc xóa7313 đã có quyết định riêng, không xin duyệt trùng.

Lượt này là AI hỗ trợ MINH: đọc các snapshot, soi23 ca ưu tiên và3 hộp mới của VAN trên 2-3 camera
mỗi ca và các lát cắt BEV/dọc/ngang, đếm điểm trong hộp, kiểm nền cục bộ và dò
LiDAR chiếu vào vùng ảnh của các vật nghi thiếu. Không dùng Gold, không thay
vai xác nhận độc lập của VAN/VU. Ban đầu chỉ đọc. Sau đó MINH yêu cầu sửa luôn lệch tâm7374; đã sửa đúng x/y, đọc lại xác nhận93 hộp và mọi trường khác giữ nguyên. Các đề nghị còn lại chưa áp dụng.
Đây là rà các ca tồn, chưa phải kiểm đầy đủ mọi hộp và mọi vật trên 18 frame.

Ảnh riêng trên máy MINH: `local/deep-review-r1/duyet.html`. Không push ảnh VF,
ảnh BEV hoặc điểm LiDAR riêng lẻ lên kho public. Ảnh chiếu dùng hộp upright/yaw;
roll/pitch của các bản đang rà bằng 0. Điểm vàng trên hộp là đầu +X của cuboid,
không phải bằng chứng đầu xe nếu chưa xem hình xe.

## Đã sửa bổ sung sau khi MINH yêu cầu

Truck L3#7374: giữ L7m theo VU, dịch tâm từ(-0,2400;14,7000) sang
(-0,2482419745;11,2500098450), tương đương+3,45m theo trục đầu hộp.
Lý do: rút13,9→7m mà giữ tâm làm hộp không chứa điểm cabin; dịch tâm bảo toàn
mặt trước cũ đưa số điểm trong hộp từ **0 lên 2.910**. Không suy diễn rằng chiều
dài phần đuôi đã được đo. API readback xác nhận chỉ2 trường x/y thay đổi,
giữ93 hộp; z/L/W/H/yaw/occluded và92 hộp còn lại không đổi.

Bản hiện tại: `snapshots/r1_L3_POST_REVIEW.csv`. Bản K2 của VU được giữ nguyên;
đây là sửa bổ sung MINH sau K2, không phải lượt kiểm VU mới. Audit riêng tại
`round1-post-review-audit.csv`, không chèn vào audit VU hoặc tính như lỗi trong
bản K1. Bằng chứng lưu tại `L3-post-review-provenance.json` và ảnh riêng trước/sau.

## A. Đề nghị MINH duyệt hành động còn lại

| Mã | Phần / frame / ID nguồn | Đề nghị | Căn cứ và giới hạn |
| --- | --- | --- | --- |
| A1 | L1 s04f52 #7241 | Khôi phục một Car bị xóa; tiếp tục căn hình học, đặt occluded=1 | Có 223 điểm trong hình học cũ; cam03/cam01/cam07 cho thấy xe và che khuất giữa các xe. Không có hộp còn lại chồng BEV; hộp gần nhất cách 8,26 m. Hộp cũ cao so với nền, nên khôi phục chưa đồng nghĩa đạt. |
| A2 | L2 s01f44 #4729, local cũ7391 | Khôi phục Car, giữ occluded=1; chưa tự dời tâm | 51 điểm; cam03/cam01 có xe trắng trong luồng xe, phần nhìn thấy tập trung phía đuôi. Hộp gần nhất cách 3,39 m, BEV-IoU=0. Cờ E7 không chứng minh xe không tồn tại; còn cần căn đủ thân trong vùng bị che. |
| A3 | L2 s05f19 #4836, local cũ7443 | Khôi phục Car và đặt occluded=1 | Cam09/cam08 thấy rõ xe trắng sau hàng cây; 236 điểm, bán kính tâm 22,38 m. Không nên xóa vật thật chỉ vì cờ E2. Giữ kích thước/tâm làm điểm xuất phát, chưa tự dịch z theo percentile nền. |
| A4 | L2 s05f19 #4837, local cũ7444 | Khôi phục Truck; dùng bản nháp sửa bề ngang để rà tiếp | Xe tải xanh thật trên cam09/cam08/cam05, 231 điểm, bán kính tâm cũ47,20 m. W cũ3,997m quá rộng. Nháp W=2,80m, dịch tâm ngang theo trục v +0,34m: x≈-4,3494,y≈46,9763; giữ z/L/H/yaw. Dải v phân vị2-98% của183 điểm thân trước là -0,919..1,601m; đây chỉ là phần quan sát được, chiều dài11,97m vẫn cần kiểm. Chưa áp dụng nháp. |
| B1 | L1 #7187, #7234, #7243, #7250 | Đặt occluded từ0 thành1; giữ các trường hình học | #7187 xe sau hàng cây; #7234 xe bị xe phía trước che; #7243 người thật mặc áo phản quang bị SUV che phần thân dưới; #7250 xe sau cây/hàng rào. Mỗi ca có ảnh riêng để MINH xác nhận mức che theo R-NAC-01. |
| C1 - đã xong | L1 s01f15 | VAN đã thêm Bus7445,355 điểm, tâm28,916m; giữ L10,2m theo40a19e0 | Đã soi lại hình chiếu và lát cắt, đúng Bus. Phần đầu bị che nên xác nhận giữ chiều dài không phải phép đo toàn thân mới. Không thêm trùng. |
| C2 - đã xong | L1 s02f23 | VAN đã thêm Pedestrian7446 tại tâm18,199m,109 điểm | Soi cam01/cam07 thấy hộp trên người mặc đen. ROI cam01 ban đầu lẫn tiền cảnh12m; không dùng cụm100 điểm gần làm tâm người và không thêm hộp thứ hai. |
| C3 | L1 s02f23, người áo xanh ở trạm chờ | Xem lại quyết định không gán; chỉ bổ sung Pedestrian sau khi xác định đúng lớp điểm | Ảnh có người cạnh bảng trạm; ROI có57 điểm trong18,7-19,3m nhưng có thể lẫn bảng/trụ ở tiền cảnh. Chưa coi trung vịxyz≈(-7,569;-17,279;-0,805) là vị trí người đã xác minh. |
| C4 - đã xong | L1 s04f52 | VAN đã thêm Cyclist7447 tại tâm30,633m,53 điểm | Soi cam03/cam01/cam07 thấy hộp bao người và xe; không thêm trùng. |
| C5 | L1 s05f32, Car trắng phía trước chưa có ID | Bổ sung Car nếu tâm sau căn vẫn≤50m | Cam03 thấy xe trắng; 36 điểm trong46-49m, trung vịxyz≈(-6,561;-46,299;-1,163). Đó là mặt đuôi, không phải tâm hộp. Tâm dự kiến sát49m, cần căn và kiểm lại điều kiện≤50m trước khi lưu. |

C1/C2/C4 đã được VAN xử lý trong khi lượt rà này đang chạy; chỉ C3/C5 còn là đề nghị E5 cần MINH xem lại.

Khôi phục sẽ tạo ID CVAT mới; không tái dùng ID đã xóa. Cần giữ ánh xạ nguồn →
ID mới. Mỗi đề nghị trên là một quyết định cần duyệt, chưa phải lỗi đã ghi vào
audit hoặc nhãn đã sửa. Không hiểu tọa độ trung vị điểm là tâm cuboid mới.

## B. Kết quả soi lại23 ca ưu tiên

| Phần / ID | Kết luận sau đối chiếu |
| --- | --- |
| L1 #7187 | Xe thật, nên bật occluded. Không chốt lỗi đáy: fit nền ít điểm, nhạy với mặt đường/vỉa hè; không lấy ring-q05 làm mặt đất thật. |
| L1 #7189 (đã xóa) | Hộp cũ đáy -0,559m trong khi nền quanh -1,55m; ảnh bị xe phía trước che và có xe phía xa. Chưa đủ căn cứ khôi phục nguyên hình học hoặc gọi đó là hộp ma; giữ ca tái xác định tương ứng vật. |
| L1 #7197 | Giữ hình học. Fit nền92 ô0,5m có76 ô đồng thuận, sai số trung vị0,012m; chênh đáy0,278m<0,30m. Chưa có căn cứ hạ z. |
| L1 #7201 | Giữ hình học. Fit nền30 ô có27 ô đồng thuận, sai số0,010m; chênh đáy0,272m<0,30m. Xe phía xa bị che; cần xem occluded nếu tiếp tục sửa. |
| L1 #7216 (đã xóa) | Giữ quyết định xóa: vùng chiếu nằm trên cây, không nhận diện được người lái/xe; không đủ căn cứ lớp Cyclist. Đây là kết luận về thiếu bằng chứng gán nhãn, không chứng minh vật hoàn toàn không tồn tại sau cây. |
| L1 #7223 | Giữ yaw4,618rad: cam09 thấy đầu xe đỏ quay về phía cảm biến; hướng hiện tại phù hợp. Không xoay theo R_REVERSE. |
| L1 #7231 (đã xóa) | Giữ quyết định xóa: vùng chiếu trên cây/trụ, không nhận diện được thân Car; điểm vượt hộp theo chiều đứng. |
| L1 #7234 | Giữ tâm, đề nghị bật occluded.54 điểm chỉ dồn một đầu có thể do xe phía trước che, không đủ chứng minh lệch tâm. |
| L1 #7241 (đã xóa) | Có xe thật, đề nghị A1. Không khôi phục rồi tự coi hình học cũ đúng. |
| L1 #7243 | Người thật, đề nghị bật occluded. Fit nền cho chênh0,297m, sát ngưỡng; chưa xác minh E2. W1,12m/H1,34m cần căn tiếp, không ép vào kích thước chuẩn khi phần dưới bị che. |
| L1 #7250 | Xe thật sau cây/rào, đề nghị occluded. Fit nền13 ô cho chênh đáy0,111m, không xác minh E2. |
| L1 #7280 | Xe van cao nhìn rõ phía trước. Chưa thấy đủ cửa sổ/thân hông để phân biệt van chở người và van chở hàng. Không đổi Car→Truck chỉ để hết cờ W2,49m. |
| L2 #4729 (đã xóa) | Đề nghị khôi phục, giữ occluded; cần căn đủ xe sau che khuất. |
| L2 #4778 (đã xóa) | Camera chủ yếu thấy hàng cây phía trước Bus; không nhận diện rõ Car tương ứng. Chưa đề nghị khôi phục. Không tự ghi E6 chỉ dựa53 điểm hoặc cờ E2. |
| L2 #4798 (đã xóa) |48 điểm tập trung một mặt, camera bị xe tải và lan can che. Chưa đủ định danh Car riêng; giữ phân xử, không tự khôi phục hoặc khẳng định là hộp ma. |
| L2 #4824 (đã xóa) |10 điểm, ảnh có nhiều xe chồng theo chiều nhìn; hộp cũ đáy cao hơn đường khoảng0,5m. Chưa đủ căn cứ chọn vật/căn z. Giữ ca tái xác định, chưa đề nghị khôi phục nguyên hộp. |
| L2 #4836 (đã xóa) | Xe trắng thật sau cây, đề nghị khôi phục và occluded. |
| L2 #4837 (đã xóa) | Truck thật, đề nghị khôi phục và thử bản nháp bề ngang. Không gọi việc xóa là đã sửa lỗi kích thước. |
| L3 #7291, nguồn2013981742 | Giữ occluded1. Vòng điểm cho nền≈-0,80m nhưng có thân xe/điểm tới-1,8m; chỉ có1 ô nền đủ mẫu sau lọc. Không có mặt đường đáng tin cậy để dịch z theo E2. |
| L3 #7313, nguồn2013981764 | VU đã duyệt xóa tại40ef8d3 sau xem camera/BEV/Side; task hiện không còn hộp. Rà bổ sung đồng thuận thiếu căn cứ định danhCar; không xin xóa lần nữa. |
| L3 #7353, nguồn2013981805 | Giữ yaw4,75rad. Xe phía trước lộ rõ đuôi, hướng -y phù hợp; R_REVERSE là cờ chưa được camera xác nhận. |
| L3 #7357, nguồn2013981809 | Giữ tâm/occluded1. Xe thật bị rào và xe khác che; fit nền35 ô/30 đồng thuận cho đáy thấp hơn0,131m, trong ngưỡng0,30m. Điểm một mặt không đủ kết luận E7. |
| L3 #7374, nguồn2013981826 | VU đã chốt L7m tại df5c952. Rà bổ sung phát hiện hộp giữ tâm cũ không chứa điểm; MINH đã yêu cầu sửa tâm bảo toàn mặt trước,0→2.910 điểm. Chưa đo được đuôi, không ký đạt toàn hình học. |

## C. Ca không bổ sung và ca chưa đủ để chốt

- Van xanh phía trước s05f32: 27 điểm trong ROI ở66,09-66,37m; ngoài50m,
  không phải đối tượng cần thêm trong phạm vi bài.
- Truck xanh sau hàng cây s05f32: ảnh nhận diện được Truck nhưng tia ROI lẫn
  cây/rào tiền cảnh khoảng7m,11m và nhóm xa27-31m. Chưa tách sạch điểm thân xe,
  chưa gán một khoảng cách/tâm chắc chắn; cần phân xử riêng, không tạo hộp đoán.
- Các người/xe máy ở góc trái cam08 s02f23 còn cần đo và đối chiếu tương ứng;
  chưa chứng nhận đã tìm hết E5. Xe máy dựng không người không gán Cyclist.
- Các ca #7189, #4798, #4824, van#7280 và hình học đuôi Truck#7374 vẫn cần bằng chứng tốt hơn; quyết định giữL7m đã có, không hỏi duyệt lại chiều dài. Các ca khác cần người
  xem/coach hỗ trợ nếu không thu được bằng chứng tốt hơn. Không tự bổ sung
  nguồn lỗi hoặc mã lỗi vào ACTION_LOG_ONLY khi chưa xác minh.

## D. Giới hạn phép đo và bước sau duyệt

Fit nền là phép chẩn đoán từ ô0,5m quanh hộp, RANSAC với sai số0,10m rồi
least-squares; không phải Gold. Nó có thể nhầm vỉa hè/đường dốc hoặc suy diễn
nền dưới vật bị che. Với chênh sát0,30m hoặc ít ô, giữ ca mở. Các phân vị điểm
trong ROI ảnh có thể lẫn tiền cảnh/hậu cảnh; báo cáo đã tách dải bán kính khi
nêu số điểm cụ thể. Phân vị không đại diện toàn bộ kích thước vật.

Với các đề nghị còn lại, sau khi MINH duyệt: sao lưu trạng thái CVAT hiện tại, áp dụng đúng nhóm được
duyệt, đọc lại API, xuất bản rà bổ sung riêng với ID map/changelog. Giữ nguyên
các snapshot K2 và bản báo cáo đã nộp trước để truy vết. Chỉ cập nhật hồ sơ cuối
sau khi nhóm thống nhất bản nhãn mới; chưa bắt đầu vòng2 hoặc ký Release.
