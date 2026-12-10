"""Generate a public, evidence-based interim PDF without dataset imagery."""
import csv
import json
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'ket-qua'
for name,file in [('VN','arial.ttf'),('VNB','arialbd.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path('C:/Windows/Fonts')/file)))
pdfmetrics.registerFontFamily('VN',normal='VN',bold='VNB')
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='VNBody',fontName='VN',fontSize=10,leading=15,spaceAfter=9,textColor=colors.HexColor('#23394b')))
styles.add(ParagraphStyle(name='VNTitle',fontName='VNB',fontSize=24,leading=31,spaceAfter=14,textColor=colors.HexColor('#153a55')))
styles.add(ParagraphStyle(name='VNHead',fontName='VNB',fontSize=15,leading=21,spaceBefore=12,spaceAfter=9,textColor=colors.HexColor('#006b76')))
styles.add(ParagraphStyle(name='VNCell',fontName='VN',fontSize=9,leading=13))

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def count(part,stage):
    p=OUT/'snapshots'/f'r1_{part}_{stage}.csv'
    return str(len(read(p))) if p.exists() else 'Chưa có'
metric=json.loads((OUT/'script_eval_r1.json').read_text())
now=datetime.now(ZoneInfo('Asia/Bangkok')).strftime('%d/%m/%Y %H:%M (UTC+7)')
commit=subprocess.check_output(['git','rev-parse','--short','HEAD'],cwd=ROOT,text=True).strip()
story=[];md=[]
def para(text,style='VNBody'):
    story.append(Paragraph(text,styles[style]));md.append(text.replace('<br/>','\n'))
def table(headers,rows,widths):
    data=[[Paragraph(str(c),styles['VNCell']) for c in row] for row in [headers,*rows]]
    t=Table(data,colWidths=widths,hAlign='LEFT',repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e5f0f3')),('GRID',(0,0),(-1,-1),.4,colors.HexColor('#c5d4dc')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    story.extend([t,Spacer(1,10)])
    md.append('| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows))

para('LAB24 - CUBOID CHAIN','VNTitle')
para('NhungAnhChang3Chan | K5 - L2','VNHead')
para(f'<b>BÁO CÁO NỘP TRƯỚC - HOLD</b><br/>Cập nhật: {now}. Nguồn tích hợp trước báo cáo: {commit}.')
para('Báo cáo ghi nhận kết quả hiện có. Chưa hoàn tất vòng 2, QC5 và đối chiếu Gold; không xác nhận bộ nhãn đã đạt chất lượng.')
table(['Thành viên','Mã sinh viên','Phần tác giả'],[['Đinh Hữu Minh','2A202603129','L1'],['Tạ Xuân Anh Vũ','2A202603173','L2'],['Trần Anh Văn','2A202603058','L3']],[205,140,150])
para('1. Phạm vi và thiết lập','VNHead')
para('Dữ liệu Data-VF do coach cung cấp; 18 frame không trùng, chia 6 frame/người, SEED 20261210. Mỗi frame có point cloud và 7 camera. Gán cuboid Shape, 5 lớp Car/Truck/Bus/Cyclist/Pedestrian; phạm vi tâm ngang không quá 50 m.')
para('Môi trường local: CVAT 2.83.0 và SDK 2.83.0. L1 task43/job42; L2 bản sao task45/job44; L3 bản sao task44/job43. Quy trình bản sao khác RULES.md và chưa có xác nhận coach. Task gốc online của Văn chưa được đồng bộ.')
para('Pre-label: PointPillars, score_thr=0.4, min_points=5, 4 lượt quay, phạm vi 50 m. Không dùng Gold làm đầu vào. Không đưa ảnh, BIN/PCD hoặc thông tin đăng nhập vào báo cáo public.')
para('Kho nhóm: github.com/HawDinh/K5-L2-DAY24-NhungAnhChang3Chan-CuboidChain')
story.append(PageBreak())

para('2. Kết quả nhãn và kiểm chéo','VNTitle')
table(['Phần','T','K1','K2','Chuỗi vòng 1'],[[p,count(p,'T'),count(p,'K1'),count(p,'K2'),chain] for p,chain in [('L1','MINH → VU → VAN'),('L2','VU → VAN → MINH'),('L3','VAN → MINH → VU')]],[50,55,55,70,265])
para('Tổng bản tác giả: 222 cuboid. Các bản mới nhất hiện có: L1 K1=55, L2 K2=62, L3 K2=94. Số hộp là số nhãn đã xuất, không phải số vật đúng hoặc số mẫu QC đạt.')
para('<b>L1:</b> Từ 58 còn 55 hộp sau khi Vũ xác nhận xóa ba hộp xe mang cảm biến: 7230, 7246, 7277. Rà nhanh có giới hạn, còn các cờ cần kiểm. Chưa nhận K2 của Văn.')
para('<b>L2:</b> Từ 70 còn 62 hộp. Văn xóa sáu ứng viên theo quyết định đã được Minh xác nhận và hai hộp ngoài 50 m. Không gán mã E2/E3/E7 đã xác minh khi chỉ có quyết định xóa. K2 Minh đọc trực tiếp API: 62 hộp khớp K1, kích thước dương, số hữu hạn, rx=ry=0, trong 50 m; không sửa thêm. Chưa đo hình học từng vật hoặc loại trừ E5 sau xóa.')
para('<b>L3:</b> Giữ 94 hộp; K1 sửa rx về 0, bật occluded và xoay yaw 180° cho ba trường hợp đã duyệt. K2 xuất từ server, không sửa thêm; provenance ghi AI hỗ trợ rà nhanh, chưa có xác nhận độc lập của Vũ cho từng ca. Còn bốn ca mơ hồ, gồm Truck dài 13,9 m.')
para('3. Nhật ký lỗi đã có mã','VNHead')
para('Audit tổng có 5 dòng lỗi đã xác minh: 3 E6 ở L1, 1 E1 và 1 E8 ở L3. Tám sự kiện xóa của Văn được giữ trong nhật ký cá nhân, không đưa vào ground truth E1-E8. Sửa rx được ghi riêng theo yêu cầu cuboid thẳng đứng.')
para('Nguồn: snapshots/r1_L*_T/K1/K2.csv; audit_log_r1.csv; provenance và biên bản trong thanh-vien/MINH, VU, VAN. Các snapshot thiếu không được tạo bằng cách sao chép phiên bản trước.')
story.append(PageBreak())

para('4. Script và giới hạn số đo','VNTitle')
para('Đã tích hợp 6 luật: R_DAY, R_SIZE, R_PTS, R_DUPLICATE, R_REVERSE, R_OFFSET. Các ca kiểm thử tự tạo trước đó đạt 18/18; kết quả này không chứng minh nhãn thực tế đạt.')
table(['Chỉ số trên audit hiện có','Giá trị'],[['Snapshot trước lượt kiểm đã chạy',str(len(metric['snapshot_da_chay']))],['Lỗi audit so được',str(metric['audit_so_duoc'])],['Cờ / khớp audit',f"{metric['co']} / {metric['khop']}"],['Recall trên audit hiện có',str(metric['recall'])],['Precision tối thiểu trên audit hiện có',str(metric['precision_toi_thieu'])]],[355,140])
para('Các chỉ số chỉ dựa vào 5 lỗi có mã và bộ audit chưa đầy đủ. Không đại diện chất lượng toàn nhóm, không phải độ chính xác Gold và không chứng minh mọi cờ chưa khớp là báo nhầm. Cờ script chỉ dùng để ưu tiên kiểm.')
para('5. Các mục chưa hoàn tất khi nộp trước','VNHead')
para('• K2 L1 của Văn và r0 L3 lịch sử còn thiếu.<br/>• Chưa hoàn tất CR/guideline v1 đã duyệt và vòng 2 theo schedule_r2.<br/>• Chưa khóa bộ v1, lấy mẫu và quét QC5 đúng hạn ngạch.<br/>• Chưa có số Gold coach công bố và exit ticket cá nhân.<br/>• Còn ca hình học/che khuất cần phân xử; chưa đủ căn cứ ký Release.')
para('<b>Quyết định hiện tại: HOLD.</b> Ưu tiên tiếp theo: nhận K2 L1, bổ sung nguồn r0 L3 nếu tồn tại, chốt guideline v1 rồi thực hiện vòng 2, khóa v1 và làm QC5/Gold. Giữ nguyên bằng chứng thực tế; không tạo số bù vào mục thiếu.')
para('AI hỗ trợ kiểm script, rà ảnh tổng quan, thao tác SDK và tổng hợp. Những xác nhận của người được ghi riêng trong biên bản; không quy kết công việc AI thành lượt kiểm độc lập của thành viên.')

def footer(c,doc):
    c.setFont('VN',8);c.setFillColor(colors.HexColor('#637887'))
    c.drawString(50,28,'NhungAnhChang3Chan | Lab24 | Báo cáo nộp trước - HOLD')
    c.drawRightString(A4[0]-50,28,str(doc.page))
target=OUT/'bao-cao-nop-truoc.pdf'
SimpleDocTemplate(str(target),pagesize=A4,rightMargin=50,leftMargin=50,topMargin=42,bottomMargin=48,title='Lab24 - Báo cáo nộp trước - NhungAnhChang3Chan',author='Nhóm NhungAnhChang3Chan, AI hỗ trợ tổng hợp').build(story,onFirstPage=footer,onLaterPages=footer)
(OUT/'bao-cao-nop-truoc.md').write_text('\n\n'.join(md)+'\n',encoding='utf-8')
print(target)
