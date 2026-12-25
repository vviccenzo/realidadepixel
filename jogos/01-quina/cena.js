/* Quina: quem está mais longe dela vê primeiro. Tudo é função de t. */
MAPA=[[-10,0,0,.5,0,3.5,0],[-10,-.09,.09,.59,3.5,3.7,6],[3.4,-12,4,11.5,0,5.6,1],[3.3,-12,3.45,11.5,5.6,5.8,6],[-10,11,4,11.6,0,5,1],[-10,10.9,4,11,5,5.2,6],
[-1.1,10.86,1.1,11,0,2.7,3],[-1.35,10.8,-1.1,11,0,2.95,6],[1.1,10.8,1.35,11,0,2.95,6],[-1.35,10.8,1.35,11,2.7,2.95,6],[-1.8,9.7,1.8,10.9,3.15,3.25,5],
[-10.6,-12,-10,11,0,5,1],[-10,-12.6,4,-12,0,5,1],[2.05,3.3,3.3,4.55,0,1.25,2],[2.2,3.45,3.15,4.4,1.25,2.2,2],[2.15,4.65,3.35,5.85,0,1.2,2],[-2.6,8.4,-1.4,9.6,0,1.2,2],
[2.5,.4,3.4,2.5,2.65,2.75,5],[2.62,6.2,3.4,8.8,2.7,2.85,6],[2.62,6.2,2.7,8.8,2.85,3.6,7],[-3.1,-.3,-2.95,0,2.9,3.1,7],[-1.6,-.3,-1.45,0,2.9,3.1,7],[-.35,-.3,-.2,0,2.9,3.1,7],
{r:.32,x:2.95,y:2.35,z0:0,z1:.98,tx:4},{r:.32,x:2.98,y:-1.3,z0:0,z1:.98,tx:4},{r:.32,x:2.45,y:-1.75,z0:0,z1:.98,tx:4},{r:.36,x:-3.3,y:-.5,z0:0,z1:.98,tx:4}];
CARTAZ=[39.18,1.42];
const limpo=(a,b)=>{for(const y of[0,.25,.5]){const s=(y-a[1])/(b[1]-a[1]);if(s>0&&s<1&&a[0]+(b[0]-a[0])*s<0)return false}return true};
/* corpo visível: algum ponto a até 0,27 m do centro */
const enxerga=(a,b)=>{for(let k=-6;k<=6;k++)if(limpo(a,[b[0]+k*.045,b[1]]))return true;return false};
const contato=(d,D)=>{for(let x=-.9;x<.6;x+=.002){const a=[x,-d],b=[x,.5+D],e=enxerga(b,a),m=enxerga(a,b);if(e||m)return{x,ele:e,eu:m}}};
const PERTO=.95,LONGE=5,CP=contato(PERTO,LONGE),CL=contato(LONGE,PERTO),V='#7be36b',AM='#ffd23f',VM='#ff8a7e',AZ='#9ccaff';
let W_;const quando=(p,n=1)=>{for(const w of W_)if(w[1].replace(/[.,:?]/g,'').toLowerCase()==p&&!--n)return w[0];throw Error('sem '+p)};
const passo=(t,a,d)=>ez((t-a)/d),tit=(s,y,q,k)=>T(s,135,y,q,k);
/* titulo que entra com um salto curto */
const pop=(s,y,q,k,t,a)=>{if(t<a)return;const u=(t-a)/.12;T(s,135,y+(u<1?Math.round(5*(1-u)):0),q,k)};
const MORTE=1.12,VOLTA=2.45;
const depois=(p,i,n=1)=>{for(const w of W_)if(w[0]>=D.b[i]-.01&&w[1].replace(/[.,:?]/g,'').toLowerCase()==p&&!--n)return w[0];throw Error('sem '+p)};
const arco=(a0,h)=>{const k=1-cl(h/1.2);c.save();c.globalAlpha=.3+.7*k;for(let j=0;j<14;j++)for(let m=-22+j;m<=22-j;m++){const an=-PI/2+a0+m*.018,q=62+j;R(135+Math.cos(an)*q,224+Math.sin(an)*q,2,2,j<2||j>11?INK:'#fff')}c.restore()};
const quadro=(x,y,m,h,k)=>{for(const p of[1,0])for(const[a,b,w,z]of[[-m,0,9,3],[-m,0,3,9],[m-9,0,9,3],[m-3,0,3,9],[-m,h-3,9,3],[-m,h-9,3,9],[m-9,h-3,9,3],[m-3,h-9,3,9]])R(x+a-p,y+b-p,w+p*2,z+p*2,p?INK:k)};
const xis2=(x,y,k)=>{for(const[e,q]of[[9,INK],[5,k]]){linha(x-20,y-20,x+20,y+20,q,e);linha(x+20,y-20,x-20,y+20,q,e)}};
function visaoDele(p,q,x,y,w,h){const G=mundo({x:q[0],y:q[1],ang:PI},[{x:p[0],y:p[1],t:'eu',sombra:1}])[0],lw=52,lh=lw*h/w,lx=cl((G.x-lw*.42)/(AW-lw))*(AW-lw);R(x-3,y-16,w+6,h+19,INK);R(x-2,y-15,w+4,h+17,'#ff5a4e');pinta(x,y,w,h,lx,203,lw,lh);T('O QUE ELE VÊ',x+w/2,y-11,1,'#fff','c',false);return G}
const CHAO_={};function planta(t,xm,g,E=30,cy=265,dm=PERTO,so=0){ // vista de cima, E px por metro, mesmas medidas da cena
 const f=(x,y)=>[150+x*E,cy-y*E],me=f(xm,-dm),el=f(xm,.5+LONGE),q1=f(0,0),q2=f(0,.5);
 CHAO_[E]??=molde(AW,AH,g=>{const r=(x,y,w,h,k)=>{g.fillStyle=k;g.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))};r(0,0,AW,AH,'#6d5c5a');for(let j=0;j<AH/15;j++)for(let i=-1;i<12;i++){const x=i*26+(j&1)*13,n=rui(i,j);r(x+1,j*15+1,24,13,n>.66?'#7d6a63':n>.33?'#756360':'#6a5a59');r(x+1,j*15+1,24,1,'#8b776d');if(n>.8)r(x+6,j*15+6,5,2,'#5a4b50')}
  const caixa=(x0,y0,x1,y1)=>{const[a,b]=f(x0,y1),w=(x1-x0)*E,h=(y1-y0)*E;r(a+4,b-4,w,h,'#453b4a');r(a,b,w,h,'#5c3820');r(a+1,b+1,w-2,h-2,'#a87038');for(let k=0;k<w-4;k+=7)r(a+2+k,b+2,5,h-4,'#b98246');for(let k=0;k<w-4;k++)r(a+2+k,b+2+k*(h-4)/(w-4),3,3,'#80522a');r(a+1,b+1,w-2,2,'#d6a464')};
  caixa(2.05,3.3,3,4.55);caixa(2.15,4.65,3,5.85);const tb=(x,y)=>{const[a,b]=f(x,y);for(let R_=11;R_>0;R_-=1){g.fillStyle=R_>9?'#264f50':R_>7?'#68a69e':'#40807c';for(let j=-R_;j<=R_;j++){const w=Math.round(Math.sqrt(R_*R_-j*j));g.fillRect(a-w,b+j,w*2+1,1)}}r(a+2,b-4,3,3,'#1c3a3c')};tb(2.6,2.3);tb(-3.3,-.55);tb(-4,-.6);
  const[,y]=f(0,.5);r(0,y-5,154,5,'#463b4a');r(0,y,150,E/2,'#cdbb90');r(0,y,150,3,'#f0e2bc');for(let i=0;i<10;i++)r(i*16-4,y+3,1,E/2-3,'#a8966c');for(let i=0;i<12;i++)r(i*14+3,y+4+(i%3)*2,5,2,'#b98a5c');r(147,y,3,E/2,'#8d7c56');const wx=150+3*E;r(wx,0,AW-wx,AH,'#cdbb90');r(wx-4,0,4,AH,'#4a3e4c');r(wx,0,3,AH,'#8d7c56');for(let j=0;j<30;j++)r(wx+3,j*16,AW-wx,1,'#a8966c')},0);c.drawImage(CHAO_[E],0,0);
 c.save();c.globalAlpha=.62;R(0,0,AW,88,INK);c.globalAlpha=.08;R(0,88,AW,AH,INK);c.restore();
 const cone=(p,q,yf,k)=>{const s=(yf-p[1])/(q[1]-p[1]),x=p[0]+(q[0]-p[0])*s;poli(c,[p,q,[x,yf],[146+3*E,yf],[146+3*E,p[1]]],k)},risca=(p,q,yf,k)=>{const s=(yf-p[1])/(q[1]-p[1]);linha(p[0],p[1],p[0]+(q[0]-p[0])*s,yf,k,2,3)};
 if(g>0){c.save();c.globalAlpha=.42*Math.min(1,g);cone(el,q2,340,'#ff5a4e');c.restore();risca(el,q2,340,'#ffb0a6')}
 if(g>1||so){c.save();c.globalAlpha=.42;cone(me,q1,90,'#4f9bff');c.restore();risca(me,q1,90,'#cfe4ff')}
 const B=(p,k,k2,k3,s)=>{const a=Math.round(p[0]),b=Math.round(p[1]);R(a+4,b-s*13-(s<0?13:0),4,13,INK);R(a+5,b-s*12-(s<0?11:0),2,11,'#9a98aa');R(a-11,b-5,23,11,INK);R(a-10,b-4,21,9,k);R(a-10,b-4,21,2,k2);R(a-10,b+3,21,2,k3);R(a-10,b-4,4,9,k3);R(a+7,b-4,4,9,k3);disco(a,b,6,INK);disco(a,b,5,k2);disco(a-1,b-1,3,'#ffffff50');R(a-2,b-s*5-1,5,2,INK)};if(!so)B(el,'#c8463a','#ec7060','#8e2f2c',-1);B(me,'#3470d4','#6aa2f4','#234c9c',1);return{me,el,q1,q2}}
function cena(t,i,u,L){let z;
 if(i==0){ // corre da posição de longe até colar na quina, sai e morre
  const s=cl(t/.62),y=mix(-LONGE,-PERTO,s),x=mix(-.55,-.62,s)+(t>.66?ez((t-.66)/.46)*(CP.x+.62+.05):0),mv=t<1.05,h=t-MORTE;
  if(h<0){mundo({x,y,ang:.1*(1-s)+.06,hor:mv?Math.sin(t*22)*2:0});pinta();arma(t,mv);mira(V,mv?5:0);painel(100,30,13);if(t<.6)for(let k=0;k<7;k++){const a=k*.9+.3;linha(135+Math.cos(a)*150,224+Math.sin(a)*230,135+Math.cos(a)*190,224+Math.sin(a)*290,'rgba(255,255,255,.5)',2)}}
  else{const q=ez(h/.5);treme(h,7);mundo({x:CP.x+.05,y:-PERTO,z:mix(1.62,.42,q),ang:.06,hor:-46*q},[{x:CP.x+.05,y:.5+LONGE,t:'ele'}]);pinta();arma(t,0,0,q);R(-9,-9,AW+18,AH+18,`rgba(214,34,30,${h<.08?.75:.4})`);for(let j=0;j<9;j++){R(0,j*5,AW,2,'rgba(150,10,20,.35)');R(0,AH-j*5,AW,2,'rgba(150,10,20,.35)')}
   {const k=1-cl(h/1.2);c.save();c.globalAlpha=.35+.65*k;for(let j=0;j<14;j++)for(let m=-22+j;m<=22-j;m++){const an=-PI/2+.12+m*.018,q=62+j;R(135+Math.cos(an)*q,224+Math.sin(an)*q,2,2,j<2||j>11?INK:'#fff')}c.restore()}painel(0,30,12,[7,7]);abate('ELE','#ff8a7e','VOCÊ','#9ccaff',h)}
  pop('MORREU',92,4,'#fff',t,MORTE);pop('COLADO NA QUINA',134,2,AM,t,quando('colado'));return}
 if(i==1){const p=[-.62,-PERTO],q=[-.62,.5+LONGE],g=ez((u-.1)/.5);mundo({x:p[0],y:p[1],ang:.06});pinta();arma(t);mira();painel(100,30,58);const S=Math.round(mix(58,190,g)),X=Math.round(mix(8,40,g)),Y=Math.round(mix(34,112,g));
  if(g>.02){c.save();c.globalAlpha=.55*g;R(0,0,AW,AH,INK);c.restore()}const f=radar(X,Y,S,p,q,mix(6.4,21,g),mix(2.3,2.5,g)),A=quando('encostado'),B=quando('inimigo'),C=quando('atrás');pop('OLHA O RADAR',66,3,'#fff',t,quando('olha'));
  if(g==1){const[a,b]=f(...p),[m,n]=f(...q),y1=f(0,0)[1],y2=f(0,.5)[1];if(t>A){placa('VOCÊ',a-34,b-4,1,AZ);c.strokeStyle=AZ;const r=15+pisca(t,5)*2;for(let k=0;k<20;k++)if(k%2)disco(a+Math.cos(k*.314)*r,b+Math.sin(k*.314)*r,1,AZ);R(a+30,y1,3,Math.round((b-y1)*passo(t,A,.3)),AZ);T('1 M',a+38,(y1+b)/2-6,2,AZ,'l')}
   if(t>B){placa('ELE',m-32,n-4,1,VM);const h=Math.round((y2-n)*passo(t,B,.5));R(a+30,y2-h,3,h,'#ff5a4e');if(t>C-.1)T('5 M',a+38,(y2+n)/2-6,2,VM,'l')}}return}
 if(i==2){const O=quando('ombro'),P=quando('parede',2),J=quando('já'),s=passo(t,quando('dois'),1.5),xc=CP.x,x=mix(-.62,xc-.03,s)+passo(t,J,.5)*.075,p=[x,-PERTO],q=[x,.5+LONGE],mv=t<J+.4,v=t>J+.3;
  mundo({x,y:-PERTO,ang:.06,hor:mv?Math.sin(t*14):0},[{x,y:q[1],t:'ele'}]);pinta();const dim=v&&t<P-.4;arma(t,mv&&s<1);mira();painel(100,30,58);radar(8,34,58,p,q,6.4);const G=visaoDele(p,q,142,134,118,130);
  const n=enxerga(q,p);if(n){const k=pisca(t,6)?'#fff':'#ff5a4e';for(const[a,b,w,h]of[[142,134,118,3],[142,261,118,3],[142,134,3,130],[257,134,3,130]])R(a,b,w,h,k)}
  if(t<J)pop('OS DOIS SAEM',100,2,'#fff',t,quando('dois'));else if(t<P-.7)pop('ELE TE VÊ',94,3,VM,t,J);else pop('VOCÊ, NÃO',94,3,AM,t,P-.7);if(t>O){placa('SEU OMBRO',201,272,1,'#fff','#b8402e')}if(t>P-.25){placa('SÓ PAREDE',68,196,2,AM);for(let k=0;k<3;k++)R(64+k,218,8-k*2,3+k*3,AM)}return}
 if(i==3){const I=quando('inverte'),VL=quando('longe'),EP=quando('perto',1),OM=quando('ombro',2),AP=quando('aparece'),TI=quando('dele')+.12;
  // recua de costas até longe, depois sai e o ombro dele aparece
  const r=passo(t,I,1.1),dy=mix(PERTO,LONGE,r),s=passo(t,EP+.1,OM-EP-.1),x=mix(-.62,CL.x+.03,s),p=[x,-dy],qx=x+.26*passo(t,OM+.15,.9),q=[qx,.5+PERTO],mv=(r>0&&r<1)||(s>0&&s<1);
  const nt=Math.floor((t-TI)/.11),k=(t-TI)/.11-nt,tiro=t>TI&&nt<4?1-k:0,dor=t>TI&&nt<4&&k<.5,cai=passo(t,TI+.44,.35),a0=mix(.06,Math.atan2(qx+.1-x,q[1]+LONGE),s);
  const G=mundo({x,y:p[1],ang:a0,hor:mv?Math.sin(t*14)*1.5:-tiro*4},t>I+.9?[{x:qx,y:q[1],t:'ele',dor,cai}]:[],tiro>.4&&nt==0?.6:0)[0],zz=1+passo(t,OM,.35),lw=AW/zz,lh=AH/zz,lx=cl(((G?G.x:135)-lw/2)/(AW-lw||1))*(AW-lw),ly=224-lh*(224/AH);if(tiro)treme(k*.2,3);pinta(0,0,AW,AH,zz>1?lx:0,zz>1?ly:0,lw,lh);
  arma(t,mv,tiro);mira(dor?'#fff':V,mv?4:tiro*4);if(dor)acerto('#fff');painel(100,30-Math.min(4,Math.max(0,nt+1)),41,[7,7+(0)]);radar(8,34,58,p,cai>.9?null:(t>I+.9?q:null),6.4,.6);
  if(t<VL)pop('INVERTE',106,3,'#fff',t,I);else if(t<OM){pop('VOCÊ LONGE',104,2,AZ,t,VL);pop('ELE PERTO',126,2,VM,t,EP)}else if(t<TI)pop('OMBRO DELE',106,3,AM,t,OM);else if(t>TI+.44){pop('PEGOU',104,4,V,t,TI+.44);abate('VOCÊ',AZ,'ELE','#ff8a7e',t-TI-.44)}
  if(t>OM&&t<TI&&G&&G.vis){const X=(G.mx-lx)*zz,Y=(G.y+G.h*.3-ly)*zz;for(let k=0;k<2;k++){seta2(X+34-pisca(t,6)*4,Y+k*0,AM)}}return}
 if(i==4){const M=quando('mesma',2),Q=quando('mais'),VP=quando('vê',3),s=passo(t,quando('mesma'),2.1),x=mix(-.72,-.1,s),g=t<M?0:t<Q-.7?passo(t,M,.4):2,o=planta(t,x,g);
  pop(t<Q?'MESMA QUINA':'MAIS LONGE',36,3,'#fff',t,t<Q?0:Q);if(t>=VP)pop('VÊ PRIMEIRO',62,3,AM,t,VP);else if(t<Q&&t>M)pop('MESMA HORA',62,3,AM,t,M);
  if(t>Q-.6){const h=Math.round((o.q2[1]-o.el[1])*passo(t,Q-.6,.5));R(56,o.q2[1]-h,3,h,'#ff5a4e');R(51,o.q2[1]-h,13,3,'#ff5a4e');T('5 M',48,170,2,VM,'r')}if(t>Q-.6){R(56,o.q1[1],3,o.me[1]-o.q1[1],AZ);R(51,o.me[1]-2,13,3,AZ);T('1 M',48,o.q1[1]+8,2,AZ,'r')}
  placa('ELE',o.el[0]-34,o.el[1]-4,1,VM);placa('VOCÊ',o.me[0]-38,o.me[1]-4,1,AZ);if(t>VP){const a=o.me[0]+8,b=o.me[1],r=12+pisca(t,6)*2;for(let k=0;k<24;k++)if(k%3)disco(a+Math.cos(k*.262)*r,b+Math.sin(k*.262)*r,1,AM);placa('SEU OMBRO',198,b-4,1,AM)}return}
 if(i==5){const q=p=>depois(p,5),QU=q('quina'),SA=q('sacada'),PE=depois('pega',5,2),x=-.55,h=t-PE,g=ez((t-SA+.35)/.55),cam={x,y:-LONGE,ang:mix(.1,.285,g),hor:mix(0,30,g)+(h>0?-Math.max(0,1-h/.2)*10:0)};if(h>0)treme(h,6);
  const G=mundo(cam,[{x:3.02,y:7.4,z:2.85,t:'ele',semSombra:1}])[0],zz=1+1.1*g,lw=AW/zz,lh=AH/zz;pinta(0,0,AW,AH,cl((G.x-lw/2)/(AW-lw||1))*(AW-lw)*g,(224-lh*.467)*g,lw,lh);arma(t,0,0,g*.35);mira(V);
  const mir=(v,k)=>cl(k),X=(G.x-cl((G.x-lw/2)/(AW-lw||1))*(AW-lw)*g)*zz,Y=(G.y-(224-lh*.467)*g)*zz;
  if(h>0&&h<.12){disco(X-6,Y+26,9,'#ffb03a');disco(X-6,Y+26,5,'#fff')}
  if(h>0){R(-9,-9,AW+18,AH+18,`rgba(214,34,30,${.42*(1-cl(h/.7))+.12})`);arco(.5,h)}painel(h>0?22:100,30,33);radar(8,34,58,[x,-LONGE],t>SA-.2?[3.02,7.4]:null,4.2,1.2);
  if(t<SA-.3){pop('LONGE DEMAIS',104,2,'#fff',t,q('longe'));if(t>QU){placa('QUINA: OK',135,130,1,V)}}else pop('A SACADA',104,3,VM,t,SA-.3);if(g>.9){const e=G.w*zz/2+6,k=pisca(t,5)*2;quadro(X,Y-6-k,e+k,G.h*zz*.62+8+k*2,'#ff5a4e')}return}
 if(i==6){const q=p=>depois(p,6),PA=q('passo'),SO=q('some'),CO=q('continua'),LU=q('lugar'),s=ez((t-PA)/1.0),x=mix(-.55,-2.75,s),g=1-ez((t-CO)/.6),cam={x,y:-LONGE,ang:mix(mix(.285,.37,s),.36,1-g),hor:30*g+(s>0&&s<1?Math.sin(t*15)*1.5:0)};
  const G=mundo(cam,[{x:3.02,y:7.4,z:2.85,t:'ele',semSombra:1}])[0],zz=1+1.1*g,lw=AW/zz,lh=AH/zz,lx=cl((G.x-lw/2)/(AW-lw||1))*(AW-lw)*g;pinta(0,0,AW,AH,lx,(224-lh*.467)*g,lw,lh);arma(t,s>0&&s<1,0,g*.35);mira(V,s>0&&s<1?4:0);painel(22,30,30);radar(8,34,58,[x,-LONGE],G.vis?[3.02,7.4]:null,4.2,1.2);
  if(t<CO){if(t>SO||!G.vis)pop('SUMIU',104,3,V,t,t>SO?SO-1:t-1);else pop('PRO LADO',104,3,'#fff',t,PA);const X=(G.x-lx)*zz,Y=(G.y-(224-lh*.467)*g)*zz;if(G.vis)quadro(X,Y-6,G.w*zz/2+6,G.h*zz*.62+8,'#ff5a4e');if(s>0&&s<1)for(let k=0;k<3;k++)seta2(70-k*16-Math.floor(t*12)%4*2,250,k?'#c8a02c':AM)}
  else{pop('LONGE E ESCONDIDO',104,2,'#fff',t,CO);if(t>LU){const e=ponto(cam,0,0,1.5);placa('SÓ AQUI',Math.min(216,e.x+42),e.y-26,1,AM);linha(e.x+3,e.y-70,e.x+3,e.y+70,AM,2,3)}}return}
 if(i==7){const q=p=>depois(p,7),DE=q('devagar'),OM=q('ombro'),JO=q('joga'),LZ=q('luz')+.22,RA=q('rápido'),x0=-.62;let x=x0;
  if(t<JO)x=mix(x0,CP.x+.05,ez((t-DE+.2)/1.1));else x=mix(CP.x+.05,x0,ez((t-JO)/.3))+(t>RA-.1?(.62+.42)*ez((t-RA+.1)/.4):0);
  const TI=RA+.42,nt=Math.floor((t-TI)/.13),k=(t-TI)/.13-nt,tiro=t>TI&&nt<3?1-k:0,cai=ez((t-TI-.4)/.35),ex=t<JO?x:CP.x,sai=ez((t-RA+.1)/.4)*(t>RA-.1?1:0),cam={x,y:-PERTO,ang:mix(.06,Math.atan2(ex+.05-x,6.45),sai),hor:-tiro*4+(sai>0&&sai<1?Math.sin(t*20)*2:0)};
  const G=mundo(cam,[{x:ex,y:.5+LONGE,t:'ele',cai,dor:tiro>.5}],tiro>.5&&nt==0?.5:0)[0],zz=1+.9*ez((t-RA-.1)/.3),lw=AW/zz,lh=AH/zz;pinta(0,0,AW,AH,zz>1?cl((G.x-lw/2)/(AW-lw))*(AW-lw):0,(224-lh*.467),lw,lh);
  // granada: sai da mão, passa pela quina e quica do outro lado
  const gt=(t-JO-.12)/(LZ-JO-.12);if(gt>0&&gt<1){const P=ponto(cam,mix(x+.25,.75,gt),mix(-.3,3.4,gt),1.5+1.5*gt*(1-gt)*2.4-1.35*gt*gt);const r=Math.max(2,Math.round(16/P.d));disco(P.x,P.y,r+1,INK);disco(P.x,P.y,r,'#7f8a98');R(P.x-r,P.y-1,r*2+1,Math.max(1,r>>1),'#e8e2d0');R(P.x-1,P.y-r-2,3,3,'#4a4858')}
  const fl=t-LZ;arma(t,sai>0&&sai<1,tiro,t>JO&&t<LZ?.35*ez((t-JO)/.2):.35*(1-cl(fl/.3))*(t>=LZ));mira(V,tiro*4);if(tiro>.5)acerto('#fff');
  if(t<RA-.15){const Q=visaoDele([x,-PERTO],[ex,.5+LONGE],142,134,118,130);if(fl>0)R(142,134,118,130,`rgba(255,255,255,${1-.25*cl(fl/2)})`);if(t<JO&&t>OM){xis2(201,200,'#ff5a4e');placa('SEU OMBRO',201,272,1,'#fff','#b8402e')}if(fl>.1)T('CEGO',201,192,3,'#ff5a4e')}
  if(fl>0&&fl<.7)R(0,0,AW,AH,`rgba(255,255,240,${.62*(1-cl(fl/.7))})`);painel(100,30-Math.min(3,Math.max(0,nt+1)),24);radar(8,34,58,[x,-PERTO],cai>.9?null:[ex,5.5],6.4);
  if(t<DE)pop('ELE LONGE',104,2,VM,t,q('longe'));else if(t<JO)pop('DEVAGAR, NÃO',104,2,VM,t,DE);else if(t<RA)pop('LUZ PRIMEIRO',104,2,AM,t,JO);else if(t<TI+.35)pop('SAI RÁPIDO',104,3,'#fff',t,RA);else{pop('PEGOU',104,4,V,t,TI+.35);abate('VOCÊ',AZ,'ELE','#ff8a7e',t-TI-.35)}return}
 if(i==9||i==10){const pt=i==9,q=p=>depois(p,i),d=pt?PERTO:LONGE,x0=pt?-.62:-3.34,PA=q('passo'),AB=q('abre'),s=ez((t-PA)/.5),x=x0+.42*s,ALV=[[2.7,4.4],[1.72,3.2],[1,2.2]],lim=(X,y)=>X-X*(y+d)/d;
  const mais=pt?0:ez((t-q('olha')-.1)/.45)+ez((t-q('cada')+.1)/.45),xx=x+.84*mais*(pt?0:1),o=planta(t,xx,0,20,205,d,1),f=(a,b)=>[150+a*20,205-b*20];
  c.save();c.globalAlpha=.35+.12*pisca(t,4);const A=f(lim(x0,5.7),5.7),B=f(lim(xx,5.7),5.7),z=f(0,0);if(s>0)poli(c,[z,[Math.min(206,A[0]),A[1]],[B[0],B[1]]],AM);c.restore();
  let n=0;ALV.forEach(([a,b])=>{const v=a>=lim(xx,b),[X,Y]=f(a,b);n+=v;disco(X,Y,6,INK);disco(X,Y,5,v?'#ff5a4e':'#57505e');disco(X,Y,3,v?'#fff':'#6c6474');disco(X,Y,1,v?'#ff5a4e':'#57505e')});
  const[a1]=f(x0,-d),[a2]=f(xx,-d);R(a1,o.me[1]+13,Math.max(1,a2-a1),2,AM);placa('VOCÊ',pt?o.me[0]-34:Math.max(24,o.me[0]-30),o.me[1]-3,1,AZ);
  if(pt){t<q('colado')?(pop('TREINO',36,3,AM,t,D.b[9]),pop('MAPA VAZIO',62,2,'#fff',t,q('mapa'))):(pop('COLADO',36,3,VM,t,q('colado')),t>AB&&pop(n+' DE UMA VEZ',62,2,'#fff',t,AB))}
  else{pop('DE LONGE',36,3,AZ,t,q('longe'));if(t>AB)pop('UM DE CADA VEZ',62,2,'#fff',t,AB)}T(''+n,40,130,7,n?AM:'#8d86a8');T('ALVOS',40,186,1,'#fff');return}
 if(i==8){const CS=quando('counter-strike'),VA=quando('valorant'),FF=quando('free'),CA=quando('câmera'),z=passo(t,FF-.15,.8),x=-.34;
  const GG=mundo({x:mix(x,x+.62,z),y:mix(-PERTO,-PERTO-2.5,z),z:mix(1.62,2.05,z),ang:mix(.06,-.02,z),hor:-14*z},z>.12?[{x,y:-PERTO,t:'costas'},{x:-.12,y:5.6,t:'ele'}]:[]);pinta();
  if(z<1)arma(t,0,0,z);if(z<.5){mira();painel(100,30,35);if(t>CS)placa('COUNTER-STRIKE',135,104,2,'#fff');if(t>CS)ok2(135,82,V);if(t>VA)placa('VALORANT',135,140,2,'#fff')}
  else{mira('#fff',0,218);pop('FREE FIRE',84,3,AM,t,FF);if(t>CA)pop('CÂMERA DE FORA',112,2,'#fff',t,CA);if(t>quando('atrás',2)){{const k=pisca(t,5)*2,e=GG[1],a=e.x-15-k,b=e.y-6-k,A=e.x+14+k,B=e.y+e.h+4+k;for(const[X,Y,w,h]of[[a,b,9,3],[a,b,3,9],[A-6,b,9,3],[A,b,3,9],[a,B,9,3],[a,B-6,3,9],[A-6,B,9,3],[A,B-6,3,9]]){R(X-1,Y-1,w+2,h+2,INK)}for(const[X,Y,w,h]of[[a,b,9,3],[a,b,3,9],[A-6,b,9,3],[A,b,3,9],[a,B,9,3],[a,B-6,3,9],[A-6,B,9,3],[A,B-6,3,9]])R(X,Y,w,h,AM);placa('JÁ VÊ ELE',e.x+58,e.y+18,1,AM)}}}return}
 if(i==11){const TR=quando('três'),n=cl((t-TR)/1.5)*3,e=Math.floor(n)+ez(n%1),d=mix(PERTO,LONGE,Math.min(3,e)/3);mundo({x:mix(-.62,-.55,Math.min(1,e/3)),y:-d,ang:.06+.1*passo(t,D.d-1.4,.8),hor:n<3?Math.sin(n*PI*2)*4:0});pinta();arma(t,n>0&&n<3);mira(V,n>0&&n<3?4:0);painel(100,30,Math.max(14,18-Math.floor(u)));radar(8,34,58,[-.6,-d],null,6.4,.2);
  if(t>TR){pop('3 PASSOS',104,3,AM,t,TR);pop('PRA TRÁS',130,3,'#fff',t,quando('pra'))}const m=Math.min(3,Math.ceil(n));if(m>0){const k=n<3?1-(n%1):0;T(''+m,226,170-Math.round(k*4),7,AM)}}
}
const seta2=(x,y,k)=>{x=Math.round(x);y=Math.round(y);for(let i=0;i<9;i++){R(x+i-1,y-i-1,1,i*2+4,INK)}R(x+8,y-4,16,9,INK);for(let i=0;i<8;i++)R(x+i,y-i,1,i*2+1,k);R(x+8,y-2,14,5,k)};
const ok2=(x,y,k)=>{linha(x-9,y,x-3,y+7,INK,6);linha(x-3,y+7,x+11,y-9,INK,6);linha(x-9,y,x-3,y+7,k,3);linha(x-3,y+7,x+11,y-9,k,3)};
/* efeitos sonoros: mesmo relógio da cena */
function eventos(){const q=quando,e=[],p=(a,b,n)=>{for(let k=0;k<n;k++)e.push([a+(b-a)*k/n,'passo',k%2])};p(.02,1.05,6);e.push([MORTE,'tiro_longe'],[MORTE+.01,'impacto'],[MORTE+.06,'zumbido'],[D.b[1],'troca'],[D.b[1]+.12,'abre'],[q('encostado'),'bip'],[q('inimigo'),'bip2']);p(q('dois'),q('dois')+1.4,5);e.push([q('já'),'alerta'],[q('ombro'),'bip2'],[q('parede',2)-.25,'trava']);p(q('inverte'),q('inverte')+1.1,4);p(q('perto')+.1,q('ombro',2),4);e.push([q('ombro',2),'alerta']);const T=q('dele')+.12;for(let k=0;k<4;k++)e.push([T+k*.11,'tiro']);for(let k=0;k<4;k++)e.push([T+.3+k*.11,'capsula']);e.push([T+.44,'abate'],[T+.62,'queda'],[D.b[4],'troca'],[q('mesma',2),'abre'],[q('mais')-.6,'bip'],[q('vê',3),'abate']);e.push([D.b[8],'troca'],[q('counter-strike'),'trava'],[q('valorant'),'trava'],[q('free')-.15,'puxa'],[q('atrás',2),'bip'],[D.b[11],'troca']);{const w=(p,i,n)=>depois(p,i,n),b=D.b;e.push([b[5],'troca'],[w('quina',5),'trava'],[w('sacada',5)-.3,'alerta'],[w('pega',5,2),'tiro_longe'],[w('pega',5,2)+.01,'impacto']);p(w('passo',6),w('passo',6)+1,3);e.push([w('some',6),'abate'],[w('lugar',6),'bip'],[b[7],'troca'],[w('ombro',7),'alerta'],[w('joga',7),'pino'],[w('luz',7)-.02,'quica'],[w('luz',7)+.22,'luz'],[w('luz',7)+.3,'zumbido']);p(w('rápido',7)-.1,w('rápido',7)+.3,3);const T=w('rápido',7)+.42;for(let k=0;k<3;k++)e.push([T+k*.13,'tiro'],[T+.3+k*.13,'capsula']);e.push([T+.35,'abate'],[T+.65,'queda'],[b[9],'troca'],[b[9]+.1,'abre'],[w('passo',9),'passo',0]);for(let k=0;k<3;k++)e.push([w('passo',9)+.12+k*.09,'alvo']);e.push([b[10],'troca'],[w('passo',10),'passo',0],[w('passo',10)+.2,'alvo'],[w('olha',10)+.1,'passo',1],[w('olha',10)+.35,'alvo'],[w('cada',10)-.1,'passo',0],[w('cada',10)+.2,'alvo'])}const Z=q('três');for(let k=0;k<3;k++)e.push([Z+k*.5+.1,'passo',k%2],[Z+k*.5+.12,'conta',k]);return e}
function desenha(ctx,t,D){c=ctx;W_=D.w;t=Math.min(Math.max(t,0),D.d-.001);let i=D.b.length-1;while(i&&t<D.b[i])i--;const u=t-D.b[i],L=(D.b[i+1]??D.d)-D.b[i];c.imageSmoothingEnabled=false;c.save();cena(t,i,u,L);c.restore();legenda(t,D.w,D.b,i)}
