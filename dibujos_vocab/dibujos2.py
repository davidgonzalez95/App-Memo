import math,sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/tmp/claude-0/niv')
from dibujos import BG,INK,GR,RED,S,nuevo,fin,persona
BLUE=(36,84,166)
def sol(d,cx,cy,r=10):
    cx,cy=cx*S,cy*S; d.ellipse((cx-r*S,cy-r*S,cx+r*S,cy+r*S),fill=INK)
    for a in range(0,360,45):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        d.line((cx+c*(r+5)*S,cy+s*(r+5)*S,cx+c*(r+12)*S,cy+s*(r+12)*S),fill=INK,width=3*S)
def flecha(d,x1,y1,x2,y2,col=RED,w=4,dot=True):
    d.line((x1*S,y1*S,x2*S,y2*S),fill=col,width=w*S)
    a=math.atan2(y2-y1,x2-x1); L=14
    p=[(x2,y2),(x2-L*math.cos(a)+8*math.sin(a),y2-L*math.sin(a)-8*math.cos(a)),(x2-L*math.cos(a)-8*math.sin(a),y2-L*math.sin(a)+8*math.cos(a))]
    d.polygon([(x*S,y*S) for x,y in p],fill=col)
    if dot: d.ellipse(((x1-6)*S,(y1-6)*S,(x1+6)*S,(y1+6)*S),fill=col)
def punto(d,x,y,r=11,col=RED): d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=col)
def cuadro(d,x,y,r=9,col=INK): d.rectangle(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=col)
Y=200
def linea(d,ahora=True):
    d.line((40*S,Y*S,430*S,Y*S),fill=GR,width=4*S)
    d.polygon([(440*S,Y*S),(424*S,(Y-9)*S),(424*S,(Y+9)*S)],fill=GR)
    if ahora:
        d.line((240*S,(Y-14)*S,240*S,(Y+14)*S),fill=INK,width=3*S); sol(d,240,Y-60)
def guion(d,x1,x2,y,col=RED,w=6):
    x=x1
    while x<x2: d.line((x*S,y*S,min(x+14,x2)*S,y*S),fill=col,width=w*S); x+=24
def interrog(d,x,y,col=RED,size=60):
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",size*S)
    d.text((x*S,y*S),"?",font=f,fill=col,anchor="mm")
def check(d,x,y,col=RED,k=1):
    d.line(((x-14*k)*S,y*S,(x-4*k)*S,(y+11*k)*S),fill=col,width=int(6*k)*S); d.line(((x-4*k)*S,(y+11*k)*S,(x+18*k)*S,(y-14*k)*S),fill=col,width=int(6*k)*S)
def tl(kind):
    im,d=nuevo(); linea(d)
    if kind=='spaeter': punto(d,350,Y); flecha(d,240,Y+40,350,Y+40)
    elif kind=='nachher': punto(d,300,Y); flecha(d,240,Y+40,300,Y+40)
    elif kind=='vorher': punto(d,170,Y); flecha(d,240,Y+40,170,Y+40)
    elif kind=='zurzeit': d.line((200*S,Y*S,280*S,Y*S),fill=RED,width=10*S); punto(d,240,Y,9)
    elif kind=='nun': punto(d,240,Y,16)
    elif kind in('mittlerweile','inzwischen'):
        cuadro(d,120,Y); cuadro(d,360,Y); d.line((132*S,Y*S,348*S,Y*S),fill=RED,width=10*S)
    elif kind=='danach': cuadro(d,170,Y); punto(d,290,Y); flecha(d,170,Y+40,290,Y+40,INK if False else RED)
    elif kind=='irgendwann': guion(d,280,425,Y); interrog(d,355,Y-55)
    elif kind=='jederzeit': d.line((40*S,Y*S,425*S,Y*S),fill=RED,width=10*S)
    elif kind=='jemals': guion(d,45,235,Y); interrog(d,140,Y-55)
    elif kind=='laengst': punto(d,70,Y); flecha(d,240,Y+40,70,Y+40)
    elif kind=='seitdem': cuadro(d,110,Y); d.line((122*S,Y*S,236*S,Y*S),fill=RED,width=10*S)
    elif kind=='schon': punto(d,170,Y); check(d,170,Y-45)
    elif kind=='wieder':
        punto(d,160,Y); punto(d,320,Y)
        d.arc((160*S,(Y-40)*S,320*S,(Y+80)*S),25,155,fill=RED,width=4*S)
        flecha(d,300,Y+62,318,Y+40,dot=False)
    elif kind=='diesmal':
        for x in (80,130,180): punto(d,x,Y,9,GR)
        punto(d,240,Y,15)
    elif kind in('oft','haeufig'):
        for x in range(60,425,40): punto(d,x,Y,9)
    elif kind=='meistens':
        for i,x in enumerate(range(60,425,40)): punto(d,x,Y,9,GR if i in (2,6) else RED)
    fin(im,f"dib/{kind}.jpg")
def oefter():
    im,d=nuevo()
    for y,n,c in ((130,3,GR),(250,9,RED)):
        d.line((40*S,y*S,430*S,y*S),fill=GR,width=4*S)
        xs=[60+i*(360/(n-1)) for i in range(n)] if n>1 else [240]
        for x in xs: punto(d,x,y,9,c)
    flecha(d,450,150,450,230,RED,4,dot=False)
    fin(im,"dib/oefter.jpg")
def barra(nombre,frac,marca=None,ok=False):
    im,d=nuevo(); x0,x1,y0,y1=70,410,150,210
    d.rectangle((x0*S,y0*S,x1*S,y1*S),fill=(255,255,255),outline=INK,width=3*S)
    if frac>0: d.rectangle(((x0+4)*S,(y0+4)*S,(x0+4+(x1-x0-8)*frac)*S,(y1-4)*S),fill=RED)
    if marca is not None:
        xm=x0+(x1-x0)*marca; d.line((xm*S,(y0-25)*S,xm*S,(y1+25)*S),fill=INK,width=4*S)
    if ok: check(d,(x0+(x1-x0)*(marca if marca else frac)),y0-55,INK,1.2)
    fin(im,f"dib/{nombre}.jpg")
def mehr():
    im,d=nuevo()
    for i in range(3): punto(d,80+(i%2)*34,150+(i//2)*34,13,INK)
    for i in range(8): punto(d,300+(i%3)*34,120+(i//3)*34,13,RED)
    flecha(d,160,170,250,170,INK,4,dot=False); fin(im,"dib/mehr.jpg")
def sehr():
    im,d=nuevo()
    for x,r,c in ((80,14,GR),(160,28,GR),(320,80,RED)): punto(d,x,260-r,r,c)
    d.line((30*S,262*S,450*S,262*S),fill=GR,width=3*S); fin(im,"dib/sehr.jpg")
def umso():
    im,d=nuevo()
    for x,h,c in ((100,50,INK),(150,50,RED),(300,120,INK),(350,120,RED)):
        d.rectangle(((x-18)*S,(280-h)*S,(x+18)*S,280*S),fill=c)
    d.line((40*S,282*S,440*S,282*S),fill=GR,width=3*S); flecha(d,190,200,260,170,GR,4,dot=False); fin(im,"dib/umso.jpg")
def igual(nombre):
    im,d=nuevo(); persona(d,170,150,True,'yo'); persona(d,310,150,True,'obj')
    d.line(((220)*S,175*S,(260)*S,175*S),fill=INK,width=5*S); d.line((240*S,155*S,240*S,195*S),fill=INK,width=5*S)
    fin(im,f"dib/{nombre}.jpg")
def jeweils():
    im,d=nuevo()
    for x in (130,240,350): persona(d,x,190,x==240,'gris'); punto(d,x,130,13)
    fin(im,"dib/jeweils.jpg")
def dia(nombre,frac):
    im,d=nuevo(); x0,x1,y0,y1=90,390,170,215
    d.rectangle((x0*S,y0*S,x1*S,y1*S),fill=(255,255,255),outline=INK,width=3*S)
    d.rectangle(((x0+4)*S,(y0+4)*S,(x0+4+(x1-x0-8)*frac)*S,(y1-4)*S),fill=RED)
    sol(d,x0,y0-50,12)
    # luna
    mx,my=x1,y0-50; d.ellipse(((mx-16)*S,(my-16)*S,(mx+16)*S,(my+16)*S),fill=INK); d.ellipse(((mx-8)*S,(my-20)*S,(mx+22)*S,(my+12)*S),fill=BG)
    fin(im,f"dib/{nombre}.jpg")
def cola(nombre,idx):
    im,d=nuevo()
    d.rectangle((420*S,90*S,440*S,280*S),fill=INK)  # mostrador / puerta al frente
    xs=[370,300,230,160,90]
    for i,x in enumerate(xs): persona(d,x,170,i%2==1,'obj' if i==idx else 'gris')
    d.line((40*S,240*S,450*S,240*S),fill=GR,width=3*S)
    fin(im,f"dib/{nombre}.jpg")
def zuletzt():
    im,d=nuevo(); f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",34*S)
    for i in range(5):
        x=70+i*85; c=RED if i==4 else GR
        d.rectangle(((x-30)*S,150*S,(x+30)*S,210*S),fill=(255,255,255),outline=c,width=4*S)
        d.text((x*S,180*S),str(i+1),font=f,fill=INK if i==4 else GR,anchor="mm")
        if i<4: d.line(((x+33)*S,180*S,(x+52)*S,180*S),fill=GR,width=3*S)
    fin(im,"dib/zuletzt.jpg")
def obere():
    im,d=nuevo()
    d.rectangle((130*S,40*S,350*S,320*S),outline=INK,width=4*S)
    for y in (120,200,280): d.line((130*S,y*S,350*S,y*S),fill=INK,width=4*S)
    for j,y in enumerate((120,200,280)):
        for k in range(4): 
            c=RED if j==0 else GR; x=160+k*50; d.rectangle(((x-14)*S,(y-50)*S,(x+14)*S,(y-2)*S),fill=c)
    fin(im,"dib/obere.jpg")
def voneinander():
    im,d=nuevo(); persona(d,130,150,False,'gris'); persona(d,350,150,True,'gris')
    flecha(d,175,165,305,165,RED,4,dot=False); flecha(d,305,200,175,200,RED,4,dot=False)
    fin(im,"dib/voneinander.jpg")
def mindestens():
    im,d=nuevo(); cx,cy,r=240,180,110
    d.ellipse(((cx-r)*S,(cy-r)*S,(cx+r)*S,(cy+r)*S),fill=BLUE,outline=(255,255,255),width=6*S)
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",110*S)
    d.text((cx*S,cy*S),"30",font=f,fill=(255,255,255),anchor="mm"); fin(im,"dib/mindestens.jpg")
if __name__=="__main__":
    for k in ['spaeter','nachher','vorher','zurzeit','nun','mittlerweile','inzwischen','danach','irgendwann','jederzeit','jemals','laengst','seitdem','schon','wieder','diesmal','oft','haeufig','meistens']: tl(k)
    oefter(); mehr(); sehr(); umso(); igual('auch'); igual('ebenfalls'); jeweils()
    barra('fast',0.88,1.0); barra('genug',0.75,0.75,True); barra('ausreichen',0.75,0.75,True); barra('genuegen',0.75,0.75,True)
    barra('ziemlich',0.7); barra('voellig',1.0); barra('wenigstens',0.2,0.2,True); barra('zumindest',0.2,0.2,True)
    dia('halbtags',0.5); dia('vollzeit',1.0); cola('vorne',0); cola('hinten',4); zuletzt(); obere(); voneinander(); mindestens()

def extra_d():
    im,d=nuevo()
    for i in range(4): d.rectangle(((70+i*55)*S,150*S,(110+i*55)*S,210*S),fill=GR)
    d.rectangle((350*S,150*S,400*S,210*S),fill=RED); d.line((330*S,120*S,330*S,240*S),fill=INK,width=3*S)
    fin(im,"dib/extra.jpg")
def pauschal_d():
    im,d=nuevo(); f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",30*S)
    for i in range(5): d.rectangle(((70+i*72)*S,200*S,(120+i*72)*S,260*S),fill=GR)
    d.line((70*S,180*S,410*S,180*S),fill=RED,width=5*S)
    for x in (70,410): d.line((x*S,180*S,x*S,195*S),fill=RED,width=5*S)
    d.line((240*S,180*S,240*S,140*S),fill=RED,width=4*S)
    d.polygon([(190*S,140*S),(290*S,140*S),(305*S,110*S),(290*S,80*S),(190*S,80*S)],fill=RED)
    d.ellipse((275*S,103*S,285*S,113*S),fill=BG)
    d.text((235*S,110*S),"€",font=f,fill=(255,255,255),anchor="mm"); fin(im,"dib/pauschal.jpg")
def unbedingt_d():
    im,d=nuevo(); cx=240
    d.polygon([(cx*S,50*S),((cx-130)*S,280*S),((cx+130)*S,280*S)],fill=RED)
    d.polygon([(cx*S,92*S),((cx-95)*S,258*S),((cx+95)*S,258*S)],fill=(255,255,255))
    d.rounded_rectangle(((cx-10)*S,130*S,(cx+10)*S,210*S),radius=6*S,fill=INK); d.ellipse(((cx-11)*S,222*S,(cx+11)*S,244*S),fill=INK)
    fin(im,"dib/unbedingt.jpg")
def eindeutig_d():
    im,d=nuevo()
    d.rectangle((228*S,150*S,244*S,320*S),fill=INK)
    d.polygon([(90*S,90*S),(330*S,90*S),(400*S,140*S),(330*S,190*S),(90*S,190*S)],fill=RED)
    fin(im,"dib/eindeutig.jpg")
def sogar_d():
    im,d=nuevo(); d.line((60*S,120*S,420*S,120*S),fill=INK,width=3*S)
    for i,h in enumerate((60,90,120,150)): d.rectangle(((80+i*70)*S,(280-h)*S,(120+i*70)*S,280*S),fill=GR)
    d.rectangle((360*S,90*S,400*S,280*S),fill=RED); d.line((60*S,282*S,430*S,282*S),fill=GR,width=3*S)
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",60*S); d.text((380*S,55*S),"!",font=f,fill=RED,anchor="mm")
    fin(im,"dib/sogar.jpg")
def stossen_d():
    im,d=nuevo()
    d.rectangle((60*S,70*S,420*S,100*S),fill=INK)
    persona(d,240,130,False,'obj')
    for a in range(200,341,28):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        d.line(((240+c*28)*S,(112+s*28)*S,(240+c*48)*S,(112+s*48)*S),fill=RED,width=4*S)
    d.line((40*S,190*S,440*S,190*S),fill=GR,width=3*S)
    fin(im,"dib/stossen.jpg")
def sozial_d():
    im,d=nuevo()
    persona(d,150,140,True,'obj'); persona(d,290,140,False,'gris'); persona(d,350,170,True,'gris',True)
    d.line((172*S,175*S,268*S,175*S),fill=RED,width=4*S)
    # casa al fondo
    d.polygon([(380*S,60*S),(440*S,60*S),(440*S,110*S),(380*S,110*S)],outline=GR,width=3*S)
    d.polygon([(370*S,62*S),(410*S,30*S),(450*S,62*S)],outline=GR,width=3*S)
    d.line((40*S,215*S,440*S,215*S),fill=GR,width=3*S)
    fin(im,"dib/sozial.jpg")
for fn in (extra_d,pauschal_d,unbedingt_d,eindeutig_d,sogar_d,stossen_d,sozial_d): fn()
