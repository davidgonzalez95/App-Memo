import numpy as np, wave
exec(open('sonidos3.py').read().split('# ABRIR')[0])
out='/mnt/project-files/movil/memo-sonidos/'
def corto(x,d=0.3):
    b=np.zeros(int(SR*d)); place(b,x,0.0); return b
save(out+'v4-abre.wav',corto(snap(0.6,1.2)))
save(out+'v4-cierra.wav',corto(snap(1.0,1.0)))
save(out+'v4-toque.wav',corto(snap(0.4,1.35),0.25))
d=0.74; tt=t(d); g=np.zeros(int(SR*0.8)); place(g,0.7*barrido(d,0.3,0.8,np.sin(np.pi*tt/d)**2),0.0)
save(out+'v4-giro.wav',g)
