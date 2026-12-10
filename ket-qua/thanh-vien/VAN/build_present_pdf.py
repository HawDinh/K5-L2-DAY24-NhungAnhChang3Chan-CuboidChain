"""Build the required five-page PDF from public text and verified counts only.

No VF image, BEV, CVAT screenshot, raw point cloud or Gold is embedded.
Run with a Python environment containing reportlab, from any directory.
"""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "ket-qua" / "present.pdf"
FONT_DIR = Path("/System/Library/Fonts/Supplemental")
for name, file in [("VArial", "Arial.ttf"), ("VArialB", "Arial Bold.ttf"),
                   ("VArialI", "Arial Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))
pdfmetrics.registerFontFamily("VArial", normal="VArial", bold="VArialB", italic="VArialI")

W, H = 960, 540
NAVY = colors.HexColor("#17324D")
TEAL = colors.HexColor("#008D9A")
GRAY = colors.HexColor("#526477")
PALE = colors.HexColor("#EDF3F7")
ORANGE = colors.HexColor("#B65D12")
RED = colors.HexColor("#B42318")


def text(c, x, y, value, size=18, color=NAVY, bold=False):
    c.setFillColor(color)
    c.setFont("VArialB" if bold else "VArial", size)
    c.drawString(x, y, value)


def paragraph(c, x, top, value, width, size=18, color=NAVY):
    style = ParagraphStyle("body", fontName="VArial", fontSize=size,
                           leading=size * 1.35, textColor=color)
    p = Paragraph(value, style)
    _, height = p.wrap(width, H)
    p.drawOn(c, x, top - height)
    return height


def page(c, title, number, subtitle):
    c.setFillColor(colors.white)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    text(c, 48, 506, "LAB24  NHUNG ANH CHÀNG 3 CHÂN", 11, GRAY)
    text(c, 48, 458, title, 31, bold=True)
    paragraph(c, 48, 434, subtitle, 864, 17, GRAY)
    text(c, 48, 20, "VAN  Trần Anh Văn  2A202603058  10/12/2026", 10, GRAY)
    text(c, 890, 20, f"{number}/5", 10, GRAY)


def source(c, value, warning=None):
    if warning:
        paragraph(c, 48, 76, "[" + warning + "]", 864, 10, RED)
    paragraph(c, 48, 48, "Nguồn: " + value, 824, 10, GRAY)


def line(c, x1, y1, x2, y2, color=PALE):
    c.setStrokeColor(color)
    c.setLineWidth(1)
    c.line(x1, y1, x2, y2)


def node(c, x, y, label, role):
    c.setFillColor(PALE)
    c.rect(x, y, 170, 62, fill=1, stroke=0)
    text(c, x + 16, y + 34, label, 20, bold=True)
    text(c, x + 16, y + 12, role, 13, GRAY)


def arrow(c, x, y):
    line(c, x, y, x + 56, y, TEAL)
    path = c.beginPath()
    path.moveTo(x + 56, y)
    path.lineTo(x + 47, y + 5)
    path.lineTo(x + 47, y - 5)
    path.close()
    c.setFillColor(TEAL)
    c.drawPath(path, fill=1, stroke=0)


def build():
    c = canvas.Canvas(str(OUT), pagesize=(W, H))
    c.setTitle("Lab24 - Phần Văn L3 - Bản chuẩn bị, chờ kiểm chéo và Gold")
    c.setAuthor("Trần Anh Văn, có AI hỗ trợ chuẩn bị")

    page(c, "L3 có 94 hộp trên 6 frame", 1,
         "Bản chuẩn bị bàn giao tác giả. Đã lưu CVAT, chưa khóa nhãn cuối của nhóm")
    counts = [20, 30, 9, 8, 16, 11]
    names = ["s01f27", "s02f07", "s02f42", "s03f24", "s04f10", "s05f01"]
    text(c, 48, 377, "Số cuboid Shape sau tự kiểm", 18, bold=True)
    base, unit = 165, 5
    for i, (count, name) in enumerate(zip(counts, names)):
        x = 62 + i * 88
        c.setFillColor(TEAL)
        c.rect(x, base, 50, count * unit, fill=1, stroke=0)
        text(c, x + 12, base + count * unit + 10, str(count), 18, bold=True)
        text(c, x - 2, base - 22, name, 12, GRAY)
    text(c, 650, 350, "94", 58, TEAL, True)
    paragraph(c, 650, 329, "hộp đang có trên CVAT<br/>Task 2827260, job 4813559", 250, 17)
    paragraph(c, 650, 248, "Đã xuất CSV tác giả với ID server.<br/>Chưa có r0 CVAT và các lượt K1/K2 để tính công sửa.", 250, 16, GRAY)
    source(c, "Số đếm giao diện CVAT sau tự kiểm L3; lịch frame của nhóm",
           "Số hộp không phải số mẫu QC đã đạt. Chưa có số đo tiết kiệm công sửa")
    c.showPage()

    page(c, "L3 đi qua hai người kiểm khác nhau", 2,
         "Giữ tác giả và 6 frame, đổi K1/K2 ở vòng 2 theo lịch đã chốt")
    text(c, 48, 366, "Vòng 1", 19, bold=True)
    node(c, 48, 277, "VAN", "Tác giả L3")
    arrow(c, 230, 309)
    node(c, 300, 277, "MINH", "K1")
    arrow(c, 482, 309)
    node(c, 552, 277, "VU", "K2")
    text(c, 48, 230, "Vòng 2", 19, bold=True)
    node(c, 48, 141, "VAN", "Tác giả L3")
    arrow(c, 230, 173)
    node(c, 300, 141, "VU", "K1")
    arrow(c, 482, 173)
    node(c, 552, 141, "MINH", "K2")
    paragraph(c, 770, 339, "Tự kiểm của tác giả đã phát hiện hộp trùng.<br/><br/>Chưa có bằng chứng hai lượt kiểm độc lập đã hoàn tất.", 142, 16)
    source(c, "Lịch kiểm chéo vòng 1 và vòng 2; nhật ký tự kiểm của VAN",
           "Các mũi tên mô tả lịch, không chứng nhận lượt kiểm đã diễn ra")
    c.showPage()

    page(c, "Tự kiểm đã sửa hộp trùng và mái xe", 3,
         "Giữ hộp gốc ở s01f27, bỏ hộp trùng và sửa phần mái xe tải ở s05f01")
    columns = [48, 410, 608]
    for x, value in zip(columns, ["Chỉ tiêu", "Trước tự kiểm", "Sau tự kiểm"]):
        text(c, x, 365, value, 17, bold=True)
    line(c, 48, 349, 912, 349)
    rows = [("Tổng hộp L3", "97 (mốc cũ)", "94 (bản xuất)"),
            ("Chiều rộng hộp #1 (m)", "2,26", "1,80"),
            ("Chiều cao xe tải s05f01 (m)", "3,15", "3,45"),
            ("So sánh vòng 1 / vòng 2", "Chưa có", "Chưa có")]
    for i, (label, before, after) in enumerate(rows):
        y = 316 - i * 48
        for x, value in zip(columns, [label, before, after]):
            text(c, x, y, value, 17, TEAL if x == 608 and i < 3 else NAVY)
        line(c, 48, y - 15, 912, y - 15)
    paragraph(c, 48, 112, "Cách kiểm: ẩn/hiện từng hộp, đối chiếu Top, Side, Front và camera.", 850, 16)
    source(c, "Thao tác tự kiểm và kích thước hiển thị trong CVAT",
           "Kết quả này không phải mức cải thiện giữa hai vòng và chưa đối chiếu Gold")
    c.showPage()

    page(c, "Luật hộp trùng đã qua 6 ca tự tạo", 4,
         "Đề xuất của VAN cho MINH tích hợp. Cờ yêu cầu người kiểm xem lại E6")
    text(c, 48, 365, "Điều kiện gắn cờ", 20, bold=True)
    paragraph(c, 48, 330, "Hai hộp cùng lớp<br/><br/>BEV-IoU ít nhất 0,8<br/><br/>Chiều cao giao nhau ít nhất 50% hộp thấp hơn", 390, 20)
    text(c, 540, 350, "6/6", 52, TEAL, True)
    paragraph(c, 540, 325, "ca hình học tự tạo đã chạy đạt", 345, 18)
    paragraph(c, 540, 263, "Có ca hộp chạm nhau, khác cao độ, quay nửa vòng, giao vuông góc và khác lớp.", 345, 17, GRAY)
    paragraph(c, 540, 173, "Precision: chưa đo<br/>Recall: chưa đo<br/>Luật không tìm được vật thiếu E5.", 345, 17)
    source(c, "Đề xuất luật và 6 bài kiểm hình học tự tạo của VAN",
           "Chưa có audit và snapshot trước lượt kiểm để tính hiệu quả trên dữ liệu lab")
    c.showPage()

    page(c, "HOLD cho tới khi đủ bằng chứng QC5", 5,
         "Phạm vi nghiệm thu là cả L1, L2, L3, tổng 18 frame")
    text(c, 48, 339, "HOLD", 55, ORANGE, True)
    paragraph(c, 48, 310, "0/60 mẫu cuboid chính thức<br/>0 frame quét trên v1 đã khóa", 390, 21)
    paragraph(c, 48, 219, "Số 0 thể hiện chưa kiểm chính thức.<br/>Xe tải s05f01 còn chiều dài chưa xác minh.", 390, 17, GRAY)
    text(c, 520, 358, "Đầu vào cần bổ sung", 20, bold=True)
    paragraph(c, 520, 326, "Guideline v1 đã duyệt và ba snapshot K2 vòng 2 đã khóa.<br/><br/>Ít nhất 60 hộp đúng hạn ngạch, quét E5 và xử lý ca mơ hồ.<br/><br/>Bảng Gold do coach công bố.", 390, 18)
    paragraph(c, 48, 129, "Bài học tự kiểm: cần so các hộp với nhau để bắt trùng. Bài học từ Gold chưa có dữ liệu.", 864, 17)
    source(c, "Quy định QC5 của Day24; kiểm tra hồ sơ nhóm tại commit c0ff911",
           "Không ký Release và chưa coi bộ hồ sơ là bài nộp hoàn chỉnh")
    c.save()
    print(OUT)


if __name__ == "__main__":
    build()
