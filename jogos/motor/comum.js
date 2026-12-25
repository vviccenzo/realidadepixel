/* Ajudantes de cena usados do vídeo 03 em diante. */
const raj=(t,a,n,e=.13)=>{const k=Math.floor((t-a)/e),f=(t-a)/e-k;return{n:t<a?0:Math.min(n,k+1),r:t>=a&&k<n?1-f:0,k}};
const olha=(cam,gente=[],cl_=0)=>{const g=mundo(cam,gente,cl_);pinta();return g};
const morte=h=>{R(-9,-9,AW+18,AH+18,`rgba(214,34,30,${h<.08?.7:.4})`);for(let j=0;j<9;j++){R(0,j*5,AW,2,'rgba(150,10,20,.35)');R(0,AH-j*5,AW,2,'rgba(150,10,20,.35)')}};
const barra=(x,y,w,u,k,s,q='')=>{if(s)T(s,x,y-19,2,'#fff','l');R(x-2,y-2,w+4,18,INK);R(x-1,y-1,w+2,16,'#8d86a8');R(x,y,w,14,'#231d3a');R(x,y,Math.round(w*cl(u)),14,k);R(x,y,Math.round(w*cl(u)),3,'#ffffff60');for(let i=1;i<w/12;i++)R(x+i*12,y+11,1,3,INK);if(q)T(q,x+w-4,y,2,INK,'r',false)};
/* tiros com desvio: lista [[instante,dx,dz]] em graus de tela; furos ficam na parede em y=Yp */
const furos=(cam,lista,camDe,t,Yp,k='#ffd23f')=>{for(const[a,dx,dz]of lista){const h=t-a;if(h<0)continue;const C=camDe(a),an=(C.ang||0)+Math.atan(dx/FOC),d=(Yp-C.y)/Math.cos(an),x=C.x+Math.tan(an)*(Yp-C.y),z=(C.z??1.62)+((C.hor||0)-dz)*(Yp-C.y)/FOC,P=ponto(cam,x,Yp-.02,z);if(P.d<.3)continue;const r=Math.max(1,Math.round(9/P.d));
 disco(P.x,P.y,r+2,'#f0dcae');disco(P.x,P.y,r+1,'#5a4230');disco(P.x,P.y,r,INK);if(h<.35){linha(135,224+(0),P.x,P.y,k,1,3);for(let m=0;m<7;m++){const q=h/.35;R(P.x+(rui(m,a*99|0)-.5)*34*q,P.y+(rui(a*77|0,m)-.6)*26*q+q*q*12,3-q*2,3-q*2,m%2?'#e8d2a4':'#b98a5c')}}}};
const recuo=(t,lista)=>{let r=0;for(const[a]of lista)if(t>=a&&t<a+.13)r=1-(t-a)/.13;return r};
/* teclas: aceso = letras apertadas */
const tecla=(s,x,y,on,k=AM)=>{const d=on?3:0;R(x-13,y-13,26,29,INK);R(x-12,y+10,24,5,on?INK:'#5a5470');R(x-12,y-12+d,24,24,on?k:'#d8d2ea');R(x-12,y-12+d,24,3,on?'#fff3b8':'#fff');T(s,x,y-7+d,2,INK,'c',false)};
const teclas=(x,y,on,k)=>{tecla('W',x,y-29,on.includes('W'),k);tecla('A',x-28,y,on.includes('A'),k);tecla('S',x,y,on.includes('S'),k);tecla('D',x+28,y,on.includes('D'),k)};
const pausaIcone=(x,y)=>{for(const q of[-10,3]){R(x+q-1,y-1,9,26,INK);R(x+q,y,7,24,'#fff')}};
const frio=(a=.28)=>{R(0,0,AW,AH,`rgba(70,120,220,${a})`);R(0,0,AW,7,INK);R(0,AH-7,AW,7,INK)};
/* pés vistos de cima; f = passada */
const SAPATO=molde(44,96,g=>{const r=(x,y,w,h,k)=>{g.fillStyle=k;g.fillRect(x,y,w,h)};for(let j=0;j<44;j++){const w=Math.round(Math.sqrt(Math.max(0,1-((j-14)/15)**2*(j<14?1:0)))*13)+ (j<14?0:0);r(22-w,4+j,w*2,1,'#4a3a34')}r(12,14,20,10,'#6a5348');r(14,8,16,5,'#7c6456');r(10,40,24,3,'#c8b090');for(let i=0;i<4;i++){r(15,20+i*5,14,2,'#d8d2c4');r(17,21+i*5,2,2,'#4a3a34')}r(9,46,26,50,'#2c4270');r(9,46,6,50,'#46608f');r(30,46,5,50,'#1f3054');r(9,58,26,2,'#234c9c');r(9,74,26,2,'#234c9c')});
const pes=(t,f,mv=1,x=0)=>{const a=Math.sin(f)*34*mv;c.drawImage(SAPATO,Math.round(92+x),Math.round(372-a));c.drawImage(SAPATO,Math.round(140+x),Math.round(372+a))};
/* gráfico de velocidade; fn(u) 0..1 -> -1..1 */
const grafico=(x,y,w,h,u,curvas,lim=.34)=>{caixa(x,y,w,h);const b=y+h-12,H=h-22;R(x+1,b-Math.round(H*lim),w-2,Math.round(H*lim),'rgba(123,227,107,.22)');for(let i=0;i<w-6;i+=6)R(x+3+i,b-Math.round(H*lim),3,1,V);R(x+3,b,w-6,1,'#8d86a8');for(const[fn,k,ate]of curvas){let p=null;for(let i=0;i<=(w-10)*Math.min(u,ate??1);i++){const q=i/(w-10),Y=b-Math.round(H*Math.abs(fn(q)));if(p!==null)for(let m=Math.min(p,Y);m<=Math.max(p,Y);m++)R(x+5+i,m-1,2,3,k);p=Y;if(i>=(w-10)*Math.min(u,ate??1)-1)disco(x+6+i,Y,3,'#fff')}}};
/* mão com faca */
const FACA=molde(150,190,g=>{const P=(k,...p)=>poli(g,p,k);P('#33456f',[60,190],[78,118],[112,130],[128,190]);P('#46608f',[60,190],[78,118],[88,122],[74,190]);P('#22304f',[108,190],[104,128],[112,130],[128,190]);
 P('#8f94aa',[40,4],[56,14],[82,74],[66,82]);P('#dfe4f2',[40,4],[48,10],[74,78],[66,82]);P('#565a72',[56,14],[60,20],[86,72],[82,74]);P('#c8ccdc',[41,6],[44,8],[70,79],[67,81]);P('#e0b84a',[58,82],[90,68],[94,76],[62,90]);P('#5a341c',[70,86],[86,79],[100,116],[84,122]);
 P('#2c2838',[70,104],[102,92],[118,122],[104,142],[76,134]);P('#433e54',[70,104],[84,98],[88,120],[78,132]);for(let i=0;i<4;i++){P('#e2ad80',[68+i*2,86+i*9],[98+i*2,78+i*9],[101+i*2,86+i*9],[71+i*2,95+i*9]);P('#f6cda0',[68+i*2,86+i*9],[97+i*2,78+i*9],[98+i*2,81+i*9],[69+i*2,89+i*9])}});
const faca=(t,mv=1,baixa=0,golpe=0)=>gira(FACA,140+Math.sin(t*11)*7*mv+30-golpe*50,300+Math.abs(Math.cos(t*11))*7*mv+baixa*180,golpe*-.5+Math.sin(t*11)*.04*mv,75,20);
/* câmera de quem está do outro lado, em quadro */
const visao=(cam,gente,x,y,w,h,s,k='#ff5a4e',lw=80,mx=null)=>{const G=mundo(cam,gente),lh=lw*h/w;R(x-3,y-16,w+6,h+19,INK);R(x-2,y-15,w+4,h+17,k);const X=cl((mx??135-lw/2)/(AW-lw))*(AW-lw),Y=224-lh/2;pinta(x,y,w,h,X,Y,lw,lh);T(s,x+w/2,y-11,1,k==AM||k==AZ||k==V?INK:'#fff','c',false);const e=w/lw;return G.map(g=>g&&{x:x+(g.x-X)*e,y:y+(g.y-Y)*e,w:g.w*e,h:g.h*e,vis:g.vis})};
const pontilhado=(y,k=AM,x0=0,x1=AW,t=0)=>{y=Math.round(y);for(let x=x0-12+Math.floor(t*14)%12;x<x1;x+=12){const a=Math.max(x0,x),b=Math.min(x1,x+7);if(b>a){R(a-1,y-2,b-a+2,5,INK);R(a,y-1,b-a,3,k)}}};
const seguraCena=(ctx,t,D)=>{c=ctx;W_=D.w;if(!D.limpo){D.limpo=1;for(const w of D.w)w[1]=w[1].replace(/"/g,'')}t=Math.min(Math.max(t,0),D.d-.001);let i=D.b.length-1;while(i&&t<D.b[i])i--;c.imageSmoothingEnabled=false;c.save();cena(t,i,t-D.b[i]);c.restore();legenda(t,D.w,D.b,i)};
/* planta de cima com as mesmas medidas da cena. gente: {x,y,k:'eu'|'ele'|'am',a:direção em graus (0 = pra cima)} */
TIPO.ec=boneco(VERM,'costas');
const planta=(X,Y,L,A,e,cx,cy,gente=[],t=0)=>{const f=(x,y)=>[X+L/2+(x-cx)*e,Y+A/2-(y-cy)*e];R(X-3,Y-3,L+6,A+6,INK);R(X-2,Y-2,L+4,A+4,'#cdbb90');c.save();c.beginPath();c.rect(X,Y,L,A);c.clip();
 for(let j=0;j*13<A;j++)for(let i=-1;i*24<L;i++){const n=rui(i,j);R(X+i*24+(j&1)*12,Y+j*13,23,12,n>.66?'#7d6a63':n>.33?'#756360':'#6a5a59');R(X+i*24+(j&1)*12,Y+j*13,23,1,'#8b776d')}
 for(const B of MAPA){if(B.r){const[a,b]=f(B.x,B.y),r=Math.max(2,Math.round(B.r*e));disco(a+1,b+1,r,'#3a3240');disco(a,b,r,'#264f50');disco(a,b,Math.max(1,r-2),'#68a69e');continue}if(B[4]>.3)continue;const[a,b]=f(B[0],B[3]),w=(B[2]-B[0])*e,h=(B[3]-B[1])*e,cx_=B[6]==2||B[6]==7;R(a+3,b+3,w,h,'#3a3240');R(a,b,w,h,cx_?'#5c3820':'#8d7c56');R(a+1,b+1,w-2,h-2,cx_?'#b07840':'#cdbb90');R(a+1,b+1,w-2,2,cx_?'#d6a464':'#f0e2bc');if(cx_)for(let k=0;k<Math.min(w,h)-4;k++)R(a+2+k*(w-4)/(Math.min(w,h)-4),b+2+k*(h-4)/(Math.min(w,h)-4),2,2,'#80522a')}
 for(const G of gente){if(G.oculto)continue;const[a,b]=f(G.x,G.y),[k1,k2,k3]=G.k=='ele'?['#c8463a','#ec7060','#8e2f2c']:G.k=='am'?['#2f8a5a','#5cc98a','#1f5e40']:['#3470d4','#6aa2f4','#234c9c'];if(G.morto){for(const[m,q]of[[6,INK],[3,k2]]){linha(a-6,b-6,a+6,b+6,q,m);linha(a+6,b-6,a-6,b+6,q,m)}continue}
  const an=((G.a||0)-90)*PI/180,co=Math.cos(an),se=Math.sin(an);if(G.cone){c.save();c.globalAlpha=.34;const q=G.cone*PI/180,l=G.alc||90;poli(c,[[a,b],[a+Math.cos(an-q)*l,b+Math.sin(an-q)*l],[a+Math.cos(an+q)*l,b+Math.sin(an+q)*l]],G.k=='ele'?'#ff5a4e':'#4f9bff');c.restore()}
  linha(a,b,a+co*13,b+se*13,INK,5);linha(a,b,a+co*12,b+se*12,'#b8bcd0',2);linha(a-se*7,b+co*7,a+se*7,b-co*7,INK,8);linha(a-se*6,b+co*6,a+se*6,b-co*6,k3,6);disco(a,b,6,INK);disco(a,b,5,k1);disco(a,b,3,k2)}
 c.restore();return f};
const tracejo=(a,b,k,t=0,e=2)=>{const n=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let i=(t*26)%10;i<n;i+=10){const q=i/n,r=Math.min(1,(i+5)/n);linha(mix(a[0],b[0],q),mix(a[1],b[1],q),mix(a[0],b[0],r),mix(a[1],b[1],r),INK,e+2);linha(mix(a[0],b[0],q),mix(a[1],b[1],q),mix(a[0],b[0],r),mix(a[1],b[1],r),k,e)}};
/* linha de mira no chão da cena, entre dois pontos do mundo */
const laser=(cam,x0,y0,z0,x1,y1,z1,k='#ff5a4e',t=0)=>{for(let i=0;i<=40;i++){if((i+Math.floor(t*14))%4>1)continue;const q=i/40,P=ponto(cam,mix(x0,x1,q),mix(y0,y1,q),mix(z0,z1,q));if(P.d>.4)R(P.x-1,P.y-1,3,3,k)}};
const outroLado=(s='O QUE ELE VÊ',k='#ff5a4e')=>{R(0,0,AW,5,k);R(0,AH-5,AW,5,k);R(0,0,5,AH,k);R(AW-5,0,5,AH,k);placa(s,60,42,1,'#fff',k=='#ff5a4e'?'#b8402e':k)};
const bolha=(s,x,y,k='#fff')=>{const w=larg(s.toUpperCase(),2)+16;R(x-w/2-1,y-1,w+2,26,INK);R(x-w/2,y,w,24,k);for(let j=0;j<8;j++)R(x-4+j/2,y+24+j,8-j,1,k);T(s,x,y+5,2,INK,'c',false)};
const ondas=(x,y,t,k=AM,R0=60)=>{for(let j=0;j<3;j++){const q=(t*1.3+j/3)%1;c.save();c.globalAlpha=1-q;for(let a=0;a<60;a++)R(x+Math.cos(a*.105)*q*R0-1,y+Math.sin(a*.105)*q*R0-1,2,2,k);c.restore()}};
