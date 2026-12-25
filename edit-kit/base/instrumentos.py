"""trilha original, 120 BPM: 1 batida = 15 quadros exatos a 30 fps. Drop em 4.0 s, virada 8.0, silencio 10.0, volta 12.0"""
import numpy as np,wave
from scipy.signal import butter,sosfilt
R=48000;D=14.;n=int(R*D);t=np.arange(n)/R;L=np.zeros(n);Rr=np.zeros(n);rg=np.random.default_rng(7)
def add(x,at,g=1.,pan=0.):
    i=int(at*R);x=x[:max(0,n-i)];L[i:i+len(x)]+=x*g*min(1,1-pan);Rr[i:i+len(x)]+=x*g*min(1,1+pan)
T=lambda d:np.arange(int(d*R))/R
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def lp(x,a): return sosfilt(butter(3,a,'low',fs=R,output='sos'),x)
def hp(x,a): return sosfilt(butter(3,a,'high',fs=R,output='sos'),x)
N=lambda d:rg.uniform(-1,1,int(d*R)); f=lambda m:440*2**((m-69)/12)
def kick(g=1): q=T(.34);return np.tanh(2.4*np.sin(2*np.pi*(48*q+34*(1-np.exp(-q*34))/10*1.6))*np.exp(-q*9))*g
def clap(): q=T(.22);return bp(N(.22),900,5200)*(np.exp(-q*22)+.6*np.exp(-np.abs(q-.012)*300)+.5*np.exp(-np.abs(q-.024)*300))
def hat(o=0): q=T(.12 if o else .045);return hp(N(len(q)/R),7500)[:len(q)]*np.exp(-q*(26 if o else 90))
def bass(m,d): q=T(d);w=2*np.pi*f(m)*q;x=np.sin(w)+.5*np.sin(2*w)+.3*np.sign(np.sin(w));return lp(np.tanh(2.6*x),1500)*np.minimum(1,q*200)*np.exp(-q*2.2)*np.minimum(1,(d-q)*60)
def bell(m,d=.3): q=T(d);a=f(m);x=np.sign(np.sin(2*np.pi*a*q))+.8*np.sign(np.sin(2*np.pi*a*1.483*q));return bp(np.tanh(1.5*x),600,7000)*np.exp(-q*11)*np.minimum(1,q*900)
def saw(m,d,det=.006): q=T(d);return sum(2*((f(m)*(1+k*det)*q)%1)-1 for k in(-1,0,1))/3
def riser(d): q=T(d);z=N(d);o=np.zeros_like(z);K=24
for_=None
def rise(d):
    z=N(d);k=24;s=len(z)//k;o=np.zeros_like(z)
    for i in range(k): a=300*(2**(i/k*4.2)); y=bp(z,a,a*1.9);o[i*s:(i+1)*s]=y[i*s:(i+1)*s]
    q=T(d);return (o*2.2+.35*np.sin(2*np.pi*np.cumsum(120*2**(q/d*3))/R))*(q/d)**2
def boom(d=1.6): q=T(d);return np.tanh(3*np.sin(2*np.pi*(34*q+60*(1-np.exp(-q*12))/12))*np.exp(-q*2.6))+.5*lp(N(d),2600)*np.exp(-q*7)
def zap(d=.35): q=T(d);return hp(N(d)*(rg.random(len(q))<.12),1500)*np.exp(-q*7)+.4*np.sign(np.sin(2*np.pi*(120+30*np.sin(q*90))*q))*np.exp(-q*9)
def whoosh(d=.3): q=T(d);return bp(N(d),500,4500)*np.sin(np.pi*q/d)**2
CH=[(45,[57,60,64,67]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])]   # Am F C G
def pad(i,at,d,c,g):
    x=lp(sum(saw(m,d) for m in CH[i][1]),c);q=T(d);add(x*np.minimum(1,q*3)*np.minimum(1,(d-q)*8),at,g,-.25);add(np.roll(x,400)*np.minimum(1,q*3)*np.minimum(1,(d-q)*8),at,g,.25)
mel=[76,None,76,79,None,76,74,72,  69,None,72,74,None,72,69,67]; mel2=[81,None,79,76,None,79,81,84,  83,None,79,76,79,None,74,71]
# subida
