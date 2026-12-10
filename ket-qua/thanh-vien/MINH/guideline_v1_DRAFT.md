# Guideline v1 NHAP - CHUA DUYET

Khong ap dung nhu guideline chinh thuc. Can nhom/coach duyet cac CR-MINH-01..03 trong cr_form_DRAFT.csv.

Du kien bo sung: camera xac nhan huong khi khac lan; kiem nen cuc bo khi duong doc; giu phan xu voi ho tro diem khong du do che khuat. Khong doi nguong hinh hoc hoac tu thu ngan Truck 13.9m.

---

Ban v0 lam co so (giu nguyen truoc khi CR duoc duyet):

# Guideline v0 · NhungAnhChang3Chan (NAC) · Day 24

- **Phạm vi & định dạng:** Gán cuboid 3D chế độ **Shape** (không Track/Tag), thẳng đứng (`rx = ry = 0`), tâm hộp trong bán kính ngang `≤ 50 m` (`√(x² + y²) ≤ 50 m`).
- **5 lớp cố định:** `Car`, `Truck`, `Bus`, `Pedestrian`, `Cyclist` (không thêm, không đổi tên).

## 1. Quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Tiêu chí áp dụng & ngưỡng đo được |
| --- | --- | --- |
| **[R-NAC-01]** | Che khuất (`occluded`) | **Điều kiện vẽ:** chỉ gán cuboid khi phần nhìn thấy đạt `≥ 15–20%` thể tích vật (hoặc `≥ 5` điểm LiDAR kèm camera nhận diện rõ). **Điều kiện bật thuộc tính:** vật bị che khuất `≥ 15%` so với toàn thân đặt `occluded = 1`; bị che `< 15%` đặt `occluded = 0`. Ca `LOW_VISIBILITY` thiếu căn cứ giữ ghi chú chờ phân xử. |
| **[R-NAC-02]** | Vật thưa điểm | Cuboid chuẩn cần `≥ 5` điểm LiDAR bên trong hộp. Hộp `< 5` điểm chỉ giữ lại khi đối chiếu ảnh camera xác nhận đúng vật thật nằm trong `≤ 50 m` và đủ căn cứ kích thước; ngược lại xóa hộp ma (`E6`). |
| **[R-NAC-03]** | Hướng đầu xe | Căn vạch đỏ ngắn (`+X`) theo chiều di chuyển; nếu vật đứng yên, hướng về đầu xe / hướng mặt (soi camera phân biệt đèn hậu và đầu xe). Đạt khi độ lệch yaw `≤ 30°`; lệch `30°–90°` là `E1` (`chinh`), lệch `> 90°` là `E1` ngược đầu (`nang`). |
| **[R-NAC-04]** | Đáy, tâm & kích thước | Căn đáy trên view Side/Front chạm mặt đường: `|z_đáy − z_đất| ≤ 0,30 m` (vượt ngưỡng là `E2`). Tâm hộp không lệch quá `0,30 m` so với cụm điểm (`E7`). Kích thước `(l, w, h)` nằm trong khoảng Bảng 4.3 `± 15%` theo từng lớp (`E3`). |
| **[R-NAC-05]** | Ranh giới 5 lớp | **Car:** xe con, sedan, SUV, minivan, van chở người. **Truck:** **bán tải**, van chở hàng, xe tải, đầu kéo, xe công trình; **rơ-moóc vẽ cuboid riêng** tách khỏi đầu kéo. **Bus:** xe buýt/xe khách (`l ∈ [10,0; 18,5] m`). **Cyclist:** xe đạp/xe máy/xe ba bánh **có người lái** (1 hộp gồm cả người + xe; xe dựng không người không vẽ). **Pedestrian:** người đi bộ hoặc **người dắt xe**. |
| **[R-NAC-06]** | Chống hộp trùng & hộp ma | Mỗi vật chỉ có **1 cuboid duy nhất**. Không để 2 hộp cùng lớp chồng lấn bất thường (`BEV-IoU ≥ 0,80` và giao chiều cao `≥ 50%`), không vẽ hộp lên bụi cây, hàng rào, mặt đất hoặc cột (`E6`). |

## 2. Bảng mã lỗi đã chốt (`E1–E8`)

| Mã | Tên lỗi | Tiêu chí nhận ra | Mức mặc định |
| --- | --- | --- | --- |
| **E1** | Sai hướng | Yaw lệch `> 90°` = ngược đầu (`nang`); lệch `30°–90°` = lệch hướng (`chinh`). | `nang` / `chinh` |
| **E2** | Sai đáy `z` | Đáy hộp lơ lửng hoặc chìm quá `0,30 m` so với mặt đường trên view Side. | `chinh` |
| **E3** | Sai kích thước | `l`, `w`, hoặc `h` lệch `> 15%` so với vật thật hoặc ngoài Bảng 4.3 `± 15%`. | `chinh` |
| **E4** | Sai lớp | Nhầm `Pedestrian ↔ Cyclist` (`nang`); nhầm `Car/Truck/Bus` (`chinh`). | `nang` / `chinh` |
| **E5** | Thiếu vật | Vật đủ điều kiện gán trong `50 m` không có hộp: `≤ 30 m` (`nang`), `> 30–50 m` (`chinh`). | `nang` / `chinh` |
| **E6** | Hộp ma / trùng | Hộp `< 5` điểm không có vật thật, trùng đất/cây/tường, hoặc hai hộp trùng cùng vật. | `chinh` |
| **E7** | Lệch tâm | Tâm hộp lệch cụm điểm `> 0,30 m` (so Gold: `BEV-IoU ∈ [0,50; 0,70)`). | `chinh` |
| **E8** | Sai `occluded` | Bật/tắt `occluded` sai so với ngưỡng che khuất `15–20%`. | `nhe` |

> **Quy tắc thay đổi:** Mọi đề xuất sửa quy tắc ở vòng sau phải ghi bằng chứng vào `cr_form.csv` và chỉ áp dụng sau khi được duyệt trong `guideline_v1.md`.
