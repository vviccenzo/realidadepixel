/* Recarga: desde março de 2026 o pente vai embora com as balas. Tudo é função de t. */
MAPA=[[-6,13,-1.2,13.6,0,4.4,0],[1.2,13,6,13.6,0,4.4,0],[-1.2,13,1.2,13.6,2.9,4.4,0],[-6,12.9,6,13,4.4,4.6,6],[-1.45,12.9,-1.2,13,0,3.1,6],[1.2,12.9,1.45,13,0,3.1,6],[-1.45,12.9,1.45,13,2.9,3.15,6],
[-9,22,9,22.6,0,6,1],[-5.2,-6,-4.6,13,0,5,1],[4.6,-6,5.2,6.5,0,5.2,0],[4.6,8.4,5.2,13,0,5.2,0],[4.5,-6,4.6,6.5,5.2,5.4,6],[4.6,6.5,5.2,8.4,2.7,5.2,0],[8,3,8.6,12,0,5,0],[-7,-6.6,7,-6,0,5,0],
[-3.1,2.2,-.45,3.5,0,1.25,2],[-2.9,2.35,-.6,3.35,1.25,2.35,2],[2.7,10.2,3.95,11.45,0,1.25,2],[2.9,10.4,3.8,11.3,1.25,2.1,2],[-4.5,9.8,-3.3,11,0,1.2,2],
[-4.6,5,-3.5,8,2.7,2.82,5],[3.6,1.5,4.6,4.6,2.75,2.87,5],[2,12.6,4,12.95,3.3,3.42,7],
{r:.34,x:4.1,y:5.7,z0:0,z1:.98,tx:4},{r:.34,x:-3.9,y:3.9,z0:0,z1:.98,tx:4},{r:.34,x:1.9,y:12.4,z0:0,z1:.98,tx:4}];
CARTAZ=[42.2,1.42];
const CX=.35,ESC=-1.75,rel=t=>58-Math.floor(t*.55),HUD=(v,b,t,pen=3)=>painel(v,b,rel(t),[7,6],pen);
/* rajada: n tiros a partir de a; devolve quantos saíram e o recuo */
const raj=(t,a,n,e=.13)=>{const k=Math.floor((t-a)/e),f=(t-a)/e-k;return{n:t<a?0:Math.min(n,k+1),r:t>=a&&k<n?1-f:0,k}};
/* poeira onde a bala bate na parede do fundo */
const poeira=(cam,r,t,a,e=.13)=>{for(let j=0;j<r.n;j++){const h=t-a-j*e;if(h<0||h>.6)continue;const P=ponto(cam,-1.9+rui(j,3)*.5+(j%2)*4,12.95,1.2+rui(j,5)*1.4);for(let m=0;m<6;m++){const q=h/.6;R(P.x+(rui(j,m)-.5)*34*q,P.y+(rui(m,j)-.6)*22*q+q*q*12,Math.max(1,4-q*4),Math.max(1,4-q*4),m%2?'#e8d2a4':'#b98a5c')}R(P.x-1,P.y-1,3,3,INK)}};
const olha=(cam,gente,cl_=0)=>{const g=mundo(cam,gente,cl_);pinta();return g};
const vivo=(t,x=CX,y=0,o={})=>({x:x+Math.sin(t*1.3)*.03,y,ang:Math.sin(t*.9)*.015,hor:Math.sin(t*1.7)*1.2,...o});
const casa=t=>vivo(t); // pose da abertura e do fim
/* quadro curto de fundo, escurecido */
const fundo=(t,a=.62,o)=>{olha(vivo(t,CX,0,o),[]);escuro(a)};
const morte=(h)=>{R(-9,-9,AW+18,AH+18,`rgba(214,34,30,${h<.08?.7:.4})`);for(let j=0;j<9;j++){R(0,j*5,AW,2,'rgba(150,10,20,.35)');R(0,AH-j*5,AW,2,'rgba(150,10,20,.35)')}};
const lixeira=(x,y,t,a)=>{const h=t-a,s=h>0&&h<.35?Math.sin(h*50)*4*(1-h/.35):0;gira(LIXO,x+s,y,s*.012,46,0);return s};
const dorDe=(r)=>r.r>.5;
/* barra de tempo */
const barra=(x,y,w,u,k,s,q='')=>{T(s,x,y-19,2,'#fff','l');R(x-2,y-2,w+4,18,INK);R(x-1,y-1,w+2,16,'#8d86a8');R(x,y,w,14,'#231d3a');R(x,y,Math.round(w*cl(u)),14,k);R(x,y,Math.round(w*cl(u)),3,'#ffffff60');for(let i=1;i<w/12;i++)R(x+i*12,y+11,1,3,'#17122b');if(q&&u>=1)T(q,x+w-4,y,2,INK,'r',false)};
/* mapa de cima com o som se espalhando */
const mapaSom=(t,x,y,s,eu,ele,onda)=>{const e=s/15,f=radar(x,y,s,eu,ele,e,5.5);if(onda>=0){c.save();c.beginPath();c.rect(x,y,s,s);c.clip();const[a,b]=f(...eu);for(let k=0;k<4;k++){const q=((onda*1.1+k/4)%1),r=q*s*.8;c.globalAlpha=1-q*.7;for(let m=0;m<90;m++){const an=m*.0698;R(a+Math.cos(an)*r-1,b+Math.sin(an)*r-1,2,2,AM)}}c.restore()}return f};
const falta=(t,p)=>{const h=t-p;return h>0&&h<.5};
function cena(t,i,u){const q=(p,n)=>depois(p,i,n);
 if(i==0){ // cinco tiros, recarga e 25 balas na lixeira
  const RE=q('recarregou'),AC=q('acabou'),LX=q('lixo'),r=raj(t,.05,5,.16),K=.72,cai=ez((t-K)/.35),cam=casa(t);cam.hor-=r.r*5;if(r.r)treme((1-r.r)*.16,2);
  olha(cam,[{x:.3,y:6.6,t:'ele',dor:dorDe(r)&&r.k>2,cai}],r.r>.5&&r.k%2==0?.5:0);poeira(cam,r,t,.05,.16);const b=30-r.n;
  if(t<RE){arma(t,0,r.r);mira(r.r>.5&&r.k>2?'#fff':V,r.r*4);if(r.k>2&&r.r>.4)acerto('#fff');HUD(100,b,t);pop('5 TIROS',92,4,'#fff',t,.12);if(t>K)abate('VOCÊ',AZ,'ELE',VM,t-K)}
  else{const p=(t-RE)/2.2;if(p<1)recarga(t,p);else arma(t);HUD(100,p>.62?30:p>.27?0:b,t,p>.62?2:3);if(t<AC)pop('RECARREGOU',96,3,AM,t,RE);
   const d=ez((t-AC+.1)/.25);if(d>0){escuro(.72*d);const no=q('no'),g=cl((t-no)/(LX+.12-no)),y=mix(136,362,g*g);if(g<1)pente(92,y,25,g*1.1+Math.sin(t*3)*.05,1.15);lixeira(92,372,t,LX+.12);
    if(t>LX+.12)for(let k=0;k<9;k++){const h=t-LX-.12,a=k*.7-2.8;R(92+Math.sin(a)*h*90,372-h*150*(.5+rui(k,2))+h*h*330,6,2,k%2?'#e8c46a':'#d2814c')}
    const n=q('25');pop('25',138,8,AM,t,n,196);pop('BALAS',204,3,'#fff',t,n,196);if(t>LX)pop('NO LIXO',236,2,VM,t,LX,196)}}return}
 if(i==1){ // como era: a sobra volta
  const VO=q('voltava'),DA=q('dava'),TO=q('toda'),GR=q('graça');olha(vivo(t),[]);arma(t);escuro(.68);pop('ATÉ MARÇO DE 2026',58,2,AM,t,D.b[1]);
  const ida=cl((t-VO+.3)/1.0),vol=cl((t-VO-.95)/.7);let n=25,r=90;if(t<DA+.3){n=Math.round(25*(1-ida))+Math.round(30*vol);r=90+Math.round(25*ida)-Math.round(30*vol)}
  else{const T0=DA+.3,e=.62,k=Math.min(2,Math.floor((t-T0)/e)),f=(t-T0-k*e)/e,g=[4,7,3],s=g.slice(0,k).reduce((a,b)=>a+b,0);const at=Math.round(g[k]*cl(f/.4)),vo=Math.round(g[k]*cl((f-.45)/.4));n=30-at+vo;r=85-s-vo}
  // esquerda pente, direita reserva
  pente(70,112,n,Math.sin(t*2)*.03,1.15);T('NO PENTE',70,92,1,'#cfc9e4');const X=158,Y=112,W=92,H=128;caixa(X,Y,W,H,V);T('RESERVA',X+W/2,92,1,'#cfc9e4');
  for(let k=0;k<Math.min(115,r);k++){const a=k%8,b=Math.floor(k/8);R(X+6+a*10.4,Y+H-10-b*8,7,4,'#e8c46a');R(X+6+a*10.4,Y+H-8-b*8,7,2,'#b98f3c');R(X+4+a*10.4,Y+H-10-b*8,2,3,'#d2814c')}
  const voa=(g,x0,y0,x1,y1,m)=>{if(g<=0||g>=1)return;for(let k=0;k<m;k++){const h=g*1.5-k/m*.5;if(h<=0||h>=1)continue;const z=mix(x0,x1,h),w=mix(y0,y1,h)-Math.sin(h*PI)*46;R(z-1,w-1,11,6,INK);R(z,w,9,4,'#ffe08a');R(z-3,w+1,3,2,'#d2814c')}};voa(ida,70,170,200,200,16);voa(vol,200,190,70,140,16);
  contadorVelho(135,254,n,r);if(t>VO&&t<DA)pop('A SOBRA VOLTAVA',384,2,V,t,VO);else if(t>TO&&t<GR)pop('TODA HORA',384,2,'#fff',t,TO);else if(t>=GR)pop('DE GRAÇA',378,3,V,t,GR);return}
 if(i==2){ // agora: o pente cai e some
  const EM=q('embora'),IN=q('inteiro'),TI=q('tiver'),DE=q('dentro'),t0=D.b[2],g=(t-t0-.35)/.5;
  if(t<EM-.05){olha(vivo(t),[]);const p=.14+(t-t0)/2.2;recarga(t,p);HUD(100,p>.27?0:25,t)}
  else{const h=t-EM+.05;mundo({x:.2,y:.4,z:1.3,ang:.3,hor:-262});pinta();const f=cl(h/.3),b=h<.3?-190*(1-f*f):-Math.abs(Math.sin((h-.3)*9))*26*Math.exp(-(h-.3)*5),a=h<.3?-1.6+f*1.9:.3-Math.exp(-(h-.3)*5)*.25*Math.cos((h-.3)*9),so=ez((t-DE-.12)/.35);
   c.save();c.globalAlpha=1-so;c.save();c.globalAlpha=.35*(1-so);for(let j=-9;j<=9;j++){const w=Math.sqrt(1-(j/9)**2)*(58+b*.12);R(135-w,268+j,w*2,1,INK)}c.restore();pente(150,146+b,25,a,1.25);
   if(h>.3)for(let k=0;k<10;k++){const e=(h-.3)/.5;if(e<1){const an=k*.63;R(135+Math.cos(an)*70*e,262+Math.sin(an)*16*e-e*10,4-e*3,4-e*3,'#f0dcae')}}c.restore();
   if(so>0&&so<1)for(let k=0;k<26;k++)R(108+rui(k,1)*60,150+rui(k,2)*110-so*40,3,3,k%2?'#e8c46a':'#8a5630');
   if(t>TI&&so<=0){quadro(133,136,50,146,AM);T('25',224,186,4,AM);T('BALAS',224,220,1,'#fff')}if(so>.4){T('SUMIU',135,190,4,VM)}
  }pop('AGORA',62,4,'#fff',t,t0);if(t>IN)pop('VAI INTEIRO',100,2,VM,t,IN);return}
 if(i==3){ // três pentes na reserva
  const PE=q('pentes'),TR=q('três'),MA=q('maioria');fundo(t,.5);arma(t);HUD(100,30,t);
  for(let k=0;k<3;k++){const a=D.b[3]+.35+k*.32,s=ez((t-a)/.22);if(s<=0){caixa(28+k*76,128,62,132,'#4a4366');continue}caixa(28+k*76,128,62,132,t>TR+k*.14?AM:'#8d86a8');pente(62+k*76,136+(1-s)*-60,30,(1-s)*.5+Math.sin(t*2+k)*.02,.98);if(t>TR+k*.14){disco(59+k*76,262,11,INK);disco(59+k*76,262,9,AM);T(''+(k+1),59+k*76,256,2,INK,'c',false)}}
  pop('RESERVA',58,3,'#fff',t,D.b[3]);if(t<TR)pop('CONTADA EM PENTES',92,2,'#cfc9e4',t,PE-.2);else pop('3 PENTES',88,3,AM,t,TR);{const k=pisca(t,4);R(224-k,433-k,36+k*2,2,AM);R(224-k,456+k,36+k*2,2,AM);R(224-k,433-k,2,25+k*2,AM);R(258+k,433-k,2,25+k*2,AM)}return}
 if(i==4){ // três recargas à toa
  const hs=[q('três'),q('recargas')+.12,q('toa')+.05],AC=q('acabou'),SO=q('só'),AR=q('arma'),n=3-hs.filter(h=>t>h).length;
  if(t<SO-.1){fundo(t,.5);arma(t);HUD(100,30,t,n);for(let k=0;k<3;k++){const j=2-k,h=t-hs[k],X=28+j*76;caixa(X,128,62,132,h>0?'#ff5a4e':'#8d86a8');if(h<=0)pente(X+34,136,30,Math.sin(t*2+j)*.02,.98);else{if(h<.8)pente(X+34-h*30,136+h*h*560,25,-h*2.4,.98);xis(X+31,196,'#ff5a4e',cl(h/.12)*17)}}
   if(t<AC)pop('RECARGAS À TOA: '+(3-n),64,2,'#fff',t,D.b[4]);else{pop('RESERVA: 0',62,3,VM,t,AC)}T('SOBRAM '+n,135,98,2,n?AM:VM)}
  else{olha(vivo(t),[]);const s=ez((t-SO+.1)/.3);const L=recarga(t,.118+.006*Math.min(1,s),{y:232+(1-s)*200});HUD(100,30,t,0);pop('SÓ SOBRA ESTE',96,2,AM,t,SO);if(L&&s==1){quadro(L.pente[0]-2,L.pente[1]-34,34+pisca(t,4)*2,70,AM);if(t>AR-.3)placa('NA ARMA',L.pente[0]-46,L.pente[1]-52,1,AM)}pop('RESERVA: 0',122,2,VM,t,SO+.2)}return}
 if(i==5){ // recarregando com o segundo inimigo chegando
  const EN=q('enquanto'),AT=q('atira'),AI=q('segundo'),AP=q('aparece'),t0=EN-.1,p=(t-t0)/4.9,g=passo(t,AI-.1,.55),M=AP+.38,h=t-M,ex=mix(6.6,2.9,passo(t,AI-.1,1.0));
  const cam=vivo(t,CX,0,{ang:.4*g,hor:h>0?-Math.max(0,1-h/.2)*12:0});if(h>0)treme(h,7);const G=olha(cam,[{x:ex,y:7.4,t:'ele'}])[0];
  if(t<t0){arma(t);mira()}else recarga(t,Math.min(.6,p),{y:232+84*g});if(h>0&&h<.12&&G){disco(G.x-5,G.y+G.h*.4,9,'#ffb03a');disco(G.x-5,G.y+G.h*.4,5,'#fff')}
  if(h>0){R(-9,-9,AW+18,AH+18,`rgba(214,34,30,${.42*(1-cl(h/.7))+.14})`);arcoDano(.1,h)}HUD(h>0?18:100,p>.27?0:12,t);
  if(t<EN)pop('PREÇO PIOR',96,3,VM,t,D.b[5]);else if(t<AI){pop('RECARREGANDO',90,2,'#fff',t,EN);R(66,112,138,10,INK);R(68,114,134,6,'#3a3450');R(68,114,Math.round(134*cl(p)),6,AM);if(t>AT){pop('SEM ATIRAR',132,2,VM,t,AT)}}
  else{pop('O SEGUNDO',90,3,VM,t,AI);if(G&&G.vis&&h<0)quadro(G.x,G.y-6,G.w/2+7+pisca(t,6)*2,G.h*.8,'#ff5a4e')}return}
 if(i==6){ // matou, esconde, olha o contador
  const MA=q('matou')-.1,ES=q('esconde')-.35,CO=q('contador'),OL=q('olha'),r=raj(t,MA,4),K=MA+.44,s=passo(t,ES,.75),x=mix(CX,ESC,s),mv=s>0&&s<1,cam=vivo(t,x,0,{hor:mv?Math.sin(t*20)*3:-r.r*5,ang:0});
  olha(cam,[{x:.5,y:9.5,t:'ele',dor:dorDe(r),cai:ez((t-K)/.35)}],r.r>.5&&r.k==0?.5:0);poeira(cam,r,t,MA);const z=passo(t,OL-.05,.3);arma(t,mv,r.r,z*.5);mira(r.r>.5?'#fff':V,mv?5:r.r*4);if(r.r>.5)acerto('#fff');HUD(100,30-r.n,t);radar(8,34,58,[x,0],t>K?null:[.5,9.5],4,5);
  if(t<ES){if(t>K){pop('MATOU UM',100,3,V,t,K);abate('VOCÊ',AZ,'ELE',VM,t-K)}}else if(z<=0){pop('1',88,4,AM,t,ES,88);pop('ESCONDE',94,3,'#fff',t,ES,176)}
  else{pop('2',88,4,AM,t,OL-.05,74);pop('OLHA QUANTAS',98,2,'#fff',t,OL-.05,170);const y=mix(420,170,z);contador(135,y,26,3);if(t>CO-.1)quadro(135,y-8,76+pisca(t,5)*2,62,AM);for(let k=0;k<5;k++)linha(135+(k-2)*18,y+52,214+(k-2)*8,434,'rgba(255,210,63,.25)',1,4)}return}
 if(i==7){ // decisão: dá pra mais um ou não
  const NA=q('não'),SO=q('sobrou'),NI=q('ninguém'),SI=q('sim'),a0=D.b[7];
  if(t<SO-.12){const TI=NA+.62,r=raj(t,TI,4,.12),s=passo(t,NA-.05,.6),x=mix(ESC,CX,s),mv=s>0&&s<1,K=TI+.4,cam=vivo(t,x,0,{ang:.02*s,hor:mv?Math.sin(t*20)*3:-r.r*5});olha(cam,[{x:.55,y:8.4,t:'ele',dor:dorDe(r),cai:ez((t-K)/.3)}],r.r>.5&&r.k==0?.5:0);poeira(cam,r,t,TI,.12);arma(t,mv,r.r,.5*(1-s));mira(r.r>.5?'#fff':V,mv?5:r.r*4);if(r.r>.5)acerto('#fff');HUD(100,26-r.n,t);radar(8,34,58,[x,0],s>.6&&t<K?[.55,8.4]:null,4,5);
   if(t<NA){pop('DÁ PRA MAIS UM?',100,2,'#fff',t,a0);contador(135,170,26,3,V);okk(225,196,V)}else if(t<K)pop('NÃO RECARREGA',100,2,V,t,NA);else{pop('PEGOU',98,4,V,t,K);abate('VOCÊ',AZ,'ELE',VM,t-K)}}
  else{const p=(t-SI+.1)/2.2,cam=vivo(t,ESC,0,{ang:.22*Math.sin((t-SO)*1.5)*(t<SI?1:0)});olha(cam,[]);if(p>0)recarga(t,p,{cai:true});else arma(t,0,0,.3);HUD(100,p>.62?30:p>.27?0:6,t,p>.62?2:3);const f=radar(8,34,58,[ESC,0],null,4,5);
   if(t<SI-.1){pop('SÓ 6',98,4,VM,t,SO);contador(135,170,6,3,VM);if(t>NI){const y=34;for(const[X,Y,w,h]of[[6,32,62,2],[6,92,62,2],[6,32,2,62],[66,32,2,62]])R(X,Y,w,h,AM);placa('NINGUÉM',37,104,1,V)}}else pop('AÍ SIM',98,4,V,t,SI)}return}
 if(i==8){ // acabou no meio da briga: pistola
  const AC=q('acabar'),PU=q('puxa'),SA=q('sacar'),RE=q('recarregar');
  if(t<SA-.1){const r=raj(t,D.b[8]+.05,4,.13),Z=D.b[8]+.6,P1=PU+.55,rp=raj(t,P1,3,.2),K=P1+.42,g=passo(t,PU-.05,.25),v=passo(t,PU+.2,.3),ex=.2+Math.sin((t-D.b[8])*2.1)*.55*(1-cl((t-K+.3)/.2))+0,cam=vivo(t,CX,0,{hor:-(r.r+rp.r)*5});
   const tomou=t>Z+.55,G=olha(cam,[{x:ex,y:7.6,t:'ele',dor:rp.r>.5,cai:ez((t-K)/.3)}],(r.r>.5&&r.k==0)||(rp.r>.5&&rp.k==0)?.5:0)[0];poeira(cam,r,t,D.b[8]+.05);if(tomou&&t<Z+.67&&G){disco(G.x-5,G.y+G.h*.4,8,'#ffb03a');disco(G.x-5,G.y+G.h*.4,4,'#fff')}
   if(g<1)arma(t,0,r.r,g);if(v>0)pistola(t,rp.r,1-v);mira(rp.r>.5?'#fff':V,(r.r+rp.r)*4);if(rp.r>.5)acerto('#fff');if(tomou&&t<Z+1.2){R(0,0,AW,AH,`rgba(214,34,30,${.3*(1-cl((t-Z-.55)/.6))})`);arcoDano(0,t-Z-.55)}
   HUD(tomou?64:100,v>0?12-rp.n:4-r.n,t);if(t<PU){if(t>Z){pop('0 BALAS',96,4,VM,t,Z)}}else if(t<K)pop('PISTOLA!',96,4,AM,t,PU);else{pop('PEGOU',96,4,V,t,K);abate('VOCÊ',AZ,'ELE',VM,t-K)}}
  else{const s=t-SA,s2=t-RE;fundo(t,.66);if(s2<0)pistola(t,0,1-ez(s/.9));else recarga(t,Math.min(.99,s2/2.4),{y:250});pop('QUEM É MAIS RÁPIDO?',52,2,'#fff',t,SA-.1);barra(24,98,92,s/1.0,V,'PISTOLA');if(s>1)T('1 S',126,98,2,V,'l');barra(24,144,222,s2/2.37,'#ff8a5e','RECARGA');if(s2>1.6)T('MAIS DE 2 S',246,125,2,VM,'r');for(const X of[116])for(let j=0;j<18;j++)if(s>1)R(X,94+j*4,1,2,'#fff')}return}
 if(i==9){ // recarga em silêncio
  const SI=q('silêncio'),SE=q('segurar'),BO=q('botão'),MA=q('mas'),DO=q('dobro'),ES=q('escondido'),t0=D.b[9],eu=[ESC,1],ele=[2.2+Math.sin(t*.8)*.4,8.6];olha(vivo(t,ESC,0),[]);escuro(.38);
  const p=t<SI-.1?.1+(t-t0)/2.2:Math.min(.97,(t-SI+.1)/5);recarga(t,p,{y:256});HUD(100,p>.62?30:p>.27?0:6,t,p>.62?1:2);
  if(t<MA){const S=108,X=81,Y=70,on=t<SI-.1;mapaSom(t,X,Y,S,eu,ele,on?(t-t0):-1);if(on){pop('SETEMBRO DE 2026',46,2,AM,t,t0);if(t>t0+.7)placa('ELE OUVE',X+S-14,Y+S+6,1,'#fff','#b8402e')}else{pop('EM SILÊNCIO',42,3,V,t,SI);placa('ELE NÃO OUVE',135,Y+S+6,1,V)}
   if(t>SE-.1){const x=226,y=128,h=cl((t-SE)/1.3),d=2;caixa(x-17,y-17+d,34,32,AM);T('R',x,y-9+d,3,'#fff');for(let k=0;k<40*h;k++){const a=-PI/2+k*.157;R(x+Math.cos(a)*27-2,y+Math.sin(a)*27-2,4,4,V)}placa('SEGURA',x-1,y+38,1,AM)}}
  else if(t<ES-.35){pop('QUASE O DOBRO',56,3,VM,t,DO-.3);barra(24,112,118,(t-MA)/.75,V,'NORMAL');barra(24,158,222,(t-MA)/1.42,'#ff8a5e','EM SILÊNCIO')}
  else{pop('SÓ BEM ESCONDIDO',46,2,AM,t,ES-.35);const f=mapaSom(t,81,70,108,eu,ele,-1),[a,b]=f(...eu),k=pisca(t,5)*2;quadro(a,b-12-k,13+k,24+k*2,AM);placa('VOCÊ',a,b+20,1,AZ);const[m,n]=f(...ele);placa('ELE',m,n-18,1,VM)}return}
 if(i==10){ // o vício: visual antigo, anos passando
  const MO=q('mais'),NA=q('nada'),VI=q('vinte'),e=1.05,k=(t-D.b[10])/e;mundo(vivo(t),[]);const m=5,v=cena.v??=document.createElement('canvas');v.width=AW/m;v.height=AH/m;const g=v.getContext('2d');g.drawImage(FC,0,0,AW/m,AH/m);c.imageSmoothingEnabled=false;c.drawImage(v,0,0,AW,AH);R(0,0,AW,AH,'rgba(70,90,40,.34)');recarga(t,.1+.8*(k%1),{y:236});for(let y=0;y<AH;y+=4)R(0,y,AW,1,'rgba(10,8,20,.2)');
  if(t<MO-.1)pop('O VÍCIO',72,4,'#fff',t,D.b[10]);else{const a=2000+Math.round(25*cl((t-MO+.1)/2.1));T(''+a,135,60,5,AM);pop('MAIS DE 20 ANOS',104,2,'#fff',t,VI)}
  if(t>q('custava'))pop('CUSTO: 0',126,3,V,t,q('custava'));for(let j=0;j<Math.min(8,Math.floor(k*2)+1);j++)T('+',30+j*30,160+Math.round(Math.sin(t*6+j)*2),2,V);return}
 if(i==11){ // caderno da partida
  olha(vivo(t),[]);arma(t);escuro(.72);const CO=q('contando'),FO=q('fora'),L=[25,18,22],n=L.map((x,k)=>cl((t-CO+.25-k*.55)/.35)),tot=Math.round(L.reduce((a,x,k)=>a+x*n[k],0));pop('CONTA AS BALAS',52,2,'#fff',t,D.b[11]);
  R(30,78,142,176,INK);R(32,80,138,172,'#efe4c6');for(let y=0;y<8;y++)R(32,100+y*20,138,1,'#b7c6d8');R(50,80,1,172,'#e09a8e');for(let k=0;k<7;k++){disco(42+k*20,79,3,INK);disco(42+k*20,79,1,'#8f94aa')}
  L.forEach((x,k)=>{T('ROUND '+(k+1),56,92+k*32,1,'#4a4366','l',false);if(n[k]>0){T(''+Math.round(x*n[k]),162,88+k*32,2,'#b8402e','r',false)}});R(56,186,108,2,'#4a4366');T('FORA',56,206,2,'#4a4366','l',false);T(''+tot,164,199,3,'#b8402e','r',false);
  L.forEach((x,k)=>{const h=(t-CO+.1-k*.55)/.42;if(h>0&&h<1)pente(222,mix(96,352,h*h),x,h*.9,.62)});lixeira(214,372,t,[0,1,2].map(k=>CO-.1+k*.55+.42).filter(x=>x<=t).pop()??1e9);if(t>FO)placa('QUANTAS?',100,236,1,AM);return}
 if(i==12){ // morreu recarregando e volta ao começo
  const RE=q('recarregou'),MO=q('morreu'),F=D.d-.34,t0=D.b[12],h=t-MO;
  if(t>=F){const cam=casa(t-D.d);olha(cam,[{x:.3,y:6.6,t:'ele'}]);arma(t-D.d);mira();HUD(100,30,0);escuro(.8*(1-cl((t-F)/.2)));return}
  const p=.1+(t-t0-.2)/5,ex=mix(-1.6,.2,passo(t,RE-.25,.6)),z=ez(h/.5);if(h>0)treme(h,7);olha({x:CX,y:0,z:mix(1.62,.42,z),ang:Math.sin(t*.9)*.015,hor:-46*z},[{x:ex,y:14.2-passo(t,RE-.25,.6)*3,t:'ele'}]);
  if(h<0)recarga(t,Math.min(.6,p),{y:232+84*passo(t,RE-.45,.4)});else{morte(h);arcoDano(0,h)}HUD(h>0?0:100,p>.27?0:21,t);if(h>0)abate('ELE',VM,'VOCÊ',AZ,h);
  if(h<0){pop('QUANTAS TINHA?',92,2,'#fff',t,q('quantas'));if(t>q('última'))T('?',135,120+Math.round(Math.sin(t*8)*2),6,AM)}else{pop('E MORREU?',96,3,'#fff',t,MO);T('TINHA 21',135,132,2,AM)}}
}
const contadorVelho=(x,y,n,r)=>{caixa(x-58,y,116,34);T(''+n,x-8,y+10,2,'#fff','r');T('/',x-2,y+10,2,'#8d86a8','l');T(''+r,x+12,y+10,2,'#e8c46a','l')};
/* efeitos sonoros: mesmo relógio da cena */
function eventos(){const e=[],w=depois,b=D.b,ti=(a,n,g=.13,s='tiro')=>{for(let k=0;k<n;k++)e.push([a+k*g,s],[a+.28+k*g,'capsula'])},ps=(a,z,n)=>{for(let k=0;k<n;k++)e.push([a+(z-a)*k/n,'passo',k%2])},re=(a,d=2.2)=>e.push([a+.27*d,'solta'],[a+.44*d,'queda'],[a+.6*d,'encaixa'],[a+.77*d,'ferrolho']);
 ti(.05,5,.16);e.push([.72,'abate'],[1.02,'queda']);re(w('recarregou',0));e.push([w('25',0),'bip2'],[w('lixo',0)+.12,'lata']);
 e.push([b[1],'abre'],[w('voltava',1)-.3,'moedas'],[w('voltava',1)+.95,'moedas'],[w('graça',1),'abate']);for(let k=0;k<3;k++)e.push([w('dava',1)+.58+k*.62,'encaixa']);
 e.push([b[2],'troca'],[b[2]+.29,'solta'],[w('embora',2)+.25,'lata'],[w('dentro',2)+.15,'puxa'],[b[3],'abre']);for(let k=0;k<3;k++)e.push([b[3]+.45+k*.32,'encaixa'],[w('três',3)+k*.14,'conta',k]);
 for(const x of[w('três',4),w('recargas',4)+.12,w('toa',4)+.05])e.push([x,'solta'],[x+.4,'queda']);e.push([w('acabou',4),'alerta'],[w('só',4)-.1,'troca'],[w('arma',4)-.3,'trava'],[b[5],'bip2']);{const a=w('enquanto',5)-.1;e.push([a+.27*4.9,'solta'],[w('atira',5),'bip2']);const s=w('segundo',5)-.1;ps(s,s+1,5);e.push([s+.1,'alerta'],[w('aparece',5)+.38,'tiro_longe'],[w('aparece',5)+.39,'impacto'])}
 {const a=w('matou',6)-.1;ti(a,4);e.push([a+.44,'abate'],[a+.75,'queda']);const s=w('esconde',6)-.35;ps(s,s+.75,4);e.push([w('olha',6)-.05,'abre'],[w('contador',6)-.1,'trava'])}
 {const n=w('não',7);e.push([b[7],'bip']);ps(n-.05,n+.55,4);ti(n+.62,4,.12);e.push([n+1.02,'abate'],[n+1.3,'queda'],[w('sobrou',7),'bip2'],[w('ninguém',7),'bip']);re(w('sim',7)-.1)}
 {ti(b[8]+.05,4);e.push([b[8]+.62,'seco'],[b[8]+.85,'seco'],[b[8]+1.15,'tiro_longe'],[w('puxa',8)-.05,'puxa'],[w('puxa',8)+.45,'ferrolho']);ti(w('puxa',8)+.55,3,.2);e.push([w('puxa',8)+.97,'abate'],[w('puxa',8)+1.25,'queda'],[w('sacar',8),'trava'],[w('sacar',8)+1,'abate']);re(w('recarregar',8),2.4);e.push([w('recarregar',8)+2.35,'bip2'])}
 re(b[9]-.22);e.push([w('silêncio',9),'abre'],[w('segurar',9),'trava'],[w('botão',9)+.9,'bip'],[w('mas',9),'troca'],[w('dobro',9),'bip2'],[w('escondido',9)-.35,'bip'],[b[10],'troca']);for(let k=0;k<4;k++)re(b[10]-.1+k*1.05,1.25);e.push([w('custava',10),'moedas'],[b[11],'abre']);for(let k=0;k<3;k++)e.push([w('contando',11)-.1+k*.55+.42,'lata']);
 e.push([b[12],'troca'],[b[12]+1.05,'solta'],[w('recarregou',12)-.2,'alerta'],[w('morreu',12),'tiro_longe'],[w('morreu',12)+.01,'impacto'],[D.d-.34,'troca']);return e.filter(x=>x[0]<D.d-.02)}
function desenha(ctx,t,D){c=ctx;W_=D.w;t=Math.min(Math.max(t,0),D.d-.001);let i=D.b.length-1;while(i&&t<D.b[i])i--;c.imageSmoothingEnabled=false;c.save();cena(t,i,t-D.b[i]);c.restore();legenda(t,D.w,D.b,i)}
