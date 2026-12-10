# Kế hoạch nhóm lab24 · NhungAnhChang3Chan · L2

Trạng thái ngày 10/12/2026: đã chia vai, chốt 18 frame, SEED và lịch hai vòng; L1
đã có task 43/job 42, nạp 95 pre-label và lưu r0. Chưa kiểm/sửa nhãn bằng người,
chưa có số đo chất lượng hay quyết định nghiệm thu. Đây là phân công theo yêu cầu đề, có thể
đổi người phụ trách trước khi bắt đầu nếu nhóm có thế mạnh khác.

## 1. Kiểm tra tên repo

Theo [SUBMISSION](../SUBMISSION.md#tên-fork-và-cách-nộp), mẫu bắt buộc là
`K5-<Level>-DAY24-TenNhom-CuboidChain`.

- Repo nhóm: [HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain](https://github.com/HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain).
- Đã xác minh trên GitHub: fork Public từ `VinUni-AI20k/K5-L23-Day24-Cuboid-Chain-Student`.
- Nhóm xác nhận Level L2. Tên đúng: **`K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain`**.
- Đã đổi tên GitHub theo mẫu và cập nhật remote local sang URL mới ngày 10/12/2026.
- Bộ setup và phân công nằm trên nhánh `main`; các bạn bắt đầu từ cùng mốc này.

Nếu đã clone bằng tên cũ, mỗi máy cập nhật remote (thư mục clone có thể giữ tên cũ):

```powershell
git remote set-url origin https://github.com/HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain.git
git remote -v
```

Nếu chưa clone, dùng URL mới:

```powershell
git clone https://github.com/HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain.git
cd K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain
```

Theo MINH cung cấp, đã gửi lời mời collaborator cho Vũ và Văn; chưa xác minh hai
bạn chấp nhận. Vũ làm chiều ngày 10/12/2026. Minh bắt đầu lượt T của L1 trước;
lượt K1 L1 vẫn chờ Vũ theo lịch, sau đó Văn kiểm K2. Ghi thời gian thực tế.
Nhóm 3 người cần đúng 18 frame; đề cho phép N=3 khi lớp lẻ, cần coach xác nhận nếu
quy mô nhóm chưa được duyệt.

## 2. Người phụ trách và phạm vi file

Mỗi người vừa làm tác giả một phần 6 frame, vừa kiểm chéo hai phần còn lại. Các
vai phụ dưới đây chia theo đầu ra để ba người làm song song và ít sửa chung file.

| Thành viên | Phần việc độc lập | Các file do người đó tổng hợp |
| --- | --- | --- |
| MINH · Đinh Hữu Minh · 2A202603129 | Tác giả L1; script và tích hợp | `session.md`, hai `schedule*.csv`, `checks.py`, `script_report.md`, hai `audit_log_r*.csv`, các báo cáo script/audit JSON |
| VU · Tạ Xuân Anh Vũ · 2A202603173 | Tác giả L2; guideline và cải thiện | `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`, `member_report_v0.md`, `member_report_v1.md` |
| VAN · Trần Anh Văn · 2A202603058 | Tác giả L3; nghiệm thu và trình bày | `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf`, `gold_report.md`, `present.pdf` |

Đường dẫn trong bảng nằm dưới `ket-qua/`. MINH quản lý `TEAM.md` và bản sao trong
`ket-qua/`. Mỗi tác giả quản lý toàn bộ snapshot L của mình, bao gồm các bản do
K1/K2 xuất trên máy tác giả. Không ghi đè snapshot của một lượt đã chốt.

**Nhật ký cá nhân:** chỉ sửa `ket-qua/thanh-vien/<MA_VAI>/audit_log_r1.csv` và
`audit_log_r2.csv` của mình. Ghi các lỗi mình phát hiện khi làm K1/K2 ở cả hai
phần được giao; `lat` phải là phần đang kiểm, không phải phần mình làm tác giả.
MINH ghép nhật ký của ba người thành hai file gốc, giữ một dòng tiêu đề và toàn bộ
dòng dữ liệu, không tự bỏ dòng trùng nếu chưa đối chiếu round/lat/frame/ID/lượt/mã lỗi.
Các file CSV hiện chỉ có tiêu đề, chưa có bằng chứng thực hành.

Mỗi người lưu ghi chú, đề xuất luật và số đo riêng ở `ket-qua/thanh-vien/<MA_VAI>/`.
Phần có dữ liệu VF, ảnh camera/CVAT/BEV hay thông tin đăng nhập phải để trong
`local/` hoặc ngoài repo theo [RULES](../RULES.md).

## 3. Lịch kiểm chéo ít va chạm

Các ô trong cùng một hàng chạy song song. Task giữ nguyên trên máy tác giả;
người kiểm di chuyển sang máy đó. Không copy task sang máy người kiểm.

| Vòng / lượt | MINH | VU | VAN |
| --- | --- | --- | --- |
| Vòng 1 · T | L1 trên máy MINH | L2 trên máy VU | L3 trên máy VAN |
| Vòng 1 · K1 | L3 trên máy VAN | L1 trên máy MINH | L2 trên máy VU |
| Vòng 1 · K2 | L2 trên máy VU | L3 trên máy VAN | L1 trên máy MINH |
| Vòng 2 · T | L1 trên máy MINH | L2 trên máy VU | L3 trên máy VAN |
| Vòng 2 · K1 | L2 trên máy VU | L3 trên máy VAN | L1 trên máy MINH |
| Vòng 2 · K2 | L3 trên máy VAN | L1 trên máy MINH | L2 trên máy VU |

Mỗi vòng có ba lượt; mỗi lượt một người trên một task. Chỉ bắt đầu lượt kế khi
người trước đã lưu CVAT, xuất snapshot và ghi audit. Vòng 2 phải chạy script trước
khi bàn giao, xử lý cờ hoặc ghi lý do giữ lại. Không thể bỏ kiểm chéo nếu vẫn làm
đúng lab; phần độc lập nhất là chuẩn bị, script, guideline và hồ sơ.

## 4. Các mốc bàn giao

| Mốc | MINH | VU | VAN | Điều kiện để đi tiếp |
| --- | --- | --- | --- | --- |
| T1–T2 · 0–45 phút | Lịch, session, L1 và pre-label | Guideline v0, L2 và pre-label | Chuẩn bị kế hoạch QC, L3 và pre-label | Đủ r0 L1–L3; thống nhất config và guideline |
| T3 · 45–90 phút | Kiểm theo lịch | Kiểm theo lịch | Kiểm theo lịch | T/K1/K2 mỗi L và audit vòng 1 |
| T4–T5 · 90–150 phút | Tích hợp ≥6 luật, chạy đo và báo cáo | Gom ≥3 đề xuất có bằng chứng, guideline v1, báo cáo v0 | Góp một luật, chuẩn bị phiếu QC và khung 5 slide | Chỉ áp dụng đề xuất đã duyệt; mỗi người chốt chỉ số và mục tiêu cải thiện |
| T6 · 150–190 phút | Kiểm theo lịch vòng 2 | Kiểm theo lịch vòng 2 | Kiểm theo lịch vòng 2 | Đổi K1/K2, đủ snapshot, audit và cổng QC |
| T7–T8 · 190–215 phút | Khóa v1, đo script và kiểm hồ sơ | Báo cáo cải thiện v1 | Tổng hợp QC, quyết định và số Gold coach công bố | Cả nhóm cùng kiểm, xác nhận bằng chứng; dùng cùng bộ v1 |
| T9 · 215–240 phút | Soát bộ nộp | Rà kết luận và số liệu | Hoàn thiện present.pdf đủ 5 slide | Mỗi người làm exit ticket và nộp link fork trên LMS |

Sprint script: MINH là người duy nhất sửa bản chính `ket-qua/checks.py`. Mỗi
thành viên góp ít nhất một hàm `rule_*` mới cùng ca kiểm vào thư mục cá nhân;
MINH tích hợp ba luật mới bên cạnh ba luật starter. Chọn luật sau khi đọc audit,
không chốt luật hoặc ngưỡng thiếu căn cứ. Đo trên `_T` và `_K1` của mọi phần việc
bằng `scripts/script_eval.py`; báo tử số/mẫu số của recall/precision và giữ `null`
khi mẫu số bằng 0. Ví dụ tự tạo phải ghi riêng khỏi số đo thực.

VU nhận số liệu từ báo cáo audit của MINH để viết báo cáo điểm yếu. Mỗi người
tự cung cấp một việc đã làm, một điểm yếu có số, một hành động và mục tiêu cải
thiện trước vòng 2. Không điền số giả hoặc xếp hạng người kiểm.

VAN có thể lên bố cục QC/slide ngay từ đầu; chỉ điền kết quả sau khi khóa v1.
QC phải có ≥60 cuboid duy nhất trong 50 m, ≥10 mỗi phần việc, ≥6 ở frame khó
coach chỉ định, ≥1 Truck/Bus và dải >30–50 m nếu có. Chốt trước ≥1 frame mỗi L
để quét E5. Có thể phân người quét theo K2 vòng 2: MINH quét L3, VU quét L1,
VAN quét L2; mỗi người vẫn kiểm trên máy tác giả. Bắt gặp E5 nặng đã xác minh
phải Rework; chưa đủ mẫu thì Hold. Áp dụng đầy đủ luật trong hướng dẫn lab.
Gold chỉ ghi số coach công bố. PDF dùng bảng, biểu đồ, sơ đồ, không dùng ảnh VF.

## 5. Bắt đầu trên mỗi máy

Tại thư mục gốc repo, dùng Python 3.11+ và CVAT 2.x từ 2.83. Lệnh có `-X utf8`
để đọc đúng `requirements.txt` có tiếng Việt trên Windows.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -X utf8 -m pip install -r requirements.txt "cvat-sdk==2.83.0"
.\.venv\Scripts\python.exe -X utf8 check_setup.py
```

SDK 2.83.0 là mốc chuẩn bị theo ví dụ của đề. Server dùng nhánh khác thì thay
bằng SDK cùng major.minor. Máy MINH đã nâng backend/UI lên **CVAT 2.83.0** ngày
10/12/2026. Dùng **http://localhost:8080**; cổng 8090 cũng trỏ tới cùng CVAT.
Đã kiểm UI HTTP 200, API báo 2.83.0 và SDK 2.83.0 xác thực, đọc danh sách task,
metadata và nhãn của một task 3D. Kiểm bằng token chỉ đọc tạm thời và đã thu hồi
sau khi xong; dùng tài khoản CVAT hiện có để đăng nhập giao diện.

Khởi động lại CVAT trên máy MINH nếu cần:

```powershell
& 'C:\VinUni\infrastructure\cvat-2.83.0\start-cvat.ps1'
```

Đường dẫn trên là cấu hình máy MINH. VU và VAN cần kiểm CVAT local trên máy mình.

Kết quả chuẩn bị trên máy hiện tại: đã tạo `.venv` với Python 3.11.7, cài numpy,
matplotlib và cvat-sdk 2.83.0. `check_setup.py` chạy không có tham số đã mở được
các lệnh starter; `pip check` không phát hiện xung đột phụ thuộc. Đã kiểm cấu trúc
dữ liệu VF như bên dưới và kết nối API/SDK có xác thực như trên. Task L1 đã sẵn sàng:
http://localhost:8080/tasks/43/jobs/42. L2/L3 chưa tạo trên máy tác giả.

**Cập nhật dữ liệu coach chỉ định:** gói trên máy MINH nằm ở
`C:\Users\ADMIN\Downloads\Data-VF`, nhưng thư mục gốc dùng cho `--data-vf` là
**`C:\Users\ADMIN\Downloads\Data-VF\Data-VF`** vì có thêm một cấp lồng.
Chọn thư mục chứa trực tiếp `sequence_01` đến `sequence_05`, không chọn thư mục ngoài.
Đã chạy `check_setup.py --data-vf` đạt trên đường dẫn này. Có 300 BIN, không có
BIN rỗng hoặc sai bội số 16 byte; mỗi sequence có 7 thư mục camera và 420 tệp
camera. Đây là kiểm tra cấu trúc, chưa xác nhận nội dung hay việc khớp camera–LiDAR.

Máy MINH đã có cấu hình trong `local/data-vf.ps1` (Git bỏ qua). Nạp biến đường
dẫn cho terminal hiện tại rồi truyền vào các lệnh lab:

```powershell
. .\local\data-vf.ps1
.\.venv\Scripts\python.exe -X utf8 check_setup.py --data-vf "$env:DATA_VF"
```

Máy VU và VAN đặt `$env:DATA_VF` theo thư mục gốc thật trên máy mình. Dùng đúng
gói coach cấp và cùng danh sách frame; không sao chép dữ liệu vào fork Public.

```powershell
.\.venv\Scripts\python.exe -X utf8 check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "$env:DATA_VF"
```

Mật khẩu nhập tương tác trong terminal riêng. Coach cho nhóm tự chọn frame và
SEED theo thông tin nhóm cung cấp. Đã chốt **SEED 20261210**, danh sách chính
[frames.txt](frames.txt), file riêng [L1](frames_L1.txt), [L2](frames_L2.txt),
[L3](frames_L3.txt) và hai lịch [vòng 1](schedule.csv), [vòng 2](schedule_r2.csv).
Mỗi người có 6 frame từ cả 5 sequence; các frame cùng sequence cách nhau ít nhất
10 chỉ số. Xem cách chọn, giới hạn kiểm tra và SHA256 trong [session](session.md).
Không lấy danh sách Day 14 thay cho bộ đã chốt; `local/frames.txt` chỉ là bản sao.
Nếu cần tái tạo lịch, chạy hai lệnh với cùng thứ tự thành viên:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/session.py ket-qua/frames.txt MINH VU VAN --out ket-qua/schedule.csv
.\.venv\Scripts\python.exe -X utf8 scripts/session.py ket-qua/frames.txt MINH VU VAN --round 2 --out ket-qua/schedule_r2.csv
```

SEED và SHA256 đã ghi trong `session.md`; bổ sung task ID, máy chủ task và cấu
hình pre-label khi thực hành. Mỗi người lấy đúng sáu frame theo lịch. Repo Day 14
trên máy MINH đã có `scripts/vf_cvat.py`, `scripts/pp_prelabel.py` và cấu hình
`d14_2A202603129/best_config.json`. L1 đã dùng bản sao [prelabel_config.json](prelabel_config.json)
và lưu r0; xem căn cứ lựa chọn và lưu ý dùng chung cấu hình trong [session](session.md).

## 6. Làm Git để tránh sửa đè

- Mỗi người clone fork nhóm vào máy riêng và dùng danh tính Git của mình.
- Sau khi bộ setup được chủ repo đưa lên main, tạo branch cá nhân từ cùng mốc:
  `lab24/minh`, `lab24/vu`, `lab24/van` bằng `git switch -c <ten-branch>`.
- Chỉ sửa file thuộc phạm vi mình. Đề xuất thay đổi file người khác qua ghi chú
  cá nhân; chủ file tích hợp. Không cùng sửa một CSV trên ba branch.
- Tác giả chỉ commit snapshot của L mình: L1/MINH, L2/VU, L3/VAN; các lượt kiểm
  vẫn được xuất ngay tại máy tác giả. Nhật ký cá nhân do người kiểm tự ghi và commit.
- MINH ghép bài tại các mốc r1, trước r2 và sau r2; mọi người đồng bộ trước mốc
  kế tiếp. Không chờ gom tất cả đến cuối buổi. Khóa cùng bộ v1 cho QC và Gold.

Chỉ chạy kiểm hồ sơ khi đã có bằng chứng tương ứng:

```powershell
.\.venv\Scripts\python.exe -X utf8 -m labkit --checkpoint round-1
.\.venv\Scripts\python.exe -X utf8 -m labkit --checkpoint qc
.\.venv\Scripts\python.exe -X utf8 -m labkit --checkpoint submit
```

`labkit` kiểm hình thức; nhóm và coach phải xác nhận nội dung. Trước mỗi commit,
chỉ add đúng file mình sở hữu và xem `git diff --cached --name-only`. Không đưa
BIN/PCD, ảnh, Gold hoặc thông tin đăng nhập vào fork Public.
