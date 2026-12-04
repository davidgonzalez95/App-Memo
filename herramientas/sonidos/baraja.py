import numpy as np, wave
exec(open('sonidos.py').read().split("a=np.zeros")[0])
def bp(n,lo,hi):  # paso banda con dos filtros de un polo
    return lp(n,hi)-lp(n,lo)
def flick(amp=0.5,d=0.022,brillo=0.35):
    tt=t(d); n=rng.standard_normal(len(tt))
    s=bp(n,0.04,brillo)
    env=np.minimum(1,tt/0.0015)*np.exp(-tt*170)
    return amp*s*env*3
def toc(amp=0.8,f=140,d=0.09):  # golpe de la baraja contra la mesa/mano
    tt=t(d); n=rng.standard_normal(len(tt))
    cuerpo=np.sin(2*np.pi*f*tt)*np.exp(-tt*55)
    papel=bp(n,0.02,0.25)*np.exp(-tt*90)*2.5
    return amp*(0.7*cuerpo+papel)
out='/mnt/project-files/movil/memo-sonidos/'
# Abrir en abanico: cartas que se deslizan y pasan una tras otra (frrrt), acelerando y con un deslizamiento debajo
a=np.zeros(int(SR*0.55))
place(a,swoosh(0.28,0.10),0.0)
tm=0.03
for i in range(14):
    place(a,flick(amp=0.35+0.25*np.sin(np.pi*i/13),brillo=0.3+0.02*(i%3)),tm)
    tm+=0.026-0.0008*i
save(out+'baraja-abre.wav',a)
# Cerrar: las cartas se juntan (frrt corto) y se cuadran con dos golpecitos
c=np.zeros(int(SR*0.55))
tm=0.0
for i in range(8):
    place(c,flick(amp=0.3+0.03*i,brillo=0.33),tm); tm+=0.018+0.002*i
place(c,toc(0.9,150),tm+0.03)
place(c,toc(0.55,170),tm+0.15)
save(out+'baraja-cierra.wav',c)
import shutil
