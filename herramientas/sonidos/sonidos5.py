import numpy as np, wave
exec(open('sonidos3.py').read().split('# ABRIR')[0])
out='/mnt/project-files/movil/memo-sonidos/'
# ENTRADA: empieza cuando la carta blanca empieza a subir (480 ms).
# La carta sigue f(t)=1-5(1-t)^4+4(1-t)^5: su velocidad es t(1-t)^3, máxima al 25 % (120 ms).
# El aire sigue esa misma velocidad (volumen y brillo), así el pico del sonido es el pico del movimiento.
D=0.48; tt=t(D); u=tt/D
vel=u*(1-u)**3; vel/=vel.max()
n=rng.standard_normal(len(tt)); y=np.zeros(len(tt)); s1=s2=0
for i in range(len(tt)):
    a=0.03+0.33*vel[i]; s1+=a*(n[i]-s1); s2+=0.02*(s1-s2); y[i]=s1-s2
fuu=y*vel
a=np.zeros(int(SR*1.25))
place(a,1.0*fuu,0.0)
# 540 ms: el abanico se abre: clic ligero y aire que se aleja
d=0.62; t2=t(d)
place(a,0.55*snap(0.5,1.25),0.54)
place(a,0.5*barrido(d,0.8,0.15,np.minimum(1,t2/0.03)*np.exp(-t2*5.5)),0.56)
save(out+'v5-entrada.wav',a)
