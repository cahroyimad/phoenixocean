import numpy as np, wave
SR=48000; D=15.0; N=int(SR*D); t=np.arange(N)/SR
rng=np.random.default_rng(3)
def env(a,r,start,dur):
    e=np.zeros(N); i0=int(start*SR); i1=min(N,int((start+dur)*SR))
    x=np.arange(i1-i0)/SR
    e[i0:i1]=np.minimum(1,x/a)*np.minimum(1,(dur-x)/r)
    return np.clip(e,0,1)
def lp(x,k):  # simple one-pole low-pass
    y=np.empty_like(x); acc=0.0
    a=k
    for i in range(len(x)): acc+=a*(x[i]-acc); y[i]=acc
    return y
hz=lambda m:440*2**((m-69)/12)
# enigmatic sky pad: Dm(add9) -> Bbmaj7 -> Gm9 -> A sus
chords=[[50,57,62,64,69],[46,53,57,62,65],[43,50,58,62,69],[45,52,57,62,64]]
pad=np.zeros(N)
for ci,ch in enumerate(chords):
    st=ci*3.75-0.6; du=3.75+1.6
    if st<0: du+=st; st=0
    e=env(1.4,1.6,st,du)
    for m in ch:
        f=hz(m)
        for det in (-0.12,0.0,0.13):
            pad+=e*np.sin(2*np.pi*(f*(1+det/100))*t+rng.random()*6)*(0.5 if m<52 else 0.32)
pad*=0.06*(0.85+0.15*np.sin(2*np.pi*0.18*t))
# ocean: filtered noise with slow swells
n=rng.standard_normal(N)
oc=np.convolve(n,np.ones(160)/160,mode='same')
oc=oc*(0.55+0.45*np.sin(2*np.pi*0.11*t)**2)*1.1
# star chimes (soft bell)
ch=np.zeros(N)
notes=[74,76,81,79,86,88]
for i,m in enumerate(notes):
    st=0.7+i*0.45; i0=int(st*SR); L=int(2.8*SR); x=np.arange(L)/SR
    f=hz(m); s=(np.sin(2*np.pi*f*x)+0.35*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*4))*np.exp(-x*1.9)*np.minimum(1,x/0.004)
    ch[i0:i0+L]+=s[:N-i0]*0.05
# warm chime when SOC 2 lights (6.0s)
i0=int(6.0*SR);L=int(3*SR);x=np.arange(L)/SR
ch[i0:i0+L]+=(np.sin(2*np.pi*hz(81)*x)+np.sin(2*np.pi*hz(86)*x)*0.6)*np.exp(-x*1.4)*np.minimum(1,x/0.01)*0.04
# whoosh 4.3-6.0 (stars move up)
w=rng.standard_normal(N); w=np.convolve(w,np.ones(25)/25,mode='same')*env(0.9,0.8,4.2,1.9)*0.5
mix=pad+oc*0.9+ch+w*0.6
fade=np.ones(N); fade[:int(0.8*SR)]=np.linspace(0,1,int(0.8*SR)); fade[-int(1.5*SR):]=np.linspace(1,0,int(1.5*SR))
mix*=fade
mix=mix/np.max(np.abs(mix))*0.6
st=np.stack([mix,np.roll(mix,int(0.011*SR))*0.95],1)
with wave.open('music.wav','wb') as f:
    f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR)
    f.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
