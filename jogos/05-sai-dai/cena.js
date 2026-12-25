/* Matou, sai do lugar: o próximo já mira onde você apareceu. Tudo é função de t. */
MAPA=[[-6.6,-5,-6,16,0,5,0],[6,-5,6.6,16,0,5.4,1],[-6.6,16,6.6,16.6,0,6,1],[-6,-5.6,6,-5,0,5,0],[-6,-4.95,6,-4.9,5,5.2,6],
[-1.15,2,1.15,3.2,0,1.25,2],[-.95,2.1,.95,3.1,1.25,2.2,2],[3,2,6,2.6,0,3.4,0],[2.9,1.95,6,2.65,3.4,3.55,6],[-6,3.4,-5.94,5,0,2.7,3],[-6,3.2,-5.85,3.4,0,2.95,6],[-6,5,-5.85,5.2,0,2.95,6],[-6,3.2,-5.85,5.2,2.7,2.95,6],
[-5.6,11.5,-4.3,12.8,0,1.25,2],[3.6,11.6,4.9,12.9,0,1.25,2],[3.8,11.8,4.7,12.7,1.25,2.1,2],[-2.4,15.9,-.2,16,0,2.8,3],[4.6,6,6,9,2.7,2.82,5],[-6,8,-4.7,10.6,2.7,2.82,5],
[3.6,-4.9,3.9,-1.9,0,2.6,0],{r:.34,x:5.4,y:9.6,z0:0,z1:.98,tx:4},{r:.34,x:-5.5,y:7,z0:0,z1:.98,tx:4},{r:.34,x:1.4,y:15.4,z0:0,z1:.98,tx:4},{r:.34,x:2.2,y:15.5,z0:0,z1:.98,tx:4}];
CARTAZ=[43.4,1.4];
const HUD=(v,b,t)=>painel(v,b,56-Math.floor(t*.5)),EX=-1.75,DX=1.75,E1=[-1.55,6.8],E2=[.6,11];
const pose=t=>({x:EX,y:1.1+Math.sin(t*1.3)*.02,ang:.03,hor:Math.sin(t*1.7)}),dele=(t,x=.5)=>({x,y:11,ang:PI+Math.sin(t*.9)*.01,hor:Math.sin(t*1.6)});
const mapa=(t,g)=>planta(45,66,180,240,13,0,4.9,g,t);
const icone=(x,y,n,k)=>{disco(x,y,10,INK);disco(x,y,8,k);T(''+n,x+1,y-6,2,INK,'c',false)};
const caveira=(x,y,k='#fff')=>{for(let j=-7;j<=7;j++){const w=Math.round(Math.sqrt(49-j*j));R(x-w-1,y+j,w*2+3,1,INK)}for(let j=-6;j<=5;j++){const w=Math.round(Math.sqrt(36-j*j));R(x-w,y+j,w*2+1,1,k)}R(x-4,y+4,9,6,INK);R(x-3,y+4,7,5,k);R(x-4,y-2,3,4,INK);R(x+2,y-2,3,4,INK);R(x-1,y+5,1,4,INK);R(x+1,y+5,1,4,INK)};
function cena(t,i,u){const q=(p,n)=>depois(p,i,n);
 if(i==0){ // matou; dois segundos depois morre
  const DO=q('dois'),MO=q('morre'),h=t-MO,r=raj(t,0,3,.12),z=ez(h/.5),cam=pose(t);if(h>0){treme(h,7);cam.z=mix(1.62,.45,z);cam.hor=-40*z}else cam.hor-=r.r*5;
  olha(cam,[{x:E1[0],y:E1[1],t:'ele',dor:r.r>.4,cai:ez((t-.2)/.35)},{x:mix(3.4,.1,passo(t,MO-.75,.65)),y:11,t:'ele',oculto:t<MO-.75}],r.r>.5&&r.k==0?.5:0);if(h<0){arma(t,0,r.r);mira(r.r>.5?'#fff':V,r.r*4);if(r.r>.4)acerto('#fff')}else{morte(h);arcoDano(.1,h)}HUD(h>0?0:100,30-r.n,t);
  if(t<MO-.1)abate('VOCÊ',AZ,'ELE',VM,t);else if(h>0)abate('ELE',VM,'VOCÊ',AZ,h);if(t<DO-.4)pop('MATOU!',90,4,V,t,.12);else if(h<0){const s=Math.max(0,2*(1-(t-DO+.4)/(MO-DO+.4)));T(s.toFixed(1),135,78,5,s<1?VM:AM)}else pop('MORREU',86,4,'#fff',t,MO);return}
 if(i==1){ // o amigo dele ouve e vê
  const OU=q('ouviu'),VI=q('viu'),CA=q('cair'),SA=q('sabe'),ON=q('onde'),s=passo(t,OU+.1,.5),g=passo(t,SA,.5),cam={x:mix(3.3,.9,s),y:11,ang:PI+mix(-.5,.14,s)+mix(0,.12,g),hor:Math.sin(t*2)};
  const G=olha(cam,[{x:E1[0],y:E1[1],t:'ec',cai:ez((t-VI)/.5),semSombra:0},{x:EX,y:1.1,t:'eu'}]);mira('#fff');outroLado('O AMIGO DELE');const e=G[1];
  if(e&&t<VI)ondas(e.x,e.y+10,t,AM,70);if(t<VI)pop('OUVIU',88,4,AM,t,OU);else if(t<SA)pop('VIU CAIR',88,3,'#fff',t,VI);else{pop('SABE ONDE',88,3,VM,t,SA);if(e){quadro(e.x,e.y-6,e.w/2+8+pisca(t,5)*2,e.h+10,'#ff5a4e');if(t>ON)placa('VOCÊ',e.x,e.y-24,1,AZ)}}return}
 if(i==2||i==3){ // mira parada no lugar
  const X=i==2?q('mira'):0,PA=i==2?q('procurar'):0,AP=i==3?q('aperta'):0,a=Math.atan2(EX-.5,1.1-11),cam=dele(t);cam.ang=PI-(Math.atan((EX-.5)/-12.1))*-1*-1;cam.ang=Math.atan2(EX-.5,1.1-11);cam.ang+=Math.sin(t*1.1)*.002;
  const sai=i==2?passo(t,q('já'),.4)*(1-passo(t,PA-1.2,.3)):passo(t,D.b[3]-.1,.2),r=i==3?raj(t,AP+.1,4,.12):{r:0,n:0},K=AP+.35;const G=olha(cam,[{x:mix(-.7,EX,sai),y:1.1,t:'eu',dor:i==3&&r.r>.5,cai:i==3?ez((t-K)/.35):0}],r.r>.5&&r.k==0?.4:0);
  arma(t,0,r.r);mira(i==3?'#ff5a4e':V,r.r*4);outroLado();HUD(100,30-r.n,t);if(r.r>.5)acerto('#fff');
  if(i==2){if(t<q('ele')-.1){pop('MIRA PARADA',84,3,VM,t,X);if(t>q('seu')){placa('SEU LUGAR',135,270,1,AZ);anelQ(t)}}else pop('NEM PROCURA',84,3,'#fff',t,q('ele'))}
  else{if(t<K)pop('VOCÊ FICOU',84,3,'#fff',t,D.b[3]);else{pop('CAIU',84,4,VM,t,K);abate('ELE',VM,'VOCÊ',AZ,t-K)}const on=t>AP&&t<AP+.6;R(28,196,38,52,INK);R(29,197,36,50,'#d8d2ea');R(29,197,17,20,on?'#ff5a4e':'#b4aecd');R(47,197,18,20,'#b4aecd');R(45,203,4,10,INK);R(29,218,36,1,INK);if(on)ondas(38,206,t*2,VM,26);T('SÓ CLICA',47,256,1,'#fff')}return}
 if(i==4){ // troca de lado e pega ele olhando errado
  const MU=q('muda'),EL=q('ele'),VA=q('vazio'),PE=q('pega'),OL=q('olhando'),ER=q('errado');
  if(t<EL-.1){const s=passo(t,MU-.1,1.15),cam={x:mix(EX,DX-.35,s),y:mix(1.1,.9,s),ang:.02,hor:s>0&&s<1?Math.sin(t*20)*3:0};olha(cam);arma(t,s>0&&s<1);mira(V,s>0&&s<1?5:0);HUD(100,27,t);pop('MUDA DE LADO',90,2,AM,t,MU);radar(8,34,52,[cam.x,cam.y],E2,3.4,6);for(let k=0;k<3;k++)seta(150+k*22+Math.floor(t*12)%4*2,260,k?'#c8a02c':AM,1);return}
  if(t<PE-.15){const cam=dele(t);cam.ang=Math.atan2(EX-.5,-9.9);const G=olha(cam,[{x:DX,y:1.1,t:'eu',oculto:t<VA+.25}]);arma(t);mira();outroLado();HUD(100,30,t);pop(t<VA?'ELE MIRA AQUI':'VAZIO',84,3,t<VA?'#fff':AM,t,t<VA?EL:VA);const e=G[1]||G[0];if(e){quadro(e.x,e.y-6,e.w/2+7,e.h+10,AZ);placa('VOCÊ',e.x,e.y-22,1,AZ)}return}
  const TI=OL+.55,r=raj(t,TI,4,.12),K=TI+.3,cam={x:DX,y:1.1,ang:mix(-.02,Math.atan2(E2[0]-DX,9.9),passo(t,PE,.3)),hor:-r.r*4+Math.sin(t*2)};const G=olha(cam,[{x:E2[0],y:E2[1],t:'ele',dor:r.r>.5,cai:ez((t-K)/.3)}],r.r>.5&&r.k==0?.5:0)[0];if(t<K)laser(cam,E2[0]-.2,E2[1]-.6,1.2,EX,1.6,1.3,'#ff5a4e',t);arma(t,0,r.r);mira(r.r>.5?'#fff':V,r.r*4);if(r.r>.5)acerto('#fff');HUD(100,27-r.n,t);
  if(t<TI)pop('ELE OLHA PRA LÁ',90,2,VM,t,PE);else if(t>K){pop('PEGOU',90,4,V,t,K);abate('VOCÊ',AZ,'ELE',VM,t-K)}return}
 if(i==5){ // não precisa ir longe
  const LO=q('longe'),OU=q('outro'),DO=q('dois'),QU=q('qualquer'),ES=q('espera');let x=EX,y=1.1;const a=passo(t,OU,.8),b=passo(t,DO,.7),d=passo(t,QU,1.1);x=mix(EX,DX,a);x=mix(x,EX,b);y=mix(1.1,1.1,a)-1.7*b;x=mix(x,2.4,d);y=mix(y,1.2,d);
  olha(pose(t));arma(t);escuro(.6);const f=mapa(t,[{x:E2[0],y:E2[1],k:'ele',a:180+Math.atan2(E2[0]-EX,9.9)*57.3,cone:5,alc:140},{x,y,k:'eu',a:0}]);const P=f(EX,1.1);
  tracejo(P,f(DX,1.1),t>OU&&t<DO?AM:'#8d86a8',t);tracejo(P,f(EX,-.6),t>DO&&t<QU?AM:'#8d86a8',t);if(t>OU+.4)icone(P[0],P[1],'X','#ff5a4e');if(t<OU)pop('PERTO JÁ SERVE',46,2,'#fff',t,LO);else if(t<DO)pop('OUTRO LADO',37,3,AM,t,OU);else if(t<QU)pop('2 PASSOS PRA TRÁS',46,2,AM,t,DO);else pop('ELE NÃO ESPERA',46,2,V,t,QU);if(t>QU)for(const[a,b]of[[2.4,1.2],[-3.6,.4],[0,.9],[-4.8,4.2],[4.2,1]]){const p=f(a,b);disco(p[0],p[1],4+pisca(t,4),INK);disco(p[0],p[1],3,V)}return}
 if(i==6){ // escolhe antes para onde vai
  const AN=q('antes'),ES=q('escolhe'),ON=q('onde'),SE=q('sem'),RU=q('ruim'),fim=t>SE-.1;
  if(!fim){const cam={x:EX,y:.2,ang:mix(.03,.66,passo(t,ES-.1,.6)),hor:Math.sin(t*2)*1.2};olha(cam,[{x:-1.3,y:9.5,t:'ele'}]);arma(t,0,0,passo(t,ES-.1,.4)*.5);mira();HUD(100,30,t);if(t<ES)pop('ANTES DO TIRO',90,2,'#fff',t,AN);else{pop('PRA ONDE DEPOIS?',90,2,AM,t,ES);if(t>ON){const p=ponto(cam,1.6,3,.9),d=pisca(t,5)*3;for(let j=0;j<11;j++)R(p.x-j,p.y-20+(-j)+d+10,j*2+1,1,INK);for(let j=0;j<10;j++)R(p.x-9+j,p.y-22+j+d,(9-j)*2+1,2,V);R(p.x-3,p.y-38+d,7,17,V);placa('AQUI',p.x,p.y-58+d,2,V)}}}
  else{const cam={x:4.9,y:-3.9,ang:Math.sin((t-SE)*2.2)*.5+.1,hor:Math.sin(t*2)};olha(cam);arma(t);mira('#ff5a4e');HUD(100,30,t);pop('SEM SAÍDA',88,3,VM,t,SE);if(t>RU-.3)pop('POSIÇÃO RUIM',116,2,'#fff',t,RU-.3)}return}
 if(i==7){ // três trocas ou nenhuma
  const EM=q('este'),CX=q('caixa'),PA=q('parede'),PO=q('porta'),TR=q('três'),NE=q('neste'),NU=q('nenhum'),AR=q('armadilha'),c2=t>NE-.1,L=[[CX,1.7,1.1,'CAIXA'],[PA,3.7,1.2,'PAREDE'],[PO,-5.2,4.2,'PORTA']],eu=c2?[4.95,-3.2]:[-1.75,1.1];
  olha(pose(t));arma(t);escuro(.6);const f=mapa(t,[{x:E2[0],y:E2[1],k:'ele',a:180},{x:eu[0],y:eu[1],k:'eu',a:0}]),P=f(...eu);
  if(!c2){let n=0;L.forEach(([a,x,y,s],k)=>{if(t<a)return;n++;const Q=f(x,y);tracejo(P,Q,V,t);icone(Q[0],Q[1],k+1,V);placa(s,Math.min(204,Math.max(66,Q[0])),Q[1]+(k?-24:18),1,'#fff')});if(t<TR)pop('OLHA O MAPA',37,3,'#fff',t,EM);else pop('3 LUGARES',37,3,V,t,TR)}
  else{const d=pisca(t,5)*2;quadro(P[0],P[1]-13-d,14+d,27+d*2,'#ff5a4e');if(t>NU)for(const[a,b]of[[0,-26],[-26,0],[21,0]]){linha(P[0],P[1],P[0]+a,P[1]+b,VM,2);xisP(P[0]+a,P[1]+b)}if(t<AR)pop('NESTE CANTO: 0',44,2,VM,t,NE);else pop('ARMADILHA',37,3,VM,t,AR);if(t>NU)pop('SAÍDAS: 0',384,3,VM,t,NU)}return}
 if(i==8){ // mudar de um jeito diferente
  const MU=q('muda'),CA=q('cada'),SE=q('sempre'),AP=q('aprende'),L=[[1.75,1.1],[-1.75,-.6],[3.6,1.3],[-5,3.8]];let x,y,al=180;const g=t<q('se')-.1;
  if(g){const k=(t-MU)/.5,n=Math.max(0,Math.min(3,Math.floor(k))),a=n?L[n-1]:[EX,1.1],b=L[n],s=ez(k-n);x=mix(a[0],b[0],s);y=mix(a[1],b[1],s)}else{const k=(t-SE+.2)%.8/.8;x=t<AP?mix(EX,DX,ez(k*1.6)):DX;y=1.1;al=180}
  const tg=g?[0,2]:[mix(EX,DX,passo(t,AP-.5,.5)),1.1],an=Math.atan2(tg[0]-E2[0],tg[1]-E2[1])*57.3;olha(pose(t));arma(t);escuro(.6);const f=mapa(t,[{x:E2[0],y:E2[1],k:'ele',a:an,cone:g?14:5,alc:g?120:140},{x,y,k:'eu',a:0}]);
  if(g){L.forEach((p,k)=>{if(t>MU+k*.5){const Q=f(...p);icone(Q[0],Q[1]-(k==Math.floor((t-MU)/.5)?16:0),k+1,V)}});pop('CADA VEZ UM',37,3,V,t,MU)}else{tracejo(f(EX,1.1),f(DX,1.1),VM,t);if(t<AP)pop('SEMPRE DIREITA',46,2,'#fff',t,SE);else{pop('ELE APRENDE',37,3,VM,t,AP);const Q=f(DX,1.1);quadro(Q[0],Q[1]-14,15+pisca(t,5)*2,28,'#ff5a4e')}}return}
 if(i==9){ // não olha o corpo nem recarrega ali
  const FI=q('fica'),CO=q('corpo'),NE=q('nem'),RE=q('recarrega'),g=t<NE-.1,cam={x:EX,y:g?mix(1.1,4,passo(t,FI,.8)):1.1,ang:.03,hor:g?-60*passo(t,FI,.6):0};const G=olha(cam,[{x:E1[0],y:E1[1],t:'ele',cai:1}])[0];
  if(g){arma(t,0,0,.4);mira('#ff5a4e');const P=ponto(cam,E1[0]+.55,E1[1],.2),d=pisca(t,5)*2;quadro(P.x,P.y-18-d,46+d,34+d*2,'#ff5a4e');pop('NÃO OLHA O CORPO',88,2,VM,t,FI);if(t>CO)xis(P.x,P.y,'#ff5a4e',13)}else{recarga(t,.12+(t-RE+.1)/2.2);pop('NEM RECARREGA ALI',88,2,VM,t,NE);if(t>RE+.2)xis(135,238,'#ff5a4e',30)}HUD(100,g?25:(t>RE+.35?0:25),t);return}
 if(i==10){ // sai, munição, avisa
  const PR=q('primeiro'),SA=q('sai')-.1,DE=q('depois'),OL=q('olha'),AV=q('avisa')-.1,ON=q('onde'),s=passo(t,SA,.9),cam={x:mix(EX,-.15,s),y:mix(1.1,.1,s),ang:0,hor:s>0&&s<1?Math.sin(t*20)*3:Math.sin(t*2)};olha(cam);arma(t,s>0&&s<1,0,s*.35);mira(V,s>0&&s<1?5:0);HUD(100,25,t);
  const L=[['1 SAI',SA],['2 MUNIÇÃO',OL],['3 AVISA',AV]];L.forEach(([s_,a],k)=>{const on=t>a&&(k==2||t<L[k+1][1]);if(t<a)return;const y=40+k*30;R(60,y-6,150,26,INK);R(61,y-5,148,24,on?AM:'#3a3450');T(s_,70,y,2,on?INK:'#b4aecd','l',false);if(!on)okk(188,y+7,V)});
  if(t>OL&&t<AV){contador(135,170,25,3);quadro(135,162,76+pisca(t,5)*2,62,AM)}if(t>AV){bolha('UM NO FUNDO!',135,150,'#d9f3ff');const X=84,S_=92;const f=planta(X,196,102,96,5.4,0,5.5,[{x:cam.x,y:cam.y,k:'eu',a:0},{x:-4,y:-3,k:'am',a:20},{x:4.3,y:-2.5,k:'am',a:-20}]);if(t>ON){const p=f(E2[0],E2[1]);ondas(p[0],p[1],t,VM,14);disco(p[0],p[1],3,VM)}}return}
 if(i==11){ // exceção: ainda tem gente
  const EX_=q('exceção'),TE=q('tem',2),FR=q('frente'),TE2=q('termina'),PR=q('primeiro'),TI=TE2-.05,r=raj(t,TI,4,.12),K=TI+.35,ex=mix(-4.6,-.6,passo(t,TE-.1,.7)),cam={x:EX,y:1.1,ang:mix(.03,Math.atan2(-.6-EX,8.5),passo(t,TE+.2,.5)),hor:-r.r*4+Math.sin(t*2)};const G=olha(cam,[{x:E1[0],y:E1[1],t:'ele',cai:1},{x:ex,y:9.6,t:'ele',oculto:t<TE-.1,dor:r.r>.5,cai:ez((t-K)/.3)}],r.r>.5&&r.k==0?.5:0)[1];arma(t,0,r.r);mira(r.r>.5?'#fff':V,r.r*4);if(r.r>.5)acerto('#fff');HUD(100,25-r.n,t);
  if(t<TE)pop('EXCEÇÃO',88,4,AM,t,EX_);else if(t<TI){pop('AINDA TEM UM',90,3,VM,t,TE);if(G)quadro(G.x,G.y-6,G.w/2+7+pisca(t,5)*2,G.h+8,'#ff5a4e')}else{pop('TERMINA A BRIGA',90,2,V,t,TI);if(t>K)abate('VOCÊ',AZ,'ELE',VM,t-K)}return}
 if(i==12){ // conta as mortes no mesmo lugar
  const CO=q('conta'),ME=q('mesmo'),n=Math.max(0,Math.min(4,Math.floor((t-CO-.2)/.45)+1));olha(pose(t));arma(t);escuro(.6);const f=mapa(t,[{x:E2[0],y:E2[1],k:'ele',a:193,cone:5,alc:140}]),P=f(EX,1.1);const N=t<CO+.2?0:n;for(let k=0;k<N;k++){const h=ez((t-CO-.2-k*.45)/.18);caveira(P[0]-10+(k%2)*20,P[1]-8+Math.floor(k/2)*20-(1-h)*26)}if(N){const d=pisca(t,4)*2;quadro(P[0],P[1]-24-d,30+d,56+d*2,AM)}pop('MESMO LUGAR',44,2,'#fff',t,t<ME?CO:CO);T(N+(N==1?' VEZ':' VEZES'),135,384,2,N>1?VM:AM);return}
 { // sai daí e volta à abertura
  const SA=q('sai')-.1,F=D.d-.3,s=passo(t,SA,.8);if(t>=F){olha(pose(t-D.d),[{x:E1[0],y:E1[1],t:'ele'}]);arma(t-D.d);mira();HUD(100,30,0);return}
  const cam={x:mix(EX,-.1,s),y:mix(1.1,.3,s),ang:.03-.1*s,hor:s>0&&s<1?Math.sin(t*20)*3:0},h=t-SA-.75;olha(cam,[{x:E1[0],y:E1[1],t:'ele',cai:1}]);arma(t,s>0&&s<1);mira(V,s>0&&s<1?5:0);HUD(100,27,t);if(h>0&&h<.5){const P=ponto(cam,-1.5,6,1.3);for(let k=0;k<3;k++){const v=(h*3+k*.3)%1;R(20+k*22,210+k*9-v*8,20,2,'#fff2b0')}}
  if(t<SA)pop('MATOU?',88,4,'#fff',t,D.b[13]);else{pop('SAI DAÍ!',88,4,AM,t,SA)}}
}
const xisP=(x,y)=>{for(const[e,k]of[[5,INK],[3,'#ff5a4e']]){linha(x-4,y-4,x+4,y+4,k,e);linha(x+4,y-4,x-4,y+4,k,e)}};
const anelQ=t=>{const r=18+pisca(t,4)*3;for(let a=0;a<40;a++)R(135+Math.cos(a*.157)*r-1,224+Math.sin(a*.157)*r-1,3,3,'#ff5a4e')};
function eventos(){const e=[],w=depois,b=D.b,ps=(a,z,n)=>{for(let k=0;k<n;k++)e.push([a+(z-a)*k/n,'passo',k%2])},ti=(a,n,g=.12,s='tiro')=>{for(let k=0;k<n;k++)e.push([a+k*g,s],[a+.28+k*g,'capsula'])};
 ti(0,3);e.push([.2,'abate'],[.5,'queda'],[w('dois',0)-.4,'bip'],[w('dois',0)+.3,'bip'],[w('morre',0)-.4,'bip2'],[w('morre',0),'tiro_longe'],[w('morre',0)+.01,'impacto'],[b[1],'troca'],[w('ouviu',1),'tiro_longe'],[w('viu',1)+.3,'queda'],[w('sabe',1),'alerta'],[b[2],'troca'],[w('mira',2),'trava'],[w('procurar',2)-.6,'bip'],[w('aperta',3),'trava']);ti(w('aperta',3)+.1,4,.12,'tiro_longe');e.push([w('aperta',3)+.4,'queda']);
 ps(w('muda',4)-.1,w('muda',4)+1,5);e.push([w('ele',4)-.1,'troca'],[w('vazio',4),'bip2'],[w('pega',4)-.15,'troca']);ti(w('olhando',4)+.55,4);e.push([w('olhando',4)+.85,'abate'],[b[5],'abre']);ps(w('outro',5),w('outro',5)+.8,3);ps(w('dois',5),w('dois',5)+.7,2);e.push([w('qualquer',5),'alvo'],[b[6],'troca'],[w('onde',6),'abate'],[w('sem',6)-.1,'alerta'],[b[7],'abre'],[w('caixa',7),'conta',0],[w('parede',7),'conta',1],[w('porta',7),'conta',2],[w('neste',7),'troca'],[w('nenhum',7),'bip2'],[w('armadilha',7),'alerta'],[b[8],'troca']);
 for(let k=0;k<4;k++)e.push([w('muda',8)+k*.5,'alvo']);e.push([w('aprende',8),'alerta'],[b[9],'troca'],[w('corpo',9),'bip2'],[w('recarrega',9)+.25,'solta'],[w('recarrega',9)+.3,'bip2'],[b[10],'troca']);ps(w('sai',10)-.1,w('sai',10)+.8,4);e.push([w('olha',10),'bip'],[w('avisa',10)-.1,'abre'],[w('exceção',11),'abre'],[w('tem',11,2)-.1,'alerta']);ti(w('termina',11)-.05,4);e.push([w('termina',11)+.3,'abate'],[w('termina',11)+.6,'queda'],[b[12],'troca']);for(let k=0;k<4;k++)e.push([w('conta',12)+.2+k*.45,'bip2']);ps(w('sai',13)-.1,w('sai',13)+.7,4);e.push([b[13],'abre'],[w('sai',13)+.7,'tiro_longe']);return e.filter(x=>x[0]<D.d-.02)}
const desenha=seguraCena;
