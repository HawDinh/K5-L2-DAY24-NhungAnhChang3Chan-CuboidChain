> Cập nhật 11/12/2026: bộ nhãn hiện tại sau phiếu Minh duyệt là203hộp (48/65/90). Bản dưới giữ bằng chứng cá nhân ở các mốc trước; số205/92 và trạng thái chờ ở các đoạn lịch sử không thay trạng thái hiện tại. Gold không có theo coach quaMinh. Xem ../../completion-status.md và ../../qc5-current-input-manifest.json. Chưa phải chữ ký nghiệm thu cá nhân.

# Báo cáo cá nhân Văn - bản cục bộ để Minh duyệt

Ngày 11/12/2026. Trần Anh Văn, 2A202603058, nhóm NhungAnhChang3Chan, Level L2.
Bản nguồn đọc từ main `78af89757889b6a800fcd620a6f7c7c4d41ad564`.
Không công bố, không gửi coach, không nộp LMS. Đây là bản tổng hợp bằng chứng,
chưa phải chữ ký nghiệm thu hoặc tự xác nhận đã hoàn tất toàn bộ Lab24.

## 1. Nguồn số liệu hiện hành

Theo `ket-qua/qc5-input-manifest.json`, bộ chuẩn bị QC được chốt ở commit nguồn
`7c39eb6287493cdb432dd4d4089ff123c789b027`. Dùng ba bản `r2_L*_POST_REVIEW.csv`,
không dùng snapshot K2 hay PRE_QC_CONFIRM lịch sử thay thế đầu vào hiện hành.
Đã tự kiểm SHA256 chuẩn hóa LF của cả ba tệp và đếm lại:

| Phần | Hộp | Frame | Nguồn chuẩn bị QC |
| --- | ---: | ---: | --- |
| L1 | 48 | 6 | r2_L1_POST_REVIEW.csv |
| L2 | 65 | 6 | r2_L2_POST_REVIEW.csv |
| L3 | 92 | 6 | r2_L3_POST_REVIEW.csv |
| Tổng | 205 | 18 | Chưa phải 205 hộp QC đạt |

L3 theo frame: s01f27=20, s02f07=28, s02f42=9, s03f24=8, s04f10=16,
s05f01=11. L3 gồm 65 Car, 17 Pedestrian, 4 Cyclist, 4 Bus và 2 Truck.

Sau xác nhận trước QC của Văn `a6910c3`, Minh đã duyệt sửa bổ sung #7392
L=0,8 m/occluded=1 và #7243 L=0,6 m/W=0,7 m. Hồ sơ mới `post-review-state.json`
ghi rõ các sửa này thuộc Minh, không phải Văn xác nhận hình học mới. Hai cờ E3
hết sau sửa, còn 13 cờ script ứng viên (L1=8,L2=2,L3=3). Không đếm thành lỗi QC.

## 2. Vai trò và đầu ra của Văn

| Vòng/lượt | Phần | Đầu ra đã có | Vai người khác giữ nguyên |
| --- | --- | --- | --- |
| 1/T | L3 | r1_L3_T.csv, 94 hộp, export-manifest.json | Minh K1, Vũ K2 |
| 1/K1 | L2 | r1_L2_K1.csv, 62 hộp, b423110 | Vũ T, Minh K2 |
| 1/K2 | L1 | r1_L1_K2.csv, 54 hộp, 40a19e0 | Minh T, Vũ K1 |
| 2/T | L3 | r2_L3_T.csv, 93 hộp, 8f6e926 | Vũ K1, Minh K2 |
| 2/K1 | L1 | r2_L1_K1.csv, 47 hộp, 0351518 | Minh T, Vũ K2 |
| 2/K2 | L2 | r2_L2_K2.csv, 65 hộp, dc27414 | Vũ T, Minh K1 |

Đây là số ở thời điểm từng lượt xuất. L1 sau K2 có 48 hộp, L3 sau K2 có 92 hộp.
Không sửa lịch sử để đồng nhất với số hiện tại hoặc tự làm thêm lượt của người khác.

Các thành viên trực tiếp xem bằng chứng và quyết định giữ, sửa, xóa nhãn; AI hỗ trợ phân tích và thực thi thay đổi đã duyệt.
Văn chốt các ca cụ thể; manifest và nhật ký kỹ thuật giữ phạm vi xác nhận.
Đủ tệp và dùng chung tài khoản không chứng minh mọi hộp được hai người kiểm độc lập.

## 3. Các quyết định Văn thực sự chốt

- K1 L2 vòng 1: xóa nguồn 4729,4778,4798,4824,4836,4837; Minh sau đó chốt như Văn.
  Hai hộp 4830/4831 ngoài 50 m được xử lý theo guideline và lưu nhật ký. Quyết định xóa sáu ca không
  tự trở thành bằng chứng xác minh E2/E3/E7. Snapshot ID local có ánh xạ ID nguồn.
- K2 L1 vòng 1: xóa 7189,7216,7231,7241; giữ 7187,7197,7201,7223,7234,7243,7250,7280.
  Duyệt thêm Bus7445,Pedestrian7446,Cyclist7447; không gán hai nhóm ảnh còn lại.
  Văn xem ảnh và chốt Bus7445 dài 10,2 m, không tuyên bố đã đo được phần đầu khuất.
- T L3 vòng 2: giữ đầu vào POST_REVIEW 93 hộp, xuất server thật; hồ sơ rà được lưu.
  Chưa có xác nhận ca mới độc lập của Văn ở lượt này. Giữ các quyết định bàn giao,
  gồm Truck7374 L=7 m/tâm Minh đã sửa; chiều dài phần khuất không được chứng nhận đạt.
- K1 L1 vòng 2: Văn giữ 7243,7255,7280 và xóa 7244,7245,7279,7446. Các thao tác
  chưa phân loại lỗi nằm ở log riêng, không tự ghi E6. **K2 phát hiện thiếu người ở
  vùng 7446; sau Minh duyệt Vũ khôi phục thành 7454**, số hộp L1 tăng 47 thành 48.
- K2 L2 vòng 2: Văn bật occluded7377, đổi Cyclist7392 thành Pedestrian; giữ
  7385,7386,Truck7395,7451,7452,7453. Audit riêng Văn có E8 nhẹ/7377 và E4 nặng/7392,
  nguồn T, luot=3. Văn không nhận bảy E8 do Minh sửa ở K1 thành lỗi mới của mình.
- Trước QC `a6910c3`: Văn chốt giữ xóa 7244/7245/7279 và giữ hình học7392 tại mốc đó.
  Sau đó Minh sửa hai hộp theo mục 1. Không ghi Văn đã duyệt thay Minh các giá trị mới.

## 4. Điểm yếu, hành động và kết quả có thể kiểm chứng

Luật Văn đóng góp: `R_DUPLICATE`, hai hộp cùng lớp có BEV-IoU ≥0,80 và giao chiều
cao ≥50% hộp thấp hơn. Chạy lại `test_rule_duplicate.py`: **6/6 ca tự tạo đạt**.
Kết quả unit test chỉ kiểm hành vi hình học, không phải precision/recall trên lab.

Audit vòng 2 toàn nhóm có 17 dòng mã lỗi: 14 E8,1 E6,1 E4,1 E5. Trong đó L3
nguồn T của tác giả VAN có 1 E6 và 6 E8. Minh duyệt xóa hộp cây7326 và bật sáu
occluded ở K2 L3, dẫn tới 93/93/92 hộp T/K1/K2. Đó là kết quả có nguồn của Minh,
không phải số tự kiểm của Văn hoặc bằng chứng F1.

Hành động tiếp theo của Văn: đối chiếu người/vật thật với camera trước xóa; ghi
LOW_VISIBILITY khi không thấy toàn thân; kiểm che khuất và đầu/đuôi theo guideline
hiệu lực. Ca 7446/7454 cho thấy việc xóa vật thật có thể gây thêm E5 nặng ở K1.

Mục tiêu lịch sử “6/6 frame có ghi nhận, không sửa chỉ theo cờ script” có log hỗ trợ
ở T L3, nhưng chưa có bằng chứng Văn chốt một chỉ số và mục tiêu khác vòng 1 trước
vòng 2 để tính tỷ lệ cải thiện theo rubric. **Không tạo mục tiêu hồi tố hoặc báo % đạt**.

`script_eval_r1.json`: khớp1/7 lỗi so được,45 cờ,3 E5 ngoài mẫu. Vòng2:
khớp0/16 lỗi so được,28 cờ,1 E5 ngoài mẫu; recall0/16=0%,precision tối thiểu0/28=0%.
Không so hai audit khác phạm vi thành tỷ lệ cải thiện nhãn và không gọi cờ chưa khớp
là cờ sai. Vòng2 chưa có luật bắt trúng để chọn “tốt nhất”. Vòng1 R_REVERSE khớp1/5cờ.

## 5. Phần chưa có dữ liệu và việc Văn cần tự hoàn tất

- Accept/edit/delete/missed và công sửa L3: **chưa đo**, do thiếu r0 CVAT lịch sử,
  phép nối ID và chuẩn đối chiếu vật thiếu. Không lấy dự đoán186/116 ứng viên
  của các cấu hình khác nhau làm r0 hoặc lấy chênh số hộp làm số xóa.
- QC5: hai CSV chỉ có tiêu đề, **0 hộp QC chính thức,0 frame QC chính thức**.
  Cần đủ mẫu ≥60,≥10 mỗi L,≥6 hộp từ frame khó coach chỉ định và các hạn ngạch lớp/
  khoảng cách; seed2026121005 mới là đề xuất. Chưa lập kết quả hoặc quyết định Release.
- Gold/F1/bài học từ Gold: **chờ coach**. Không suy từ script hoặc quyết định giữ hộp.
- CR:3 đề xuất vẫn chờ coach. Guideline_v1 dùng phần v0 hiệu lực. Cần coach chấp nhận
  ngoại lệ bản sao local và thiếu r0 L3 nếu không tìm được bản lịch sử thật.
- Exit ticket: Văn tự làm3câu và coach chấm. **Chưa có bằng chứng đã làm/nộp**;
  Việc làm bài, nộp LMS và kiểm tra hạn nộp do thành viên trực tiếp thực hiện.

Giữ **HOLD**, chờ kết quả QC/Gold và phản hồi coach. Báo cáo/PDF này hoàn thiện phần
có thể tổng hợp từ hồ sơ, không chứng nhận đủ bài hoặc điểm cải thiện cá nhân.
