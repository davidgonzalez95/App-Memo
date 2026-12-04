import numpy as np, wave
exec(open('iman.py').read().split("out='/mnt")[0])
def barrido(d,desde,hasta,env):
    # aire filtrado cuyo brillo va de 'desde' a 'hasta' (0..1): sube = se acerca, baja = se aleja
    tt=t(d); n=rng.standard_normal(len(tt)); y=np.zeros(len(tt)); s1=s2=0
    for i in range(len(tt)):
        k=i/len(tt); a=0.03+0.35*(desde+(hasta-desde)*k)
        s1+=a*(n[i]-s1); s2+=0.02*(s1-s2); y[i]=s1-s2
    return y*env
out='/mnt/project-files/movil/memo-sonidos/'
# ABRIR (dura como el abanico, 0,65 s): primero se suelta (clic ligero) y luego las cartas se alejan: aire que se apaga
d=0.62; tt=t(d)
a=np.zeros(int(SR*0.7))
place(a,snap(0.55,1.25),0.0)
place(a,0.9*barrido(d,0.9,0.15,np.minimum(1,tt/0.03)*np.exp(-tt*5.5)),0.02)
save(out+'v3-abre.wav',a)
# CERRAR (0,52 s): las cartas se acercan (aire que crece y sube) y al juntarse, clic firme
d=0.5; tt=t(d)
c=np.zeros(int(SR*0.8))
place(c,0.9*barrido(d,0.15,0.9,(tt/d)**2.2),0.0)
place(c,snap(1.0,1.0),0.5)
save(out+'v3-cierra.wav',c)
# GIRO (0,76 s): un "fuu" que acompaña la vuelta y un toque ligero al acabar
d=0.74; tt=t(d)
g=np.zeros(int(SR*0.95))
place(g,0.7*barrido(d,0.3,0.8,np.sin(np.pi*tt/d)**2),0.0)
place(g,snap(0.4,1.35),0.74)
save(out+'v3-giro.wav',g)
