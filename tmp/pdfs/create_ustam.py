from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
import random, math

root=Path.cwd()
work=root/'tmp/pdfs'
out=root/'output/pdf/Ustam-App-Tanitim.pdf'
for name,file in [('Regular','segoeui.ttf'),('Bold','segoeuib.ttf'),('Black','seguibl.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(Path(r'C:/Windows/Fonts')/file)))
W,H=595.28,841.89
c=canvas.Canvas(str(out),pagesize=(W,H),pageCompression=1)
c.setTitle('Ustam App | Motosiklet Servisi Bul')
c.setAuthor('Ustam App')
ink='#131B2A'; muted='#526073'; red='#C91B31'; cream='#F8F6F2'; line='#DEDCD6'
def fill(color): c.setFillColor(HexColor(color))
def stroke(color): c.setStrokeColor(HexColor(color))
def rect(x,y,w,h,color,r=0):
    fill(color)
    if r: c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
    else: c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def txt(x,y,s,size=12,font='Regular',color=ink):
    assert x+pdfmetrics.stringWidth(s,font,size)<W-25, s
    fill(color);c.setFont(font,size);c.drawString(x,H-y,s)
def lines(x,y,ss,size=12,font='Regular',color=muted,lead=17):
    for i,s in enumerate(ss): txt(x,y+i*lead,s,size,font,color)
def path(pts,color,width=1):
    p=c.beginPath()
    p.moveTo(pts[0][0],H-pts[0][1])
    for x,y in pts[1:]: p.lineTo(x,H-y)
    stroke(color); c.setLineWidth(width); c.setLineJoin(1); c.setLineCap(1);c.drawPath(p)
def dot(x,y,r,col):
    fill(col);c.circle(x,H-y,r,fill=1,stroke=0)
def pin(x,y):
    p=c.beginPath(); p.moveTo(x,H-y-20);p.curveTo(x-5,H-y-13,x-13,H-y-7,x-13,H-y);p.curveTo(x-13,H-y+17,x+13,H-y+17,x+13,H-y);p.curveTo(x+13,H-y-7,x+5,H-y-13,x,H-y-20);p.close()
    fill(red);c.drawPath(p,fill=1,stroke=0);dot(x,y,4,'#FFFFFF')

rect(0,0,W,H,cream)
rect(0,0,W,365,ink)
rect(44,42,46,46,'#FFFFFF',10)
logo=ImageReader(str(root/'assets/ustamceptelogo.png'))
c.drawImage(logo,48,H-84,38,38,mask='auto',preserveAspectRatio=True,anchor='c')
txt(103,71,'USTAM APP',18,'Black','#FFFFFF')
txt(409,69,'MOTOSİKLET SERVİSİ',11,'Bold','#CCD3DE')
path([(44,108),(551,108)],'#394453')
lines(44,164,['Motosiklet servisini','yakınında bul.'],44,'Black','#FFFFFF',53)
rect(45,245,45,4,'#F65061',2)
lines(44,282,['Motosiklet bilgilerini profiline ekle. Markana uygun servisleri','mesafeye göre filtrele, konumlarını haritada gör.'],15,'Regular','#DBE2EA',23)

rect(44,332,507,238,'#E7E6DE',16)
c.saveState()
clip=c.beginPath();clip.roundRect(44,H-570,507,238,16);c.clipPath(clip,stroke=0)
for poly in [[(54,390),(138,354),(185,375),(145,415),(61,432)],[(473,333),(560,354),(557,427),(509,408),(469,364)],[(51,521),(109,491),(172,522),(158,571),(44,574)],[(420,516),(481,475),(548,481),(555,572),(492,580),(442,551)]]:
    p=c.beginPath();p.moveTo(poly[0][0],H-poly[0][1])
    for x,y in poly[1:]:p.lineTo(x,H-y)
    p.close();fill('#CBD9BE');c.drawPath(p,fill=1,stroke=0)
rng=random.Random(14)
for x in range(15,630,31):
    path([(x+rng.randint(-8,8)+i*13,y) for i,y in enumerate(range(315,622,47))],'#FAF9F4',2.3)
for y in range(318,606,23):
    path([(x,y+rng.randint(-8,8)-i*4) for i,x in enumerate(range(0,630,69))],'#FAF9F4',2.3)
for road in [[(26,500),(101,474),(193,476),(288,444),(379,446),(482,405),(574,412)],[(174,326),(200,398),(262,452),(277,520),(336,581)],[(415,323),(403,390),(384,445),(413,515),(407,591)]]:
    path(road,'#D3BFA2',8);path(road,'#FFFAE9',6)
c.restoreState()
rect(59,347,117,23,'#FFFFFF',10)
txt(70,362.5,'ÖRNEK HARİTA',9,'Bold',muted)
dot(231,486,18,'#B4C9D7');dot(231,486,10,'#FFFFFF');dot(231,486,7,'#214765')
pin(307,423);pin(398,475);pin(480,388)
rect(318,529,217,26,'#FFFFFF',12)
dot(332,542,3,'#214765');txt(340,545.5,'Konumun',9,'Bold',ink)
dot(415,542,3,red);txt(424,545.5,'Servis noktası',9,'Bold',ink)

txt(44,621,'Nasıl çalışır?',27,'Black')
steps=[
    ('Motosikletini ekle',['Marka ve modelini','profiline kaydet.']),
    ('Aramanı daralt',['Markanı seç ve arama','mesafeni belirle.']),
    ('Servisleri incele',['Harita ve liste görünümleriyle','yakın servisleri karşılaştır.']),
]
for i,(title,body) in enumerate(steps):
    x=44+i*173
    path([(x,644),(x+157,644)],line)
    txt(x,673,f'0{i+1}',13,'Bold',red)
    txt(x,700,title,14,'Bold')
    lines(x,724,body,11,'Regular',muted,15)

rect(44,769,507,32,ink,7)
txt(56,789,'USTAM APP',11,'Black','#FFFFFF')
txt(174,789,'Markana uygun motosiklet servislerini keşfet.',11,'Regular','#E2E7EF')
c.showPage()
c.save()

