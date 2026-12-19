from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4, landscape
from math import hypot,sqrt,pi,cos,sin,asin
from pathlib import Path
import fitz
out=Path('output/pdf/Suzuki_Eeco_White.pdf')
c=canvas.Canvas(str(out),pagesize=landscape(A4))
c.setTitle('Suzuki Eeco - White cargo van papercraft')
c.scale(mm,mm)
INK='#21272d'; EDGE='#64717d'; DARK='#30353a'; GLASS='#485a6a'; LIGHT='#dce8ee'
def poly(pts,fill=None,stroke=INK,lw=.25):
 p=c.beginPath();p.moveTo(*pts[0])
 for q in pts[1:]:p.lineTo(*q)
 p.close();c.setLineWidth(lw)
 if fill:c.setFillColor(HexColor(fill))
 if stroke:c.setStrokeColor(HexColor(stroke))
 c.drawPath(p,fill=bool(fill),stroke=bool(stroke))
def line(a,b,color=INK,lw=.25,dash=False):
 c.setStrokeColor(HexColor(color));c.setLineWidth(lw);c.setDash([1.5,1] if dash else []);c.line(*a,*b);c.setDash([])
def rect(x,y,w,h,fill=None,stroke=INK,r=0,lw=.23):
 c.setLineWidth(lw)
 if fill:c.setFillColor(HexColor(fill))
 if stroke:c.setStrokeColor(HexColor(stroke))
 c.roundRect(x,y,w,h,r,fill=bool(fill),stroke=bool(stroke))
def circle(x,y,r,fill,stroke=INK,lw=.22):
 c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor(stroke));c.setLineWidth(lw);c.circle(x,y,r,fill=1,stroke=1)
def label(x,y,s,size=3,color=INK,center=False):
 c.setFillColor(HexColor(color));c.setFont('Helvetica',size/mm);(c.drawCentredString if center else c.drawString)(x,y,s)
def title(x,y,s):
 c.setFillColor(HexColor(INK));c.setFont('Helvetica-Bold',19/mm);c.drawString(x,y,s)
L,W,Z=120,49,49
profile=[(0,0),(0,25),(15,32),(32,49),(120,49),(120,0)]
lengths=[25,hypot(15,7),hypot(17,17),88,49]
X=10; Y=81
breaks=[X]
for d in lengths:breaks.append(breaks[-1]+d)
roof=breaks[3]; end=breaks[-1]
assert end<222
# side silhouette including integral wheel silhouettes
wheels=[23,100]; r=9.8; cz=2
a=asin(cz/r); dx=sqrt(r*r-cz*cz)
def wheel_arc(cx):
 return [(cx+r*cos(pi+a+(pi-2*a)*j/24),cz+r*sin(pi+a+(pi-2*a)*j/24)) for j in range(25)]
# left-to-right along lower edge
bottom=[(0,0)]
for x in wheels:bottom+=wheel_arc(x)
bottom += [(120,0)]
side=bottom+[(120,49),(32,49),(15,32),(0,25)]
def tire(x):
 circle(x,cz,r,'#22272b',None if False else INK)
 circle(x,cz,7.2,'#3a3e42')
 circle(x,cz,5.8,'#bec4c8','#68717a')
 circle(x,cz,2.0,'#727e86')
 for k in range(5):
  t=k*2*pi/5;circle(x+3.7*cos(t),cz+3.7*sin(t),.72,'#434950', '#434950')
def sideart():
 poly(side,'#ffffff',None)
 c.saveState(); p=c.beginPath(); p.moveTo(*side[0])
 for q in side[1:]:p.lineTo(*q)
 p.close();c.clipPath(p,stroke=0,fill=0)
 rect(0,0,120,4,'#f1f3f4',None)
 # bumpers; side doors and raised cargo panels
 poly([(0,0),(5,0),(5,9),(0,9)],DARK,None)
 poly([(115,0),(120,0),(120,8),(115,8)],DARK,None)
 for x in wheels:
  circle(x,cz,10.8,'#e6eaed','#87929a');tire(x)
 # continuous sill and slide track
 line((34,5),(88,5),EDGE,.28);line((34,7),(88,7),'#b6bdc2',.22)
 line((0,22),(120,22),'#bac3c9',.28)
 rect(83,21,33,2.3,DARK,None,.5)
 # door outlines
 poly([(17,11),(17,31),(34,47),(58,47),(58,9),(34,9),(32,14)],None,EDGE,.22)
 rect(59,9,34,38,None,EDGE,1.7)
 rect(94,25,23,21,'#f7f8f9','#a8b0b6',3)
 rect(62,25,28,21,'#f7f8f9','#a8b0b6',3)
 # cab window
 poly([(20,31),(35,45),(54,45),(54,29),(20,29)],GLASS,'#22292f',.45)
 poly([(23,32),(35,43.6),(52,43.6),(52,31)],'#637786',None)
 line((36,30),(36,44),'#a7b3ba',.26)
 rect(17,29,5,5,DARK,INK,1)
 rect(50,23,5,2.8,DARK,EDGE,1)
 rect(62,22.8,2.8,5.0,DARK,EDGE,.8)
 rect(8,23,2.5,1.4,'#df9a38',EDGE,.5)
 rect(118,11,2,14,'#bc3033',EDGE,.5)
 rect(118,16,2,3,'#efb041',None)
 c.restoreState()
 # cut outline except roof fold
 for a,b in zip(side,side[1:]):
  if a==(120,49) and b==(32,49):continue
  line(a,b)
 line(side[-1],side[0]);line((32,49),(120,49),EDGE,.25,True)
# unfolded spine
for i,d in enumerate(lengths):
 x=breaks[i];rect(x,Y,d,W,'#ffffff',None)
 if i!=3:
  # tapered glue tabs on either side; extra clearance near roof
  taper=6 if i==2 else 3
  for sign in [-1,1]:
   y=Y if sign<0 else Y+W
   pts=[(x,y),(x+taper,y+sign*4),(x+d-taper,y+sign*4),(x+d,y)]
   poly(pts,'#eef1f2',None)
   for a,b in zip(pts,pts[1:]):line(a,b)
   line((x,y),(x+d,y),EDGE,.25,True)
# orientation of front: u -> sheet y, z -> sheet x
def upright(x,reverse=False):
 c.saveState()
 if reverse:c.transform(0,1,-1,0,x,Y)
 else:c.transform(0,-1,1,0,x,Y+W)
def front():
 rect(0,0,W,9,DARK,None)
 rect(4,2,41,4,'#1c2125',EDGE,1)
 for x in [8,16,24,32,40]:line((x,2.5),(x,5.4),'#585f64',.35)
 rect(2,10,11,8,'#dce3e7',INK,1.7)
 rect(36,10,11,8,'#dce3e7',INK,1.7)
 for x in [5,39]:
  circle(x+2,14,2.6,'#f6f9fa','#88949c')
  circle(x+2,14,1.25,'#aebcc5','#78848f')
 rect(13,10,23,7,'#292e32',INK,1)
 for z in [11.8,14,16]:line((14,z),(35,z),'#666e73',.4)
 label(24.5,12.7,'S',9,'#e4e8ea',True)
 rect(18,1.5,13,4,'#ffffff','#949da5',.5)
 label(24.5,2.6,'EECO',8,INK,True)
 line((1,21),(48,21),'#c2c9ce',.25)
def rear():
 rect(0,0,W,8,DARK,None)
 rect(2,10,5,18,'#b62a30',EDGE,1)
 rect(42,10,5,18,'#b62a30',EDGE,1)
 for x in [2,42]:
  rect(x+.5,16,4,4,'#e4a23e',None)
  rect(x+.5,11,4,3,'#e6eaed',None)
 rect(8,9,33,38,None,EDGE,1.6)
 rect(7,29,35,17,GLASS,INK,2.6)
 rect(9,31,31,13,'#637684',None,1.8)
 rect(21,43,7,1.3,'#ad4a50',None,.4)
 line((10,31),(23,32.7),DARK,.6)
 rect(15,14,19,3,DARK,None,.7)
 rect(17,9.8,15,4.4,'#f7f8f9',EDGE,.7)
 label(24.5,11,'EECO',8,INK,True)
 label(24.5,21,'S',8,EDGE,True)
 label(38,22,'EECO',4,EDGE,True)
upright(breaks[0]);front();c.restoreState()
upright(end,True);rear();c.restoreState()
# hood styling
x=breaks[1];d=lengths[1]
line((x+2,Y+5),(x+d-2,Y+6),'#a4aeb5',.24)
line((x+2,Y+44),(x+d-2,Y+43),'#a4aeb5',.24)
# windshield
x=breaks[2];d=lengths[2]
poly([(x+2,Y+3),(x+d-2,Y+4),(x+d-2,Y+45),(x+2,Y+46)],GLASS,INK,.42)
poly([(x+4,Y+5),(x+d-3.5,Y+6),(x+d-3.5,Y+43),(x+4,Y+44)],'#657987',None)
for yy in [Y+9,Y+27]:line((x+3,yy),(x+5.5,yy+13),DARK,.6)
# roof gutters
for yy in [Y+3,Y+46]:line((roof+2,yy),(breaks[4]-2,yy),'#b5bec4',.24)
# side bodies (mirrored across roof)
for y,s in [(Y,1),(Y+W,-1)]:
 c.saveState();c.transform(1,0,0,s,roof-32,y-s*49);sideart();c.restoreState()
# spine fold lines and end cuts
for x in breaks[1:-1]:line((x,Y),(x,Y+W),EDGE,.28,True)
line((X,Y),(X,Y+W));line((end,Y),(end,Y+W))
# floor separate, tabs on all sides
fx,fy=239,43
rect(fx,fy,W,L,'#e3e7e9',None)
for a,b,oa,ob in [
 ((fx,fy),(fx+W,fy),(fx+3,fy-5),(fx+W-3,fy-5)),
 ((fx,fy+L),(fx+W,fy+L),(fx+3,fy+L+5),(fx+W-3,fy+L+5)),
 ((fx,fy),(fx,fy+L),(fx-5,fy+3),(fx-5,fy+L-3)),
 ((fx+W,fy),(fx+W,fy+L),(fx+W+5,fy+3),(fx+W+5,fy+L-3))]:
 poly([a,oa,ob,b],'#eef1f2',None)
 for p,q in zip([a,oa,ob],[oa,ob,b]):line(p,q)
 line(a,b,EDGE,.25,True)
label(fx+W/2,fy+L/2,'FLOOR / INSIDE',8,EDGE,True)
label(fx+W/2,fy+3,'FRONT',7,EDGE,True)
label(fx+W/2,fy+L-5,'REAR',7,EDGE,True)
title(10,200,'SUZUKI EECO')
label(10,195,'WHITE CARGO VAN  |  120 mm model  |  A4 landscape',9)
line((10,11),(23,11));label(26,10,'CUT',8)
line((49,11),(62,11),EDGE,.25,True);label(65,10,'FOLD',8)
rect(91,8,8,5,'#eef1f2',EDGE);label(102,10,'GLUE TAB',8)
label(145,11,'Print at 100% / Actual size',8)
line((240,12),(290,12),INK,.3);line((240,10),(240,14));line((290,10),(290,14))
label(265,15,'50 mm check',7,INK,True)
label(10,6,'Fold roof-side seams, wrap front and rear, glue side tabs inside, then attach floor last.',8)
c.showPage();c.save()
doc=fitz.open(out);assert len(doc)==1
page=doc[0];assert abs(page.rect.width/mm-297)<.01 and abs(page.rect.height/mm-210)<.01
page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save('output/pdf/Suzuki_Eeco_White.png')
print('panel lengths',lengths,'total',end-X,'width',W,'wheelbase',wheels[1]-wheels[0])
