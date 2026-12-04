import numpy as np, wave
exec(open('baraja.py').read().split("out='/mnt")[0])
def desliza(d=0.075,amp=0.5,brillo=0.3,tick=True):
    # una carta deslizando sobre otra: "shk" corto de papel y un leve toque del borde al pararse
    tt=t(d); n=rng.standard_normal(len(tt))
    s=bp(n,0.05,brillo)
    env=np.minimum(1,tt/0.012)**1.5*np.exp(-np.maximum(0,tt-0.02)*55)
    sig=amp*s*env*3
    if tick:
        k=flick(amp=amp*0.6,d=0.015,brillo=brillo+0.1)
        out=np.zeros(len(sig)+len(k)); out[:len(sig)]+=sig; out[int(0.05*SR):int(0.05*SR)+len(k)]+=k
        return out
    return sig
out='/mnt/project-files/movil/memo-sonidos/'
a=np.zeros(int(SR*0.45))
for i,(tm,b,am) in enumerate([(0.0,0.26,0.45),(0.09,0.30,0.5),(0.18,0.34,0.55)]): place(a,desliza(amp=am,brillo=b),tm)
save(out+'tres-abre.wav',a)
c=np.zeros(int(SR*0.45))
for i,(tm,b,am) in enumerate([(0.0,0.34,0.45),(0.06,0.30,0.45),(0.12,0.26,0.45)]): place(c,desliza(amp=am,brillo=b,tick=False),tm)
place(c,toc(0.55,170,0.07),0.22)
save(out+'tres-cierra.wav',c)
