from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4, landscape
from math import hypot,sqrt,pi,cos,sin,asin
from pathlib import Path
import fitz
out=Path('output/pdf/Suzuki_Eeco_White_Realistic.pdf')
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
# Texture functions: only apply within existing panel/artwork boundaries.
def gradient(path, start, end, colors, stops=None):
 c.saveState();c.clipPath(path,stroke=0,fill=0)
 c.linearGradient(*start,*end,[HexColor(v) for v in colors],positions=stops,extend=True)
 c.restoreState()
def gpoly(pts, start,end,colors,stops=None,stroke=None,lw=.23):
 p=c.beginPath();p.moveTo(*pts[0])
 for q in pts[1:]:p.lineTo(*q)
 p.close();gradient(p,start,end,colors,stops)
 if stroke:poly(pts,None,stroke,lw)
def grect(x,y,w,h,colors,r=0,stroke=None,stops=None,horizontal=False):
 p=c.beginPath();p.roundRect(x,y,w,h,r)
 gradient(p,(x,y),(x+w,y) if horizontal else (x,y+h),colors,stops)
 if stroke:rect(x,y,w,h,None,stroke,r)
def gcircle(x,y,r,colors,stroke=None):
 p=c.beginPath();p.circle(x,y,r)
 gradient(p,(x,y-r),(x,y+r),colors)
 if stroke:
  c.setStrokeColor(HexColor(stroke));c.setLineWidth(.15);c.circle(x,y,r,fill=0,stroke=1)
def metallic_badge(x,y,scale=1):
 pts=[(-1.35,.9),(.45,1.65),(1.45,1.05),(.2,.36),(1.45,-.34),(-.45,-1.52),(-1.5,-.9),(-.15,-.13)]
 pts=[(x+a*scale,y+b*scale) for a,b in pts]
 gpoly(pts,(x,y-1.6*scale),(x,y+1.6*scale),['#666b6e','#ffffff','#a0a7aa','#f7fafb'],stroke='#53595d',lw=.08)
def painted_panel(x,y,w,h,r):
 grect(x,y,w,h,['#eef0f1','#bcc2c6','#fdfdfd','#e9ecee','#f9f9f9'],r,'#afb6ba',[0,.08,.22,.92,1])
 grect(x+.65,y+.65,w-1.3,h-1.3,['#f0f2f3','#f9f9f9','#fdfdfd','#d9dee0'],max(0,r-.7))
 line((x+2,y+1),(x+w-2,y+1),'#ffffff',.18)
def glass_poly(pts,start,end):
 gpoly(pts,start,end,['#141d24','#3e4c58','#798b98','#b5c3ca','#43535e'],[0,.35,.60,.82,1])
def bumper(x,y,w,h):
 grect(x,y,w,h,['#222528','#363b3e','#575c5f','#414549','#282c30'],0,None,[0,.16,.60,.89,1])
 line((x+.4,y+h-.35),(x+w-.4,y+h-.35),'#868b8c',.18)
def lamp(x,y,w,h):
 grect(x,y,w,h,['#8a969e','#ecf1f2','#c2cbd0','#f9faf7','#7f8990'],1.7,INK)
 # reflector facets and molded lens micro-pattern, clipped to each lamp
 p=c.beginPath();p.roundRect(x+.4,y+.4,w-.8,h-.8,1.25);c.saveState();c.clipPath(p,stroke=0,fill=0)
 for n in range(10):
  xx=x+n*w/9
  line((xx,y+.45),(xx+1.8,y+h-.35),'#e6edf0',.16)
 for n in range(5):
  yy=y+.5+n*(h-1)/4;line((x+.3,yy),(x+w-.3,yy),'#818e95',.13)
 for cx,rr in [(x+3.1,2.2),(x+7.5,2.65)]:
  gcircle(cx,y+h/2,rr,['#747e84','#fdfdfd','#9ba9b1','#e5ebed'],'#6a777e')
  gcircle(cx,y+h/2,rr*.58,['#e8edef','#747d83','#fcfcfc'],'#b0bdc1')
  for k in range(12):
   t=2*pi*k/12
   line((cx+rr*.61*cos(t),y+h/2+rr*.61*sin(t)),(cx+rr*.93*cos(t+.16),y+h/2+rr*.93*sin(t+.16)),'#f6f7f8',.15)
  circle(cx-.4,y+h/2+.6,.39,'#ffffff','#bdc6c9',.05)
 c.restoreState()
 grect(x+.55,y+h-1.45,1.65,1.05,['#aa6d25','#ffd087','#d79635'],.3,'#8d7d60')
def rear_lamp(x,y,w,h):
 grect(x,y,w,h,['#6f0b15','#ad2029','#ed575b','#9e1320'],.85,'#5e2529')
 grect(x+.42,y+6,w-.84,4,['#a55b13','#f6c05b','#dc831e'],.25)
 grect(x+.42,y+1,w-.84,3,['#9eaab0','#f1f2ed','#ced5d7'],.25)
 for n in range(1,17):
  yy=y+n*h/18;line((x+.55,yy),(x+w-.55,yy),'#ffffff' if n%3==0 else '#7c5754',.09)
 line((x+.6,y+.6),(x+.6,y+h-.9),'#ef9c91',.21)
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
 gcircle(x,cz,r,['#111416','#25282b','#44484b','#191d20'],INK)
 # fine tread lines on outer shoulder
 for k in range(52):
  t=2*pi*k/52
  line((x+(r-.9)*cos(t),cz+(r-.9)*sin(t)),(x+(r-.18)*cos(t+.04),cz+(r-.18)*sin(t+.04)),'#111416',.19)
 gcircle(x,cz,8.45,['#24272a','#3c4144','#292d30'],'#505355')
 for rr,col in [(7.65,'#121518'),(7.25,'#64696b'),(6.62,'#191c1e')]:
  c.setStrokeColor(HexColor(col));c.setLineWidth(.16);c.circle(x,cz,rr,fill=0,stroke=1)
 gcircle(x,cz,5.8,['#676f74','#e6e9e9','#aab1b5','#f5f7f7'],'#353e43')
 gcircle(x,cz,4.95,['#e1e5e5','#8e999e','#c7cdd0','#fcfdfd'],'#68747a')
 for k in range(6):
  t=k*2*pi/6;xx=x+3.7*cos(t);yy=cz+3.7*sin(t)
  gcircle(xx,yy,.88,['#a6b0b4','#111518','#323b40'],'#aeb7bb')
 gcircle(x,cz,2.25,['#555e63','#dce0e1','#929ea4','#e6ebed'],'#59656a')
 for k in range(4):
  t=k*pi/2+.35;circle(x+1.47*cos(t),cz+1.47*sin(t),.32,'#d2d9db','#4a555a',.12)
 gcircle(x,cz,.82,['#626c72','#dce0e2','#a2acb1'],'#536067')
def sideart():
 poly(side,'#ffffff',None)
 c.saveState(); p=c.beginPath(); p.moveTo(*side[0])
 for q in side[1:]:p.lineTo(*q)
 p.close();c.clipPath(p,stroke=0,fill=0)
 grect(0,0,120,49,['#b4bcbf','#e1e5e6','#fdfdfb','#e9ebec','#ffffff','#d9dee0'],stops=[0,.075,.29,.52,.80,1])
 grect(0,0,120,4,['#9ea7ab','#d6dbdd','#f0f1f0'])
 # bumpers; side doors and raised cargo panels
 bumper(0,0,5,9)
 bumper(115,0,5,8)
 for x in wheels:
  gcircle(x,cz,10.8,['#a2adb1','#f4f5f4','#f9fafa','#acb7bc'],'#99a4aa');tire(x)
 # continuous sill and slide track
 line((34,5),(88,5),EDGE,.28);line((34,7),(88,7),'#b6bdc2',.22)
 line((0,22),(120,22),'#bac3c9',.28)
 grect(83,21,33,2.3,['#26292b','#535b5f','#252b2e','#929a9c'],.5)
 # door outlines
 poly([(17,11),(17,31),(34,47),(58,47),(58,9),(34,9),(32,14)],None,EDGE,.22)
 rect(59,9,34,38,None,EDGE,1.7)
 painted_panel(94,25,23,21,3)
 painted_panel(62,25,28,21,3)
 # cab window
 poly([(20,31),(35,45),(54,45),(54,29),(20,29)],GLASS,'#22292f',.45)
 glass_poly([(23,32),(35,43.6),(52,43.6),(52,31)],(27,29),(52,46))
 # Reflected sky streaks and dark cabin silhouette within existing glazing
 poly([(24,32),(36,43.2),(41,43.2),(29,32)],'#81919b',None)
 grect(43.8,31.2,7.2,5.5,['#3f4e58','#53636d','#72808a'],1.5)
 grect(45.1,35.8,4.5,2.6,['#54646e','#778994'],.9)
 line((36,30),(36,44),'#a7b3ba',.26)
 grect(17,29,5,5,['#14191d','#434a50','#747e83','#353a3f'],1,INK)
 grect(50,23,5,2.8,['#33393d','#879196','#20262a','#d6dbdd'],1,EDGE)
 grect(62,22.8,2.8,5.0,['#22282b','#969fa3','#3e484e','#191d21'],.8,EDGE,horizontal=True)
 grect(8,23,2.5,1.4,['#a76418','#ffe2a3','#d88d26'],.5,EDGE)
 rear_lamp(118,11,2,14)
 c.restoreState()
 # cut outline except roof fold
 for a,b in zip(side,side[1:]):
  if a==(120,49) and b==(32,49):continue
  line(a,b)
 line(side[-1],side[0]);line((32,49),(120,49),EDGE,.25,True)
# unfolded spine
for i,d in enumerate(lengths):
 x=breaks[i];grect(x,Y,d,W,['#ced4d5','#f3f5f4','#ffffff','#f8f9f8','#d9dedf'],stops=[0,.12,.50,.88,1])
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
 bumper(0,0,W,9)
 grect(4,2,41,4,['#101417','#30383c','#171b1e','#424b50'],1,EDGE)
 for x in range(6,45,3):line((x,2.4),(x,5.65),'#575d60',.28)
 line((5,4),(44,4),'#778084',.2)
 lamp(2,10,11,8);lamp(36,10,11,8)
 grect(13,10,23,7,['#121719','#393f41','#22282b','#5a6063'],1,INK)
 for z in [11.8,14,16]:
  grect(14,z-.28,21,.58,['#101315','#747d80','#373e42'],.08)
 metallic_badge(24.5,13.8,1.18)
 grect(18,1.5,13,4,['#aab2b5','#ffffff','#e5e9e9'],.5,'#949da5')
 label(24.5,2.6,'EECO',8,INK,True)
 for x in [18.7,30.3]:circle(x,4.6,.18,'#777f82','#41494d',.09)
 line((1,21),(48,21),'#b4bdc0',.25)
 line((2,21.3),(47,21.3),'#ffffff',.2)
def rear():
 bumper(0,0,W,8)
 rear_lamp(2,10,5,18);rear_lamp(42,10,5,18)
 rect(8,9,33,38,None,'#a0a9ac',1.6)
 line((9,9.4),(40,9.4),'#ffffff',.23)
 grect(7,29,35,17,['#24282d','#687780','#171f25','#555e63'],2.6,INK)
 grect(9,31,31,13,['#222d36','#465764','#a4b4bb','#647783','#34434c'],1.8,None,[0,.32,.76,.88,1],horizontal=False)
 # Heated rear window fine filaments, with subdued reflections
 for z in [32,33.6,35.2,36.8,38.4,40,41.6,43.2]:line((10,z),(39,z),'#9c9b86',.10)
 grect(21,43,7,1.3,['#75232c','#ec6563','#a82d38'],.4)
 line((10,31),(23,32.7),'#1e2529',.6)
 line((10,31.16),(23,32.86),'#646f74',.13)
 grect(15,14,19,3,['#14191b','#687478','#3f474c','#d1d6d7'],.7)
 grect(17,9.8,15,4.4,['#aeb6b9','#fafafa','#e6ebec'],.7,EDGE)
 label(24.5,11,'EECO',8,INK,True)
 metallic_badge(24.5,21.3,.85)
 label(38,22,'EECO',4,'#5d696f',True)
upright(breaks[0]);front();c.restoreState()
upright(end,True);rear();c.restoreState()
# hood styling
x=breaks[1];d=lengths[1]
line((x+2,Y+5),(x+d-2,Y+6),'#a4aeb5',.24)
line((x+2,Y+44),(x+d-2,Y+43),'#a4aeb5',.24)
# windshield
x=breaks[2];d=lengths[2]
poly([(x+2,Y+3),(x+d-2,Y+4),(x+d-2,Y+45),(x+2,Y+46)],GLASS,INK,.42)
gpoly([(x+4,Y+5),(x+d-3.5,Y+6),(x+d-3.5,Y+43),(x+4,Y+44)],(x+4,Y),(x+d-3.5,Y),['#1c262d','#465863','#718692','#b5c7cc','#607580'],[0,.2,.50,.88,1])
# subdued dashboard and seat/headrest impressions behind glass
for yy in [Y+12,Y+33]:
 grect(x+5,yy-.6,8,8.3,['#293740','#435560','#536873'],1.5)
 grect(x+12.4,yy+1.8,3.2,3.4,['#425660','#687d87','#84969c'],.9)
line((x+4.6,Y+7),(x+4.6,Y+42),'#262f35',.65)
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
page.get_pixmap(matrix=fitz.Matrix(300/72,300/72),alpha=False).save('output/pdf/Suzuki_Eeco_White_Realistic.png')
print('panel lengths',lengths,'total',end-X,'width',W,'wheelbase',wheels[1]-wheels[0])
