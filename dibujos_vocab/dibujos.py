from PIL import Image, ImageDraw, ImageFont
import json,sys
BG=(248,247,243); INK=(34,34,34); GR=(200,198,192); RED=(198,40,40)
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",30)
S=2
def nuevo(): im=Image.new("RGB",(480*S,360*S),BG); return im,ImageDraw.Draw(im)
def fin(im,p): im.resize((480,360),Image.LANCZOS).save(p,quality=90)
def cal(off,p):
    im,d=nuevo(); w,h,g=74,92,14; x0=(480-5*w-4*g)//2; y=150
    for i in range(5):
        x=x0+i*(w+g); t=(i-2==off)
        X,Y,Wd,Hd=[v*S for v in (x,y,w,h)]
        col=RED if t else (GR if i!=2 else INK)
        d.rectangle((X,Y,X+Wd,Y+Hd),fill=(255,255,255),outline=INK if (t or i==2) else GR,width=3*S if t or i==2 else 2*S)
        d.rectangle((X,Y,X+Wd,Y+22*S),fill=col)
        for rx in (X+18*S,X+Wd-18*S): d.rounded_rectangle((rx-3*S,Y-8*S,rx+3*S,Y+8*S),radius=3*S,fill=INK if (t or i==2) else GR)
        n=str(12+i); tw=d.textlength(n,font=F)
        d.text((X+Wd/2, Y+40*S),n,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",30*S),fill=INK if (t or i==2) else GR,anchor="mt")
    # marcador de hoy: sol encima del centro
    cx=(x0+2*(w+g)+w/2)*S; cy=(y-40)*S
    d.ellipse((cx-12*S,cy-12*S,cx+12*S,cy+12*S),fill=INK)
    import math
    for a in range(0,360,45):
        r1,r2=18*S,26*S; c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        d.line((cx+c*r1,cy+s*r1,cx+c*r2,cy+s*r2),fill=INK,width=3*S)
    if off!=0:
        tx=(x0+(2+off)*(w+g)+w/2)*S; ay=(y+h+28)*S
        d.line((cx,ay,tx,ay),fill=RED,width=4*S)
        dx=1 if off>0 else -1
        d.polygon([(tx,ay),(tx-dx*14*S,ay-9*S),(tx-dx*14*S,ay+9*S)],fill=RED)
        d.ellipse((cx-6*S,ay-6*S,cx+6*S,ay+6*S),fill=RED)
    fin(im,p)
def persona(d,x,y,mujer,est,nino=False):
    # est: 'yo' (tinta llena), 'obj' (rojo), 'gris'
    k=0.75 if nino else 1.0
    col={'yo':INK,'obj':RED,'gris':GR}[est]; X,Y=x*S,y*S
    r=13*k*S; d.ellipse((X-r,Y-r,X+r,Y+r),fill=col)
    by=Y+r+4*S; bh=40*k*S; bw=17*k*S
    if mujer: d.polygon([(X,by),(X-bw-4*S,by+bh),(X+bw+4*S,by+bh)],fill=col)
    else: d.rounded_rectangle((X-bw*0.8,by,X+bw*0.8,by+bh),radius=6*S,fill=col)
    if est=='yo':
        sy=Y-r-16*S
        import math
        pts=[]
        for i in range(10):
            a=math.radians(-90+36*i); rr=(9 if i%2==0 else 4)*S
            pts.append((X+rr*math.cos(a),sy+rr*math.sin(a)))
        d.polygon(pts,fill=RED if False else INK)
def lineas(d,segs):
    for a,b,c,e in segs: d.line((a*S,b*S,c*S,e*S),fill=GR,width=3*S)
def familia(obj,p):
    im,d=nuevo()
    L=[(200,55,280,55),(240,55,240,100),(190,100,350,100),(190,100,190,107),(350,100,350,107),
       (110,145,190,145),(150,145,150,190),(110,190,190,190),(110,190,110,197),(190,190,190,197),(350,177,350,197)]
    if obj in ('neffe','nichte'): L+=[(190,267,190,278),(190,278,270,278),(270,278,270,285)]
    lineas(d,L)
    persona(d,200,30,False,'gris'); persona(d,280,30,True,'gris')
    persona(d,110,120,False,'gris'); persona(d,190,120,True,'gris')
    persona(d,350,120,True,'obj' if obj=='tante' else 'gris')
    persona(d,110,210,False,'yo'); persona(d,190,210,True,'gris')
    if obj=='cousin': persona(d,350,210,False,'obj')
    elif obj=='cousine': persona(d,350,210,True,'obj')
    else: persona(d,350,210,True,'gris')
    if obj=='neffe': persona(d,270,295,False,'obj',True)
    if obj=='nichte': persona(d,270,295,True,'obj',True)
    fin(im,p)
def suegros(p):
    im,d=nuevo()
    lineas(d,[(130,115,210,115),(170,115,170,207),(290,115,370,115),(330,115,330,207)])
    for yy in (245,253): d.line((190*S,yy*S,310*S,yy*S),fill=INK,width=3*S)
    persona(d,130,90,False,'gris'); persona(d,210,90,True,'gris')
    persona(d,290,90,False,'obj'); persona(d,370,90,True,'obj')
    persona(d,170,220,False,'yo'); persona(d,330,220,True,'gris')
    fin(im,p)
if __name__=="__main__":
    O=sys.argv[1]
    for n,o in [('heute',0),('gestern',-1),('vorgestern',-2),('morgen',1),('uebermorgen',2)]: cal(o,f"{O}/{n}.jpg")
    for n in ['tante','cousin','cousine','neffe','nichte']: familia(n,f"{O}/{n}.jpg")
    suegros(f"{O}/suegros.jpg")
