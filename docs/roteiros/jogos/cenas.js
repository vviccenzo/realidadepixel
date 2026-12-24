/* Esboços animados: cada cena é uma função do tempo t (segundos), numa tela de 270 x 480. */
const AW=270,AH=480,INK='#17122b';
let c,D;                                   // contexto e dados da cena atual
const cl=x=>Math.min(1,Math.max(0,x)),ez=x=>{x=cl(x);return x*x*(3-2*x)},mix=(a,b,u)=>a+(b-a)*u,PI=Math.PI;
const R=(x,y,w,h,k)=>{c.fillStyle=k;c.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))};
const disco=(x,y,r,k)=>{c.fillStyle=k;for(let j=-r;j<=r;j++){const w=Math.round(Math.sqrt(r*r-j*j));c.fillRect(Math.round(x)-w,Math.round(y)+j,w*2+1,1)}};
const linha=(x0,y0,x1,y1,k,e=2,vao=0)=>{const n=Math.ceil(Math.hypot(x1-x0,y1-y0)/e);c.fillStyle=k;for(let i=0;i<=n;i++)if(!vao||i%(vao*2)<vao)c.fillRect(Math.round(x0+(x1-x0)*i/n-e/2),Math.round(y0+(y1-y0)*i/n-e/2),e,e)};
const larg=(s,q)=>[...s].reduce((a,g)=>a+((FONTE[g]||FONTE['?']).w+1)*q,0)-q;
function T(s,x,y,q=1,k='#fff',al='c',borda=true){s=s.toUpperCase();const w=larg(s,q);x=Math.round(al=='c'?x-w/2:al=='r'?x-w:x);y=Math.round(y);
  const f=(dx,dy,k)=>{c.fillStyle=k;let X=x+dx;for(const g of s){const G=FONTE[g]||FONTE['?'];for(const[a,b]of G.px)c.fillRect(X+a*q,y+dy+b*q,q,q);X+=(G.w+1)*q}};
  if(borda)for(const[a,b]of[[-1,0],[1,0],[0,-1],[0,1],[1,1],[-1,-1],[1,-1],[-1,1]])f(a*Math.min(q,2),b*Math.min(q,2),INK);f(0,0,k)}
const placa=(s,x,y,q,k,f=INK)=>{const w=larg(s.toUpperCase(),q);R(x-w/2-6,y-5,w+12,7*q+10,INK);R(x-w/2-5,y-4,w+10,7*q+8,f);T(s,x,y,q,k,'c',false)};
/* personagem do canal, desenhado pelo motor; x = centro dos pés, y = chão */
function H(p,x,y,k=.6,vira=false,al=1){const s=REMO[p];if(!s||!IMG.complete)return;c.save();c.globalAlpha=al;c.translate(Math.round(x),Math.round(y));c.scale(vira?-k:k,k);c.drawImage(IMG,s[0],0,s[3],s[4],s[1],s[2],s[3],s[4]);c.restore()}
const corre=(x,y,t,k,v)=>H('corre'+(Math.floor(t*13)%8),x,y,k,v);
const seta=(x,y,k,s=1)=>{for(let i=0;i<7;i++)R(x+i*2*s,y-(6-i)*s,2*s,(6-i)*2*s+2,k);R(x-14*s,y-3*s,14*s,7*s,k)};
const ok=(x,y,k)=>{linha(x-7,y,x-2,y+6,k,4);linha(x-2,y+6,x+9,y-7,k,4)},xis=(x,y,k)=>{linha(x-7,y-7,x+7,y+7,k,4);linha(x+7,y-7,x-7,y+7,k,4)};
const ceu=(a,b,y0=0,y1=AH,n=9)=>{const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),A=p(a),B=p(b);for(let i=0;i<n;i++){const u=i/(n-1);R(0,y0+(y1-y0)*i/n,AW,(y1-y0)/n+1,`rgb(${A.map((v,j)=>Math.round(mix(v,B[j],u)))})`)}};
const nuvem=(x,y,k='#fff',k2='#d8ecff')=>{R(x,y+8,44,8,k);R(x+8,y,16,10,k);R(x+22,y+4,14,6,k);R(x,y+13,44,3,k2)};
const morro=(x,y,r,k,k2)=>{for(let j=0;j<r;j+=2){const w=Math.sqrt(1-(1-j/r)**2)*r*1.3;R(x-w,y-r+j,w*2,2,k);R(x-w,y-r+j,Math.max(4,w*.3),2,k2)}};
const pisca=(t,f=3)=>Math.floor(t*f)%2;
function treme(u,f=4){if(u>=0&&u<.3)c.translate(Math.round(Math.sin(u*90)*f*(1-u/.3)),Math.round(Math.cos(u*70)*f*(1-u/.3)))}

/* ---------- 1. Celeste: tempo do coiote ---------- */
function montanha(d=0){ceu('#2b3a7a','#e79ab0',0,330);R(0,330,AW,150,'#2a2348');for(let i=0;i<26;i++){const x=(i*47)%AW,y=344+(i*31)%130;R(x,y,14,3,'#3a3160');R(x+5,y+3,7,5,'#332b56')}for(let i=0;i<34;i++)R((i*83+7)%AW,(i*47)%190,(i%5?1:2),(i%5?1:2),'#fff');
  for(let k=0;k<2;k++)for(let i=-1;i<5;i++){const x=i*92-(d*(.15+k*.2))%92+k*40,h=150-k*50,y=330;for(let j=0;j<h;j+=2){const w=j*.42;R(x-w,y-h+j,w*2,2,k?'#4a4f94':'#6d73b8');if(j<h*.28)R(x-w,y-h+j,w*2,2,k?'#c9cff2':'#eef0ff');R(x+w*.25,y-h+j,w*.75,2,k?'#3b3f80':'#5a60a6')}}}
const pedra=(x,y,w,h=200)=>{R(x,y,w,h,INK);R(x+1,y+1,w-2,h,'#5b4a7d');for(let j=0;j<h;j+=14)for(let i=0;i<w;i+=22){const a=x+i+((j/14)%2)*11;if(a+18<x+w)R(a+2,y+12+j,18,11,(i+j)%3?'#6b5890':'#7c69a4')}R(x,y,w,7,'#f4f7ff');for(let i=0;i<w-3;i+=9)R(x+i,y+7,5,2+(i*7)%5,'#d5def8')};
const TE=1.22,TP=1.39,CH=300;
function salto(u,ajuda){const x=40+90*u;if(u<TE)return{x,y:CH,p:null};if(!ajuda){const s=u-TE;return{x:Math.min(x,186),y:CH+480*s*s,p:'cai'}}
  if(u<TP)return{x,y:CH+1,p:null};const s=(u-TP)/.78;if(s<1)return{x,y:CH-4*64*s*(1-s),p:'pula'};return{x:Math.min(x,250),y:CH,p:'festa'}}
const corredor=(u,aj,al)=>{const s=salto(u,aj);s.p?H(s.p,s.x,s.y,.6,false,al):corre(s.x,s.y,u,.6)};
const botao=(x,y,on)=>{disco(x,y+3,13,INK);disco(x,y+(on?2:0),12,on?'#ff5a4e':'#b23a3a');T('A',x,y-4+(on?2:0),1,'#fff','c',false)};
function coiote(t,i,u,L){
  if(i==0||i==5){montanha(u*30);pedra(-4,CH,154);pedra(214,CH,70);let v=u*1.05;if(i==0){if(v>TP)v=v<TP+.75?TP:v-.75;corredor(v,true);botao(238,120,v>=TP&&v<TP+.2);if(v==TP){T('ATRASADO!',135,196,3,'#ffd23f');linha(150,CH+4,150,CH+60,'#ff5a4e',2,3)}else T('PULOU',135,70,3)}
    else{corredor(Math.min(v,TE+.02),true);T('EU PULEI!',135,70,3,'#ffd23f')}}
  if(i==1){const s=TE-.2+Math.min(u/L*1.2,1)*.37;montanha(20);c.save();c.translate(135,300);c.scale(1.9,1.9);c.translate(-157,-CH+6);pedra(-4,CH,154);corredor(s,true);linha(150,CH-34,150,CH+22,'#ff5a4e',1,3);c.restore();
    T('CÂMERA LENTA',135,60,2,'#cfe0ff');botao(232,110,s>=TP-.01);if(s>TE+.05){placa('JÁ ESTÁ NO AR',150,320,1,'#ffd23f')}}
  if(i==2){const v=Math.min(u/L*2.7,2.7);R(0,0,AW,AH,'#2a2348');[['JOGO RÍGIDO',false,-145],['CELESTE',true,15]].forEach(([n,a,dy],k)=>{c.save();c.beginPath();c.rect(0,k?190:30,AW,155);c.clip();c.translate(0,dy);montanha(0);pedra(-4,CH,154,60);pedra(214,CH,70,60);corredor(v,a);c.restore();T(n,10,k?200:40,2,'#fff','l');if(v>2.05)a?ok(244,k?208:50,'#7be36b'):xis(244,k?208:50,'#ff5a4e')});R(0,185,AW,5,INK)}
  if(i==3){montanha(20);c.save();c.translate(135,300);c.scale(1.9,1.9);c.translate(-157,-CH+6);pedra(-4,CH,154);const g=ez(u/.8);R(150,CH,18*g,6,pisca(t,5)?'#fff2b0':'#ffd23f');for(let k=0;k<4;k++)R(150+k*5,CH+7,2,3*g,'#ffd23f');corre(150+15*cl(u/L*1.2),CH,1,.6);c.restore();
    T('CHÃO DE MENTIRA',135,60,2,'#ffd23f');R(34,96,202,22,INK);R(37,99,196*cl(u/(L*.85)),16,'#ffd23f');T((.1*cl(u/(L*.85))).toFixed(2)+' S',135,104,1,'#fff')}
  if(i==4){ceu('#f6a04d','#ffe0a0',0,300);R(0,300,AW,180,'#5a2a30');for(let i=0;i<14;i++)R(112+(i*43)%150,320+(i*37)%150,20,4,'#6e3638');disco(208,86,24,'#fff3c4');for(const[x,h]of[[30,90],[120,60],[215,110]]){R(x-24,300-h,48,h,'#c65b3a');R(x-24,300-h,48,8,'#e07a4c');R(x+10,300-h,14,h,'#a5452f')}
    R(0,300,110,180,'#8a3a2a');R(0,300,110,8,'#e07a4c');for(let k=0;k<20;k++)R((k*37)%104,316+(k*23)%150,9,4,'#a5452f');
    const f=u<L*.68,x=f?Math.min(20+u*62,176):176,y=f?300:300+520*(u-L*.68)**2,m=f?Math.floor(t*12)%2:0,k='#9a6a44',k2='#d8a878';const B=(a,b,w,h,q)=>R(x+a,y+b,w,h,q);
    B(-24,-31,34,13,INK);B(-23,-30,32,11,k);B(-23,-22,32,3,k2);B(-38,-36,16,7,INK);B(-37,-35,15,5,k);B(8,-45,18,17,INK);B(9,-44,16,15,k);B(9,-55,5,12,k);B(17,-55,5,12,k);B(10,-52,3,7,k2);B(24,-37,13,8,INK);B(24,-36,12,6,k2);B(35,-37,3,3,INK);B(17,-41,5,5,'#fff');B(19,-40,2,3,INK);
    for(const[a,q]of[[-20,m],[-12,1-m],[0,m],[6,1-m]]){B(a,-19,5,q?19:13,k);B(a+(q?0:3),q?-3:-8,7,3,k2)}
    if(x>118&&f){T('?',x+20,y-78+pisca(t)*2,3,'#fff')}T('TEMPO DO',135,44,3,'#fff');T('COIOTE',135,70,3,'#ffd23f')}
}
/* ---------- 2. Super Mario Bros.: aula sem palavra ---------- */
function campo(d){ceu('#69b7ff','#c9ecff',0,300);for(let i=-1;i<4;i++){nuvem(i*110-(d*.2)%110+20,96+(i&1)*34);morro(i*130-(d*.4)%130+50,300,46+(i&1)*16,'#58b45e','#7fd070')}
  for(let i=-1;i<8;i++){const x=i*44-(d*.7)%44;disco(x+14,296,9,'#2f8a4a');disco(x+24,294,11,'#3b9c55')}
  R(0,300,AW,180,'#b5653a');R(0,300,AW,8,'#6ccc50');R(0,308,AW,3,'#3c8a34');for(let j=0;j<10;j++)for(let i=-1;i<10;i++){const x=i*32-d%32+(j&1)*16;R(x,313+j*17,30,15,'#c97a48');R(x,325+j*17,30,3,'#94502c')}}
const bicho=(x,y,t)=>{const p=pisca(t,5);R(x-14,y-22,28,16,INK);R(x-10,y-27,20,6,INK);R(x-13,y-21,26,13,'#8b4a9c');R(x-9,y-26,18,6,'#a963ba');R(x-9,y-17,6,6,'#fff');R(x+3,y-17,6,6,'#fff');R(x-7,y-15,3,4,INK);R(x+4,y-15,3,4,INK);linha(x-10,y-20,x-3,y-17,INK,2);linha(x+10,y-20,x+3,y-17,INK,2);R(x-7,y-8,14,5,'#f0d0b0');R(x-12+(p?2:0),y-4,9,5,'#4a2038');R(x+3-(p?2:0),y-4,9,5,'#4a2038')};
const cogu=(x,y)=>{R(x-11,y-20,22,11,INK);R(x-7,y-23,14,4,INK);R(x-10,y-19,20,9,'#2f7fe0');R(x-6,y-22,12,4,'#5aa4ff');R(x-3,y-21,6,6,'#fff');R(x-10,y-15,4,4,'#fff');R(x+6,y-15,4,4,'#fff');R(x-6,y-10,12,10,INK);R(x-5,y-10,10,9,'#ffe8c8');R(x-3,y-7,2,4,INK);R(x+2,y-7,2,4,INK)};
const bloco=(x,y,on,t)=>{R(x-13,y-13,26,26,INK);R(x-12,y-12,24,24,on?(pisca(t,4)?'#ffd23f':'#f2a92c'):'#9a6a44');for(const[a,b]of[[-10,-10],[7,-10],[-10,7],[7,7]])R(x+a,y+b,3,3,INK);if(on)T('?',x,y-7,2,'#fff')};
const cano=(x)=>{R(x-16,256,32,44,INK);R(x-15,258,30,42,'#2fa84f');R(x-15,258,6,42,'#7be08a');R(x+7,258,6,42,'#1d7a38');R(x-20,244,40,15,INK);R(x-19,245,38,13,'#2fa84f');R(x-19,245,7,13,'#7be08a');R(x+10,245,6,13,'#1d7a38')};
function aula(t,i,u,L){
  if(i==0){campo(0);H('parado',62,300,.62);bicho(236-u*6,300,t);const g=ez(u/.4);R(90,130,150*g,58,INK);R(92,132,150*g-4>0?150*g-4:0,54,'#fff');if(g==1){R(104,144,118,5,'#c9c4d8');R(104,156,92,5,'#c9c4d8');R(104,168,106,5,'#c9c4d8');if(u>1){linha(92,132,240,188,'#ff5a4e',5);linha(240,132,92,188,'#ff5a4e',5)}}T('SEM TUTORIAL',135,68,2,'#fff');T('NENHUM',135,96,2,'#ffd23f')}
  if(i==1){const d=Math.max(0,u-1.5)*70;campo(d);if(u<1.5){H('pensa',62,300,.62);if(pisca(t,2))for(let k=0;k<3;k++)seta(130+k*42,220,'#ffd23f')}else corre(62+Math.min(20,(u-1.5)*8),300,t,.62);T(u<1.5?'E AGORA?':'PRA LÁ!',135,72,3,u<1.5?'#fff':'#ffd23f')}
  if(i==2){campo(230);const m=L*.52;if(u<m){const x=240-u*62,p=x<96;p&&treme(u-(144/62));bicho(Math.max(x,92),300,t);H(p?'cai':'surpresa',66,300+(p?(u-2.32)**2*260:0),.62);T(p?'PERDEU':'O QUE É ISSO?',135,72,p?3:2,p?'#ff5a4e':'#fff')}
    else{const v=u-m,s=cl((v-.55)/.8);bicho(230-v*95,300,t);H(s>0&&s<1?'pula':'parado',66+s*30,300-4*70*s*(1-s),.62);T('ENTÃO PULA',135,72,3,'#ffd23f');if(s==1)ok(135,120,'#7be36b')}}
  if(i==3){campo(330);const s=cl((u-.9)/.7),h=u>1.25,bt=h?-8*Math.sin(cl((u-1.25)/.25)*PI):0;bloco(140,190+bt,!h,t);H(s>0&&s<1?'pula':'parado',138,300-4*40*s*(1-s),.62);if(h)cogu(140,185-8*cl((u-1.3)/.4));if(u>.3&&u<1.2)for(let k=0;k<8;k++){const a=k*PI/4+t;R(140+Math.cos(a)*26,190+Math.sin(a)*26,3,3,'#fff')}T('PISCOU?',135,72,3,h?'#fff':'#ffd23f');if(h)T('BATEU!',135,100,2,'#ffd23f')}
  if(i==4){campo(330);cano(240);bloco(140,190,false,t);const a=cl(u/1.3),b=cl((u-1.3)/1.4),x=b?mix(212,146,b):mix(152,212,a),g=u>2.6;if(!g)cogu(x,300-(a<.3&&!b?(1-a/.3)*100:0));if(u>1.25&&u<1.6)T('TOC',222,220,2,'#fff');const k=g?(pisca(t,9)&&u<3.2?.62:.9):.62;H(g?'festa':u>1.3?'surpresa':'parado',118,300,k);T(g?'CRESCEU!':b?'VOLTOU!':'FUGIU!',135,72,3,g?'#7be36b':'#ffd23f')}
  if(i==5){campo(420+u*40);corre(62,300,t,.62);['ANDAR','PULAR','BATER','CRESCER'].forEach((n,k)=>{if(u>.15+k*.55){const y=112+k*34;R(104,y,128,27,INK);R(106,y+2,124,23,'#fff');ok(122,y+13,'#2fa84f');T(n,140,y+7,2,INK,'l',false)}});T('4 LIÇÕES',135,66,3,'#ffd23f')}
}
/* ---------- 3. Pac-Man: o cérebro dos fantasmas ---------- */
const MAPA=['###############','#.............#','#.##.#####.##.#','#.............#','#.##.##.##.##.#','#.............#','#.#.###.###.#.#','#.............#','#.##.##.##.##.#','#.............#','#.##.#####.##.#','#.............#','###############'],CS=17,MX=8,MY=118;
const cx=a=>MX+a*CS+CS/2,cy=a=>MY+a*CS+CS/2;
function lab(t,px=99,py=99){R(0,0,AW,AH,'#0b0a24');for(let i=0;i<40;i++)R((i*71)%AW,(i*113)%AH,1,1,'#3a3a78');R(MX-3,MY-3,15*CS+6,13*CS+6,'#1a1a4c');MAPA.forEach((l,j)=>[...l].forEach((g,i)=>{const x=MX+i*CS,y=MY+j*CS;if(g=='#'){R(x,y,CS,CS,'#3b4be0');const v=(a,b)=>(MAPA[b]||'')[a]=='#';R(x+(v(i-1,j)?0:2),y+(v(i,j-1)?0:2),CS-(v(i-1,j)?0:2)-(v(i+1,j)?0:2),CS-(v(i,j-1)?0:2)-(v(i,j+1)?0:2),'#141650')}else if(!(j==py&&i<=px))R(x+7,y+7,3,3,'#ffcfa0')}))}
const pac=(a,b,t,d=0)=>{const x=cx(a),y=cy(b),m=Math.abs(Math.sin(t*11))*.8;c.save();c.translate(x,y);c.rotate(d);for(let j=-8;j<=8;j++)for(let i=-8;i<=8;i++)if(i*i+j*j<=68&&!(i>-1&&Math.abs(j)<i*m)){c.fillStyle=j>4?'#e0a818':'#ffd23f';c.fillRect(i,j,1,1)}c.restore()};
const fant=(x,y,k,t,e=0,q=1)=>{x=Math.round(x);y=Math.round(y);const B=(a,b,w,h,z)=>R(x+a*q,y+b*q,w*q,h*q,z);B(-7,-6,15,14,k);B(-5,-8,11,2,k);B(-3,-9,7,1,k);const p=pisca(t,6);for(let i=0;i<5;i++)B(-7+i*3,8,3,(i+p)%2?0:2,k);for(const a of[-4,3]){B(a-1,-4,4,5,'#fff');B(a+(e<0?-1:1),-2,2,3,'#2233aa')}};
const COR={v:'#ff4a4a',r:'#ff9ad0',a:'#48d8f0',l:'#ffa040'};
const alvo=(a,b,k,t)=>{const x=cx(a),y=cy(b),s=9+pisca(t,4)*2;for(const[p,q]of[[-1,-1],[1,-1],[-1,1],[1,1]]){R(x+p*s-(p>0?5:0),y+q*s-1,6,2,k);R(x+p*s-1,y+q*s-(q>0?5:0),2,6,k)}};
const nomeF=(s,k)=>{fant(40,70,k,D.t,1,2);T(s,74,62,3,k,'l')};
function fantasmas(t,i,u,L){const y=7,X=3+cl(u/L)*3;
  if(i==0){const v=u/L;lab(t,3+v*5,7);const p=2+v*6;pac(p,7,t);fant(cx(p-2.2),cy(7),COR.v,t,1);fant(cx(12-v*4),cy(5),COR.r,t,-1);fant(cx(13),cy(1+v*6),COR.a,t,-1);fant(cx(1+v*5),cy(11),COR.l,t,1);T('4 FANTASMAS',135,48,3,'#fff');T('4 CÉREBROS',135,78,3,'#ffd23f')}
  if(i==1){lab(t,X,y);const f=X-3+u*.3;linha(cx(f),cy(y),cx(X),cy(y),COR.v,2,3);pac(X,y,t);fant(cx(Math.max(0.9,f)),cy(y),COR.v,t,1);alvo(X,y,COR.v,t);nomeF('EM VOCÊ',COR.v)}
  if(i==2){lab(t,X,y);const fx=13-u*.35,fy=3;linha(cx(fx),cy(fy),cx(X+4),cy(y),COR.r,2,3);pac(X,y,t);for(let k=1;k<=4;k++)if(u>.4+k*.22)T(''+k,cx(X+k),cy(y)-4,1,'#fff');alvo(X+4,y,COR.r,t);fant(cx(fx),cy(fy),COR.r,t,-1);nomeF('4 CASAS',COR.r)}
  if(i==3){lab(t,X,y);const P=X*.5+2.5,vx=2+u*.12,vy=11,m=P+2;pac(P,y,t);fant(cx(vx),cy(vy),COR.v,t,1);const g=ez((u-.6)/1),h=ez((u-1.7)/1),ax=m+(m-vx),ay=y+(y-vy);linha(cx(vx),cy(vy),mix(cx(vx),cx(m),g),mix(cy(vy),cy(y),g),COR.v,2,3);if(g==1){disco(cx(m),cy(y),3,'#fff');linha(cx(m),cy(y),mix(cx(m),cx(ax),h),mix(cy(y),cy(ay),h),COR.a,2,3)}if(h==1)alvo(ax,ay,COR.a,t);fant(cx(13),cy(5),COR.a,t,-1);nomeF('ESPELHO',COR.a)}
  if(i==4){lab(t,99,y);const P=11.5,f=u<L*.5,v=cl(u/(L*.5)),w=ez((u-L*.5)/(L*.45)),r=8*CS;c.save();c.beginPath();c.rect(MX,MY,15*CS,13*CS);c.clip();for(let a=0;a<72;a++)R(cx(P)+Math.cos(a*PI/36)*r,cy(y)+Math.sin(a*PI/36)*r,3,3,a%2?'#ffa040':'#7a4a20');c.restore();pac(P,y,t,PI);const gx=f?mix(1,3.3,v):mix(3.3,1,cl(w*2)),gy=f?7:mix(7,11,cl(w*2-1));fant(cx(gx),cy(gy),COR.l,t,f?1:-1);f?linha(cx(gx)+10,cy(7),cx(P)-10,cy(7),COR.l,2,3):alvo(1,11,COR.l,t);nomeF(f?'VOU PEGAR':'DESISTE',COR.l);if(!f)placa('MENOS DE 8 CASAS',150,MY+13*CS-14,1,'#ffa040')}
  if(i==5){lab(t,7,7);const v=ez(u/L*1.3);pac(7,7,t);linha(cx(7),cy(7),cx(7),cy(7),'#fff');fant(cx(mix(1,5.4,v)),cy(7),COR.v,t,1);fant(cx(mix(13,8.6,v)),cy(7),COR.r,t,-1);fant(cx(7),cy(mix(3,5,v)),COR.a,t,1);fant(cx(mix(3,7,v)),cy(9),COR.l,t,1);T('NÃO É AZAR',135,48,3,'#fff');T('É CERCO',135,78,3,'#ffd23f')}
}
/* ---------- 4. Space Invaders: o limite que virou regra ---------- */
const FORMA=[['..#..#..','.######.','##.##.##','########','#.#..#.#','.#....#.'],['#..##..#','#.####.#','########','##.##.##','.######.','#......#'],['...##...','.######.','########','#..##..#','########','.#.##.#.']],CI=['#ff7ab8','#7be36b','#7be36b','#58c8ff','#58c8ff'];
const inv=(x,y,f,k,p,q=2)=>{c.fillStyle=k;FORMA[f].forEach((l,j)=>[...l].forEach((g,i)=>{if(g=='#')c.fillRect(Math.round(x)+i*q,Math.round(y)+j*q+(p&&j==5?-q:0),q,q)}))};
const ORD=[...Array(55).keys()].sort((a,b)=>((a*37+11)%55)-((b*37+11)%55));
function espaco(t){R(0,0,AW,AH,'#070716');for(let i=0;i<70;i++)R((i*97)%AW,(i*61+t*(4+i%9))%AH,1+(i%11==0),1+(i%11==0),i%3?'#50508c':'#c8c8ff');for(let k=0;k<4;k++){const x=24+k*62;R(x,322,34,16,'#4ad06a');R(x+4,318,26,4,'#4ad06a');R(x+11,330,12,8,'#070716')}}
const canhao=(x)=>{R(x-12,360,24,9,'#7be36b');R(x-3,352,6,9,'#7be36b');R(x-1,348,3,5,'#c8ffb8')};
function tropa(t,dist,n,esp=0,y0=150){const q=1.75,w=20,per=60,m=((dist%per)+per)%per,dx=m<30?m:60-m,p=Math.floor(dist/6)%2,V=new Set(ORD.slice(55-n));for(let j=0;j<5;j++)for(let i=0;i<11;i++){const id=j*11+i;if(!V.has(id))continue;const x=12+i*w+dx,y=y0+j*24;inv(x,y,j==0?2:j<3?0:1,esp&&esp==id+1?'#fff':CI[j],p,q)}return dx}
const integra=(f,u)=>{let s=0;for(let a=0;a<u;a+=1/60)s+=f(a)/60;return s};
const velo=(n,y=68)=>{R(20,y,230,16,INK);R(20,y,230,16,'#24244e');const k=1-(n-1)/54;R(22,y+2,226*(.06+.94*k*k),12,k>.7?'#ff5a4e':k>.35?'#ffd23f':'#7be36b')};
function invasores(t,i,u,L){espaco(t);
  if(i==0){const n=a=>Math.max(3,Math.round(55-a/L*60)),d=integra(a=>9+260*(1-n(a)/55)**2,u);tropa(t,d,n(u));canhao(135+60*Math.sin(t*2));T('QUANTO MENOS',135,48,2,'#fff');T('MAIS RÁPIDO',135,74,3,'#ff5a4e')}
  if(i==1){const e=Math.floor(u*22)%55;tropa(t,u*7,55,e+1);canhao(135);T('1978',135,42,3,'#ffd23f');R(20,72,230,58,INK);R(22,74,226,54,'#1c3a2c');for(let k=0;k<11;k++){R(34+k*19,70,6,4,'#c8c8d8');R(34+k*19,128,6,4,'#c8c8d8')}T('CHIP',34,82,2,'#7be36b','l');T('MOVE O '+(e+1),34,106,2,'#fff','l');T('DE 55',236,106,2,'#ffd23f','r')}
  if(i==2){const n=a=>Math.max(2,Math.round(55-a/L*55)),d=integra(a=>7+280*(1-n(a)/55)**2,u);tropa(t,d,n(u));const X=135+80*Math.sin(t*3);canhao(X);R(X-1,150+((1-(t*3%1))*190),3,10,'#fff');T('RESTAM '+n(u),135,40,3,'#fff');velo(n(u),72);T('VELOCIDADE',135,94,1,'#fff')}
  if(i==3){const d=u*330;const m=d%430,x=m<215?m:430-m;inv(x+8,270,0,'#ff5a4e',pisca(t,14),4);for(let k=1;k<4;k++){c.globalAlpha=.3/k;inv(x+8-(m<215?1:-1)*k*16,270,0,'#ff5a4e',0,4);c.globalAlpha=1}canhao(135);T('O ÚLTIMO',135,60,3,'#ff5a4e');velo(1,96)}
  if(i==4){ceu('#3a2c50','#6a4a68',0,330);R(0,330,AW,150,'#5a3a34');for(let k=0;k<9;k++)R(k*32,330,2,150,'#46292a');R(0,328,AW,4,'#8a5a48');for(let k=0;k<3;k++){R(14+k*26,120,20,26,INK);R(16+k*26,122,16,22,['#e0a050','#58a0c8','#c86078'][k])}
    R(128,252,132,10,INK);R(129,253,130,7,'#b07848');R(136,262,8,68,'#7a4a34');R(244,262,8,68,'#7a4a34');R(152,176,92,76,INK);R(154,178,88,72,'#c8c0a8');R(162,186,72,50,'#070716');const m=(t*90)%100,x=m<50?m:100-m;inv(166+x,204,0,'#7be36b',pisca(t,10),2);R(206,240,20,5,'#e05a4a');H(u<L*.45?'pensa':'festa',74,330,.95);if(u<L*.45){T('É UM DEFEITO?',135,64,2,'#fff')}else{T('FICA ASSIM',135,60,3,'#ffd23f');}T('ILUSTRAÇÃO',262,310,1,'#cbb','r')}
  if(i==5){const v=cl(u/L*1.25);tropa(t,u*7,55,0,186);[['VOCÊ',60,'#7be36b'],['O JOGO',130,'#ff5a4e']].forEach(([n,y,k])=>{T(n,20,y-20,2,k,'l');R(20,y,230,20,INK);R(22,y+2,226*(.1+.9*v*(y<100?1:v)),16,k)})}
}
/* ---------- 5. Quina: geometria vista de cima ---------- */
const QX=118,QB=250,QT=112,QW=14;
function planta(){R(0,0,AW,AH,'#d9c6a0');for(let j=0;j<27;j++)for(let i=0;i<15;i++)R(i*18,j*18,17,17,(i*5+j*3)%7<2?'#d2bd94':'#dccaa6');R(0,0,AW,QT,'#4a5568');R(0,QT-8,AW,8,'#323b4c');R(QX-QW/2+4,QT,QW,QB-QT+4,'#a8946c');R(QX-QW/2-1,QT,QW+2,QB-QT+1,INK);R(QX-QW/2,QT,QW,QB-QT,'#6a7890');R(QX-QW/2,QT,4,QB-QT,'#8a98b0');for(let k=0;k<6;k++)R(QX-QW/2,QT+20+k*22,QW,2,'#505c72')
  ;for(const[x,y]of[[14,318],[222,316]]){R(x,y,30,26,INK);R(x+1,y+1,28,24,'#b07840');R(x+1,y+11,28,3,'#7a4e28');R(x+12,y+1,4,24,'#7a4e28')}}
const boneco=(x,y,k,k2,dx,al=1)=>{c.globalAlpha=al;disco(x+2,y+3,11,'rgba(40,30,20,.35)');disco(x,y,11,INK);disco(x,y,10,k);disco(x,y,6,k2);R(x+(dx>0?4:-18),y+5,14,4,INK);R(x+(dx>0?2:-4),y-3,3,2,'#fff');c.globalAlpha=1};
const livre=(x0,y0,x1,y1)=>{for(let i=0;i<=60;i++){const x=mix(x0,x1,i/60),y=mix(y0,y1,i/60);if(x>QX-QW/2&&x<QX+QW/2&&y<QB)return false}return true};
/* o olho de A enxerga alguma parte do corpo de B? */
const vePt=(a,b)=>{for(let k=0;k<24;k++){const g=k*PI/12,x=b[0]+Math.cos(g)*10,y=b[1]+Math.sin(g)*10;if(livre(a[0],a[1],x,y))return[x,y]}return null};
function duelo(u,L,va,da){ /* va: distância sua da quina, da: distância dele */
  const Y=s=>mix(196,262,cl(s)),f=s=>[[QX-va,Y(s)],[QX+da,Y(s)]];let sm=null;for(let s=0;s<=1;s+=.004){const[a,b]=f(s),p=vePt(a,b),q=vePt(b,a);if(p||q){sm={s,p,q};break}}
  const s=Math.min(ez(u/(L*.55))*1.02,sm.s),[a,b]=f(s),pr=s>=sm.s;return{a,b,pr,eu:pr&&!!sm.p,ele:pr&&!!sm.q,p:sm.p||sm.q}}
const VC=['#3f8cff','#bfe0ff'],EL=['#ff5a4e','#ffd0c0'];
function cenaDuelo(t,u,L,va,da){planta();const d=duelo(u,L,va,da);if(d.pr){const o=d.eu?d.a:d.b;linha(o[0],o[1],d.p[0],d.p[1],d.eu?'#1f6fe8':'#e0342a',3);disco(d.p[0],d.p[1],3+pisca(t,6),'#fff')}boneco(...d.a,...VC,1);boneco(...d.b,...EL,-1);T('VOCÊ',Math.max(24,d.a[0]),d.a[1]-28,1,'#bfe0ff');T('ELE',d.b[0],d.b[1]-28,1,'#ffd0c0');return d}
function quina(t,i,u,L){
  if(i==0){const d=cenaDuelo(t,u,L*.8,28,120);if(d.pr){const p=cl((u-L*.5)/.4);if(p>.6){treme(u-L*.5-.24);R(0,0,AW,AH,'rgba(224,52,42,.28)')}}T('COLADO',135,34,3,'#fff');T('NA QUINA',135,62,3,'#ff8a7e')}
  if(i==1){planta();boneco(QX-28,196,...VC,1);boneco(QX+120,196,...EL,-1);T('VOCÊ',QX-28,168,1,'#bfe0ff');T('ELE',QX+120,168,1,'#ffd0c0');const g=ez(u/1.1),h=ez((u-1.6)/1.1);const y=222;R(QX-28,y,21*g,3,'#1f6fe8');R(QX+7,y,113*h,3,'#e0342a');if(g==1)placa('PERTO',QX-46,y+12,1,'#bfe0ff');if(h==1)placa('LONGE',QX+66,y+12,1,'#ffd0c0');T('VISTO DE CIMA',135,46,2,'#fff')}
  if(i==2){const d=cenaDuelo(t,u,L,28,120);T(d.pr?'ELE TE VIU':'OS DOIS SAEM',135,46,d.pr?3:2,d.pr?'#ff8a7e':'#fff');if(d.pr)placa('SEU OMBRO',QX-50,300,1,'#ffd23f')}
  if(i==3){const d=cenaDuelo(t,u,L,102,28);T(d.pr?'VOCÊ VIU':'AGORA INVERTE',135,46,d.pr?3:2,d.pr?'#9ccaff':'#fff')}
  if(i==4){planta();[[28,120,'#e0342a'],[102,28,'#1f6fe8']].forEach(([a,b,k],n)=>{const al=n==(Math.floor(u/(L/2)));if(!al)return;const e=n?QX-a:QX+b,x2=n?QX+b+60:QX-a-70;c.fillStyle=n?'rgba(63,140,255,.4)':'rgba(255,90,78,.4)';c.beginPath();c.moveTo(e,238);c.lineTo(x2,mix(238,QB+4,(x2-e)/((n?QX+7:QX-7)-e)));c.lineTo(x2,330);c.lineTo(e,330);c.fill();boneco(QX-a,238,...VC,1);boneco(QX+b,238,...EL,-1)});T('PRIMEIRA PESSOA',135,36,2,'#fff');T('GEOMETRIA',135,64,3,'#ffd23f')}
  if(i==5){planta();const p=Math.min(3,Math.floor(u/(L*.22))),x=QX-24-p*24;for(let k=0;k<p;k++){R(QX-26-k*24,204,7,5,'#a08860');R(QX-26-k*24,214,7,5,'#a08860')}boneco(x,210,...VC,1);T('3 PASSOS',135,34,3,'#ffd23f');T('PRA TRÁS',135,62,3,'#fff');if(p)T(''+p,x,176,3,'#1f6fe8')}
}
/* ---------- 6. Tetris: quanto a barra demora ---------- */
const PC={I:['#35c8e8',[[0,0],[1,0],[2,0],[3,0]]],O:['#ffcf3a',[[0,0],[1,0],[0,1],[1,1]]],T:['#b560e0',[[0,0],[1,0],[2,0],[1,1]]],S:['#62d060',[[1,0],[2,0],[0,1],[1,1]]],Z:['#f05050',[[0,0],[1,0],[1,1],[2,1]]],J:['#4a70f0',[[0,0],[0,1],[1,1],[2,1]]],L:['#ff9438',[[2,0],[0,1],[1,1],[2,1]]]};
const quad=(x,y,s,k)=>{R(x,y,s,s,INK);R(x+1,y+1,s-2,s-2,k);R(x+1,y+1,s-2,Math.max(1,s/6),'rgba(255,255,255,.55)');R(x+1,y+s-1-Math.max(1,s/6),s-2,Math.max(1,s/6),'rgba(0,0,0,.28)')};
const peca=(n,x,y,s,cent=true)=>{const[k,P]=PC[n],w=Math.max(...P.map(p=>p[0]))+1,h=Math.max(...P.map(p=>p[1]))+1;for(const[a,b]of P)quad(x+(cent?-w*s/2:0)+a*s,y+(cent?-h*s/2:0)+b*s,s,k)};
function sala(t){ceu('#2c1650','#5a2a78',0,AH,12);for(let i=0;i<12;i++){const n='IOTSZJL'[i%7],y=(i*83+t*14)%(AH+60)-30;c.globalAlpha=.16;peca(n,(i*61)%AW,y,12);c.globalAlpha=1}}
const TX=65,TY=112,TS=14;
function quadro(t,cheio=4){R(TX-5,TY-5,150,14*17+10,INK);R(TX-3,TY-3,146,14*17+6,'#8a7ab8');R(TX,TY,140,14*17,'#120c26');for(let i=0;i<10;i++)for(let j=0;j<17;j++)R(TX+i*14+6,TY+j*14+6,1,1,'#3a2c5c');const K=Object.values(PC).map(p=>p[0]);for(let j=0;j<cheio;j++)for(let i=0;i<9;i++)quad(TX+i*TS,TY+(16-j)*TS,TS,K[(i*3+j*5)%7])}
function barra(t,i,u,L){sala(t);
  if(i==0){quadro(t);const N='SZTOLJ'[Math.floor(t*1.1)%6];peca(N,TX+42+(Math.floor(t*1.1)%3)*28,TY+16+((t*1.1)%1)*120,TS);if(pisca(t,3)){R(TX+126,TY+13*14,14,56,'rgba(53,200,232,.45)')}T(u<1.7?'CADÊ A BARRA?':'QUANTAS PEÇAS?',135,48,2,'#fff');if(u>2.6)['7','12','100'].forEach((n,k)=>{if(u>2.6+k*.75){const x=48+k*87;R(x-32,74,64,30,INK);R(x-30,76,60,26,['#ffcf3a','#35c8e8','#ff9438'][k]);T(n,x,82,2,'#fff')}})}
  if(i==1){const s=Math.max(0,u-1.6),n=3-Math.min(2,Math.floor(s/((L-1.6)/3)));T('7, 12 OU 100?',135,60,2,'#fff');T('COMENTA!',135,90,3,'#ffd23f');disco(135,220,62,INK);disco(135,220,58,'#35c8e8');disco(135,220,48,'#1c4a7a');T(u<1.6?'?':''+n,137,192,8,'#fff')}
  if(i==2){T('12',135,36,5,'#35c8e8');const sx=135,sy=290;R(sx-46,sy-60,92,84,INK);R(sx-44,sy-58,88,80,'#c89858');R(sx-44,sy-58,88,8,'#8a5e30');R(sx-44,sy+10,88,12,'#a87840');T('7 PEÇAS',sx,sy-24,2,'#fff');[...'TSILOZJ'].forEach((n,k)=>{const v=ez((u-1.6-k*.42)/.4);if(v<=0){return}const x=mix(sx,36+(k%4)*66+(k>3?33:0),v),y=mix(sy-60,k<4?120:172,v);R(x-26,y-17,52,34,'rgba(23,18,43,.7)');peca(n,x,y,10)})}
  if(i==3){T('O PIOR CASO',135,40,2,'#fff');[['ISZTOLJ',96,'SACO 1'],['OTJSLZI',200,'SACO 2']].forEach(([l,y,n],b)=>{T(n,14,y-16,1,'#ffd23f','l');[...l].forEach((p,k)=>{const id=b*7+k;if(u<.2+id*.2)return;const x=26+k*36.5;R(x-17,y,34,40,INK);R(x-16,y+1,32,38,p=='I'?'#1c4a7a':'#3c2460');peca(p,x,y+15,p=='I'?7:8);if(p!='I')T(''+(b?id-0:id),x,y+29,1,'#fff')})});if(u>3){R(8,268,254,4,'#ffd23f');T('12 NO MEIO',135,282,3,'#ffd23f')}else{}}
  if(i==4){quadro(t);const n=Math.min(13,8+Math.floor(u*2.8));R(75,170,120,76,INK);R(77,172,116,72,n>12?'#8a2030':'#1c4a7a');T(''+n,135,186,6,'#fff');T(n>12?'CONTOU ERRADO':'SEM BARRA',135,60,2,n>12?'#ff8a7e':'#fff');if(n>12)xis(212,180,'#ff5a4e')}
  if(i==5){const v=cl(u/(L*.5)),d=v>=1;quadro(t,d?(pisca(t,10)&&u<L*.75?4:0):4);if(d&&u<L*.75&&!pisca(t,10))R(TX,TY+13*14,140,56,'#fff');if(!d)for(let k=0;k<4;k++)quad(TX+126,TY+mix(0,13*14,v*v)+k*14,14,'#35c8e8');if(d)treme(u-L*.5,5);T(d?'VEIO!':'...',135,56,3,'#35c8e8')}
}
const CENA={coiote,aula,fantasmas,invasores,quina,barra};
/* legenda com a palavra falada em destaque */
function legenda(t,W,b,i){const fim=b[i+1]??1e9,P=W.filter(w=>w[0]>=b[i]-.01&&w[0]<fim-.01);if(!P.length)return;let G=[],g=[];for(const w of P){g.push(w);if(g.length==4||/[.,:?]$/.test(w[1])&&g.length>1||larg(g.map(x=>x[1].toUpperCase()).join(' '),2)>150){G.push(g);g=[]}}if(g.length)G.push(g);
  g=G.filter(q=>q[0][0]<=t+.02).pop()||G[0];let L=[[]];for(const w of g){const n=[...L.at(-1),w];if(larg(n.map(x=>x[1].toUpperCase()).join(' '),2)>206)L.push([w]);else L[L.length-1]=n}
  L.forEach((l,j)=>{const s=l.map(w=>w[1].toUpperCase()),w=larg(s.join(' '),2),y=352+j*21;let x=Math.round(135-w/2);R(x-6,y-4,w+12,22,INK);l.forEach((q,k)=>{const prox=W[W.indexOf(q)+1];const on=t>=q[0]-.02&&(!prox||t<prox[0]-.02);T(s[k],x,y,2,on?'#ffd23f':t>=q[0]?'#fff':'#a9a3c4','l',false);x+=larg(s[k]+' ',2)+2})})}
function desenha(ctx,k,t){c=ctx;const d=TEMPO[k];t=Math.min(Math.max(t,0),d.d-.001);D={t};let i=d.b.length-1;while(i&&t<d.b[i])i--;const u=t-d.b[i],L=(d.b[i+1]??d.d)-d.b[i];c.imageSmoothingEnabled=false;c.clearRect(0,0,AW,AH);c.save();CENA[k](t,i,u,L);c.restore();T('@realidadepixel',135,14,1,'#fff');legenda(t,d.w,d.b,i);return i}
