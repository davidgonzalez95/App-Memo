import numpy as np, wave
exec(open('sonidos.py').read().split("a=np.zeros")[0])
def modo(f,dec,amp,d=0.25):
    tt=t(d); return amp*np.sin(2*np.pi*f*tt)*np.exp(-tt*dec)
def snap(fuerza=1.0, tono=1.0):
    d=0.25; tt=t(d); n=rng.standard_normal(len(tt))
    trans=(n-lp(n,0.5))*np.exp(-tt*900)*0.9          # chasquido seco
    cuerpo=modo(1850*tono,60,0.45)+modo(3100*tono,110,0.25)+modo(900*tono,50,0.35)  # plástico
    golpe=modo(240,30,0.6*fuerza)+modo(480,45,0.3*fuerza)*np.minimum(1,tt/0.002)  # "thunk" grave del imán
    s=trans+cuerpo+golpe
    return fuerza*s
def sube(d=0.14,amp=0.12):  # aire breve antes del clic
    tt=t(d); n=rng.standard_normal(len(tt)); s=lp(n,0.12)-lp(n,0.02)
    return amp*s*(tt/d)**2*4
def save(name,buf):
    # más presencia en altavoces de móvil: compresión suave y volumen alto
    buf=buf/np.max(np.abs(buf)); buf=np.tanh(4*buf)/np.tanh(4); buf*=0.95
    buf[-int(0.03*SR):]*=np.linspace(1,0,int(0.03*SR))
    with wave.open(name,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((buf*32767).astype(np.int16).tobytes())
out='/mnt/project-files/movil/memo-sonidos/'
a=np.zeros(int(SR*0.4)); place(a,sube(),0); place(a,snap(0.6,1.15),0.14)
save(out+'iman-abre.wav',a)
c=np.zeros(int(SR*0.4)); place(c,sube(0.1,0.1),0); place(c,snap(1.0,1.0),0.1)
save(out+'iman-cierra.wav',c)
# cierre sin aire previo: el clic va al principio para que coincida con el instante en que se juntan
c=np.zeros(int(SR*0.3)); place(c,snap(1.0,1.0),0.003)
save(out+'iman-cierra.wav',c)
# giro: un "fuiiu" de aire que sube y baja durante la vuelta y un clic ligero al acabar
d=0.78; tt=t(d); n=rng.standard_normal(len(tt))
env=np.sin(np.pi*np.clip(tt/0.7,0,1))**2
ag=np.zeros(len(tt)); s1=lp(n,0.05); s2=lp(n,0.25)
mix=(0.5+0.5*np.sin(np.pi*np.clip(tt/0.7,0,1)))
ag=(s2-s1)*mix+(s1-lp(n,0.01))*(1-mix)
g=np.zeros(int(SR*0.95)); place(g,0.5*ag*env*3,0.0); place(g,snap(0.45,1.3),0.74)
save(out+'iman-giro.wav',g)
