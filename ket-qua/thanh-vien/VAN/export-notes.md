# Ghi chú bản tác giả L3 đã xuất

Người dùng đã cho phép xuất file. Đã xuất annotation từ CVAT, không kèm ảnh/PCD.
Bản bàn giao: `ket-qua/snapshots/r1_L3_T.csv`, 94 cuboid Shape, 6 frame theo thứ tự
20, 30, 9, 8, 16, 11. Dùng ID server thật, không dùng số thứ tự Datumaro hoặc ID
hiển thị thay đổi sau reload. Nguồn và SHA256 ở `export-manifest.json`.

- Giữ nguyên các chỉnh sửa hiện có của người dùng.
- Đối chiếu xuất thực phát hiện lượt trước đã nhận nhầm hộp trên canvas. Đã bỏ
  đúng hộp trùng serverID 2013981733 ở s01f27, giữ hộp người dùng serverID
  2013906345, khôi phục xe trắng phía trước bằng hộp serverID 2014567440.
- Xe tải s05f01 serverID 2013981826: H=3.45 m đã lưu. L=13.9 m còn tạm, chờ K1.
- Xe tải s01f27 serverID 2013981746 đang có roll/pitch khác 0 (khoảng 0.03 rad
  ở roll trong bản Datumaro). Giữ nguyên chỉnh sửa hiện có để người kiểm xác nhận.
  CSV giữ thêm rx/ry để không giấu độ nghiêng. Cần dựng thẳng trước bản cuối theo
  quy ước script export_snapshot.py.
- Datumaro làm tròn hình học tới 0.01; đây là CSV chuyển đổi từ bản xuất thực,
  không phải lịch sử r0. Không tạo r0 giả hoặc bản K1/K2 chưa diễn ra.

Bản này dành cho kiểm chéo tác giả, không phải nhãn K2/v1 đã nghiệm thu. Hai CSV
QC chính thức vẫn chưa có dòng kiểm vì chưa có bộ cuối của cả nhóm.

Kiểm starter trên bản CSV thực báo 1 cờ E2: s01f27, serverID 2013981742. Để K1 kiểm lại đáy và mặt đường, chưa tự kết luận là lỗi thật. Xem flags_author_L3.csv.
