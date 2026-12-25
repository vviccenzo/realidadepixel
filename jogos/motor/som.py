"""som.py PASTA: sintetiza efeitos (eventos.json) e trilha, mistura com a voz e junta ao vídeo -> PASTA/final.mp4 e leve.mp4"""
import numpy as np,json,sys,subprocess,wave
P=sys.argv[1]; SR=48000; D=json.load(open(f'{P}/tempos.json')); E=json.load(open(f'{P}/eventos.json')); N=int(D['d']*SR); rng=np.random.default_rng(7)
def le(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32).astype(float); return np.pad(x,(0,max(0,N-len(x))))[:N]
def filt(x,lo=None,hi=None):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); g=np.ones_like(f)
    if lo: g*=1/(1+(lo/np.maximum(f,1))**4)
    if hi: g*=1/(1+(f/hi)**4)
    return np.fft.irfft(F*g,len(x))
tt=lambda d:np.arange(int(d*SR))/SR
rd=lambda d:rng.standard_normal(int(d*SR))
ex=lambda d,k:np.exp(-tt(d)*k)
def tom(f,d,k,forma='sq'):
    p=tt(d)*f%1; w={'sq':np.where(p<.5,1,-1)*.6,'tri':4*abs(p-.5)-1,'sin':np.sin(2*np.pi*p)}[forma]; return w*ex(d,k)*np.minimum(1,tt(d)/.003)
def desce(a,b,d,k): t=tt(d); f=b+(a-b)*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*k)
def eco(x,n=3,at=.11,g=.35):
    y=np.zeros(len(x)+int(n*at*SR)); 
    for i in range(n+1): k=int(i*at*SR); y[k:k+len(x)]+=filt(x,None,9000/(i+1))*g**i
    return y
def sfx(n,a=0):
    if n=='passo': return .30*(filt(rd(.13),180,2600)*ex(.13,38)+.8*desce(120,60,.13,30))*(1 if a else .85)+0
    if n=='tiro': return .85*eco(filt(rd(.3),90,7500)*ex(.3,24)*1.0+1.2*desce(190,48,.3,14),3,.09,.3)
    if n=='tiro_longe': return .8*eco(filt(rd(.45),70,3800)*ex(.45,13)+1.1*desce(150,42,.45,9),4,.13,.42)
    if n=='impacto': return .7*(desce(110,38,.4,10)+.4*filt(rd(.4),None,900)*ex(.4,18))
    if n=='zumbido': return .05*np.sin(2*np.pi*3100*tt(1.1))*ex(1.1,2.6)
    if n=='troca': return .16*filt(rd(.22),500,5200)*np.sin(np.pi*tt(.22)/.22)**2
    if n=='puxa': d=.8;t=tt(d); return .2*filt(rd(d),250,2600)*np.sin(np.pi*t/d)**2+.10*np.sin(2*np.pi*np.cumsum(420-260*t/d)/SR)*np.sin(np.pi*t/d)
    if n=='abre': return .12*np.concatenate([tom(520,.05,20),tom(780,.05,20),tom(1040,.12,18)])
    if n=='bip': return .13*tom(1180,.12,22,'tri')
    if n=='bip2': return .13*np.concatenate([tom(700,.07,18,'tri'),tom(700,.12,20,'tri')])
    if n=='alerta': return .17*np.concatenate([tom(880,.06,12),tom(1320,.18,13)])
    if n=='trava': return .17*(np.pad(tom(240,.05,40),(0,int(.05*SR)))+np.pad(filt(rd(.03),1500)*ex(.03,90)*.7,(int(.05*SR),int(.02*SR)))[:int(.1*SR)])
    if n=='capsula': return .07*np.concatenate([tom(4200+rng.random()*500,.05,60,'sin'),np.zeros(int(.05*SR)),.6*tom(4700,.06,60,'sin')])
    if n=='abate': return .2*np.concatenate([tom(660,.06,14),tom(990,.07,14),tom(1320,.22,12)])
    if n=='queda': return .4*(desce(90,40,.3,14)+.5*filt(rd(.3),120,1400)*ex(.3,20))
    if n=='conta': return .16*tom([392,494,659][int(a)],.22,12)
    if n=='pino': return .14*np.concatenate([tom(2600,.04,50,'sin'),np.zeros(int(.03*SR)),tom(3400,.07,45,'sin')])
    if n=='quica': return .22*(tom(900,.07,45,'tri')+.6*np.pad(filt(rd(.03),800)*ex(.03,80),(0,int(.04*SR)))[:int(.07*SR)])
    if n=='luz': return .6*eco(filt(rd(.35),300,9000)*ex(.35,16)+.8*desce(260,60,.35,12),3,.1,.3)
    if n=='alvo': return .14*tom(988,.12,16)
    met=lambda f,d,k:tom(f,d,k,'sin')+.6*tom(f*1.51,d,k*1.3,'sin')+.4*tom(f*2.76,d,k*1.8,'sin')
    if n=='solta': return .16*np.concatenate([filt(rd(.02),1800)*ex(.02,120)+tom(1900,.02,90,'sin'),filt(rd(.13),700,5000)*np.sin(np.pi*tt(.13)/.13)*.5])
    if n=='encaixa': return .30*(desce(210,90,.12,34)+.7*filt(rd(.12),900,6500)*ex(.12,55)+.3*met(1250,.12,38))
    if n=='ferrolho': return .24*np.concatenate([filt(rd(.09),1100,7000)*np.sin(np.pi*tt(.09)/.09),(desce(260,110,.12,34)+filt(rd(.12),1500,8000)*ex(.12,60)+.3*met(1700,.12,34))])
    if n=='seco': return .22*(filt(rd(.05),2200)*ex(.05,110)+tom(1400,.05,80,'sin'))
    if n=='lata': return .26*eco(met(410,.4,11)+.5*filt(rd(.4),400,4000)*ex(.4,26)+.6*desce(150,70,.4,20),2,.07,.3)
    if n=='moedas': return .06*sum(np.pad(tom(2600+rng.random()*1900,.05,55,'sin'),(int(k*.055*SR),int((13-k)*.055*SR))) for k in range(14))
    raise SystemExit('efeito desconhecido '+n)
def poe(B,t,x): i=int(t*SR); x=x[:max(0,N-i)]; B[i:i+len(x)]+=x
voz=filt(le(f'{P}/voz.wav'),75); voz/=np.sqrt(np.mean(voz[abs(voz)>.02]**2)); voz*=.16
FX=np.zeros(N); [poe(FX,e[0],sfx(e[1],*e[2:])) for e in E]
# trilha: 112 BPM, grave pulsado, chimbal e uma nota que muda por trecho
M=np.zeros(N); b=60/112; t=0; k=0; B=D['b']+[D['d']]; notas=[45,45,43,48,41,45,45]; 
hz=lambda m:440*2**((m-69)/12)
while t<D['d']-.05:
    s=max(i for i in range(len(D['b'])) if D['b'][i]<=t+.01); n=notas[s%len(notas)]; forte=s%3==0 or s==len(D['b'])-1
    if k%2==0: poe(M,t,.55*desce(130,46,.2,17)*(1 if k%8 in(0,4) or forte else .6))
    if k%2==1 or forte: poe(M,t,.085*filt(rd(.05),6500)*ex(.05,80))
    if k%8==4: poe(M,t,.16*filt(rd(.14),900,6000)*ex(.14,28))
    if k%4!=3: poe(M,t,.24*filt(tom(hz(n+(12 if k%8==6 else 0)),b*.46,7),40,900))
    if s!=1 and k%8 in(0,3,5): poe(M,t,.05*filt(tom(hz(n+24+[0,7,10,12][k//2%4]),.24,9),300,3000))
    t+=b/2; k+=1
M+=.012*filt(rng.standard_normal(N),120,700)*(1+.4*np.sin(2*np.pi*np.arange(N)/SR*.13))
env=np.sqrt(np.convolve(voz**2,np.ones(4800)/4800,'same')); duck=1-.45*np.clip(env/.08,0,1)
j=np.ones(N); i=int((B[0]+1.12)*SR); j[i:i+int(1.1*SR)]=.25; M*=np.convolve(j,np.ones(2400)/2400,'same')
f=int(.12*SR); M[-f:]*=np.linspace(1,.3,f)
rms=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); M*=10**((rms(voz)-15-rms(M))/20)
x=voz+M*duck+FX*.55*(1-.25*np.clip(env/.1,0,1)); x=np.tanh(x*1.1)/1.1
(P2:=wave.open(f'{P}/mix.wav','wb')).setparams((1,2,SR,0,'NONE','')); P2.writeframes((np.clip(x/max(1,abs(x).max()/.98),-1,1)*32767).astype('<i2').tobytes()); P2.close()
def med(f): 
    s=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','loudnorm=I=-14:TP=-1.6:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; return json.loads(s[s.rindex('{'):])
m=med(f'{P}/mix.wav'); ln=f"loudnorm=I=-14:TP=-1.6:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{P}/mudo.mp4','-i',f'{P}/mix.wav','-af',ln,'-ar','48000','-ac','2','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{P}/final.mp4'],check=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{P}/final.mp4','-c:v','libx264','-preset','medium','-crf','21','-c:a','copy','-movflags','+faststart',f'{P}/leve.mp4'],check=True)
q=med(f'{P}/leve.mp4'); print('LUFS',q['input_i'],'pico',q['input_tp'],'voz-trilha',round(rms(voz)-rms(M*duck),1),'dB')
import os; sys.exit(subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../tools/portoes/portao.py'),P,'final']).returncode)
