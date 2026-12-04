import numpy as np, wave
SR=44100
rng=np.random.default_rng(7)
def t(d): return np.arange(int(SR*d))/SR
def place(buf,sig,at):
    i=int(at*SR); buf[i:i+len(sig)]+=sig[:max(0,len(buf)-i)]
def lp(x,a):  # one-pole lowpass
    y=np.zeros_like(x); s=0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
def click(f=2200,d=0.03,amp=0.5):
    tt=t(d); n=rng.standard_normal(len(tt))
    hp=n-lp(n,0.25)
    env=np.exp(-tt*220)
    return amp*(0.6*hp*env+0.5*np.sin(2*np.pi*f*tt)*np.exp(-tt*160))
def chime(f,d=0.45,amp=0.35):
    tt=t(d)
    env=np.minimum(1,tt/0.004)*np.exp(-tt*9)
    s=np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*6)+0.08*np.sin(2*np.pi*3.01*f*tt)
    return amp*env*s
def swoosh(d=0.2,amp=0.25):
    tt=t(d); n=rng.standard_normal(len(tt))
    b=lp(n,0.08)-lp(n,0.01)
    env=np.sin(np.pi*tt/d)**2
    return amp*b*env*4
def save(name,buf):
    buf=buf/np.max(np.abs(buf))*0.8
    # fundido de salida
    buf[-int(0.03*SR):]*=np.linspace(1,0,int(0.03*SR))
    with wave.open(name,'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((buf*32767).astype(np.int16).tobytes())
a=np.zeros(int(SR*0.8))
place(a,swoosh(),0.0); place(a,click(2400),0.17); place(a,chime(1318.5),0.19); place(a,chime(1760,amp=0.3),0.27)
save('abre.wav',a)
c=np.zeros(int(SR*0.85))
place(c,click(1500,amp=0.6),0.0); place(c,click(1200,amp=0.35),0.035); place(c,chime(1046.5,amp=0.3),0.16); place(c,chime(1568,amp=0.32),0.24); place(c,chime(2093,amp=0.15),0.32)
save('cierra.wav',c)
