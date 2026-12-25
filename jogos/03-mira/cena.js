/* Mira na altura da cabeça. A cabeça do inimigo fica na altura dos seus olhos: é a linha do horizonte. */
const RUA=[[-4.6,-4,-4,34,0,5,0],[4,-4,4.6,34,0,5.6,1],[3.9,-4,4,34,5.6,5.8,6],[-4,-4,-3.9,34,5,5.2,6],[-5,34,5,34.6,0,6,1],[-4.5,-4.6,5,-4,0,5,0],
[-4,11,-1,12.2,0,4.2,0],[-4,10.92,-.92,12.28,4.2,4.4,6],[-1,17,4,18,2.9,4.4,0],[1.6,17,4,18,0,2.9,0],[-4,24,-1.4,25,0,4.4,0],
[2.5,5.4,3.9,6.8,0,1.25,2],[2.7,5.6,3.7,6.6,1.25,1.66,7],[-3.9,4.6,-3.86,6.2,0,2.7,3],[-3.92,4.4,-3.8,4.6,0,2.95,6],[-3.92,6.2,-3.8,6.4,0,2.95,6],[-3.92,4.4,-3.8,6.4,2.7,2.95,6],[-3.9,4.6,-3.82,6.2,1.58,1.68,6],
[3.95,8,4,16.9,1.58,1.68,5],[-3.4,8.6,-2.2,9.8,0,1.2,2],[-3.95,7.2,-3.1,10,2.7,2.82,5],[3.1,1,4,3.6,2.8,2.92,5],[2.4,13,3.6,14.2,0,1.2,2],
{r:.34,x:3.3,y:9.6,z0:0,z1:.98,tx:4},{r:.34,x:-3.3,y:2.8,z0:0,z1:.98,tx:4},{r:.34,x:3.4,y:8.7,z0:0,z1:.98,tx:4},{r:.34,x:-3.4,y:15,z0:0,z1:.98,tx:4}];
const deg=(y0,n,alt,prof,desce)=>[...Array(n)].map((_,k)=>[-2.2,y0+k*prof,2.2,y0+(k+1)*prof,0,desce?alt*(1-(k+1)/n)+.02:alt*(k+1)/n,6]);
const ESCADA=[[-5,-4,-4,16,0,5,0],[4,-4,5,16,0,5.4,1],[-5,16,5,16.6,0,7,1],...deg(4,9,1.62,.38),[-2.2,7.42,2.2,12,0,1.62,6],[-4,7,-2.2,12,0,1.62,0],[2.2,7,4,12,0,1.62,0],[-3.6,8.6,-2.5,9.7,1.62,2.7,2],{r:.34,x:3.1,y:5.6,z0:0,z1:.98,tx:4},[-3.6,3.4,-2.5,4.5,0,1.1,2],[2.3,7.05,2.4,12,1.62,2.3,7],[-2.4,7.05,-2.3,12,1.62,2.3,7]];
const RAMPA=[[-5,-6,-4,18,0,6,0],[4,-6,5,18,0,6.4,1],[-5,18,5,18.6,0,7,1],[-4,-6,4,1.6,0,1.62,6],...deg(1.6,20,1.62,.2,1),[2.5,8.4,3.7,9.6,0,1.2,2],[-3.7,11,-2.4,12.3,0,1.2,2],{r:.34,x:-3.2,y:7.4,z0:0,z1:.98,tx:4},[-3.95,8,-3,11,2.9,3.02,5]];
MAPA=RUA;CARTAZ=[-99,0];
const BAIXO=-92,HUD=(v,b,t,s0=52)=>painel(v,b,s0-Math.floor(t*.5));
const passada=(t,v=1)=>({b:Math.sin(t*11)*2.2*v});
const inicio=()=>({x:.1,y:2.4,ang:.02,hor:BAIXO});
const anel=(t,k=AM,x=135,y=224)=>{const r=17+((t*1.6)%1)*16;c.save();c.globalAlpha=1-((t*1.6)%1)*.8;for(let a=0;a<48;a++)R(x+Math.cos(a*.131)*r-1,y+Math.sin(a*.131)*r-1,3,3,k);c.restore();for(let a=0;a<40;a++)R(x+Math.cos(a*.157)*18-1,y+Math.sin(a*.157)*18-1,3,3,k)};
const congelado=(t)=>{olha(inicio());arma(0);frio(.3);mira();anel(t);pausaIcone(135,40)};
/* corte lateral: escada ou rampa, com a linha da cabeça */
const PERFIL=(t,modo,p)=>{const X=16,Y=54,W=238,H=104,alt=u=>modo?1-cl((u-.32)/.36):cl((u-.32)/.36),yy=u=>Y+H-14-alt(u)*36;caixa(X,Y,W,H,AZ);
 for(let i=0;i<W;i++){let u=i/W;if(!modo)u=u>.32&&u<.68?.32+Math.ceil((u-.32)/.045)*.045:u;const y=Math.round(yy(u));R(X+i,y,1,Y+H-y,'#a8916a');R(X+i,y,1,3,'#ecd6ac');if(i%14==0)R(X+i,y+3,1,Y+H-y-3,'#8a7450')}
 const lin=Math.round(W*p);for(let i=0;i<lin;i+=3){const y=Math.round(yy(i/W)-33);if(i%9<6)R(X+i,y-1,3,3,AM)}
 const bon=(u,q)=>{const s=.4,v=cena['b'+q]??=(()=>{const v=document.createElement('canvas');v.width=48;v.height=96;v.getContext('2d').putImageData(new ImageData(new Uint8ClampedArray(TIPO[q]),48,96),0,0);return v})();c.drawImage(v,Math.round(X+u*W-48*s/2),Math.round(yy(u)-96*s),48*s,96*s)};bon(Math.max(.06,p-.02),'eu');bon(.92,'ele');if(p<.98)disco(X+lin,yy(p)-33,3,'#fff')};
function cena(t,i,u){const q=(p,n)=>depois(p,i,n);MAPA=RUA;
 if(i==0){congelado(t);pop('CONGELA',84,4,'#fff',t,-.2);if(t>q('sua')){pop('SUA MIRA?',250,3,AM,t,q('sua'));}HUD(100,30,0);return}
 if(i==1){const CH=q('chão'),PE=q('perdendo'),g=passo(t,CH,.4);congelado(t);HUD(100,30,0);const yh=224+BAIXO;
  if(g>0){pontilhado(yh,V,0,AW,t);T('CABEÇA',8,yh-14,1,V,'l');const y=Math.round(mix(224,yh+6,g));R(207,y,4,224-y,VM);for(let j=0;j<8;j++)R(209-j,y+j,j*2+1,1,VM);R(199,222,20,4,VM);pop('NO CHÃO',256,3,VM,t,CH)}if(t>PE)pop('JÁ PERDEU',84,3,VM,t,PE);return}
 if(i==2){ // três passos contra um
  const AP=q('aparece'),SO=q('sobe'),AC=q('acerta'),LA=q('lado'),AT=q('atira'),EL=q('ele'),A2=q('atira',2),M=A2-.02,h=t-M,s=passo(t,SO,.7),l=passo(t,AC,.8),ex=mix(-1.5,-.45,passo(t,AP-.25,.55)),dx=Math.atan2(ex-.1,13-2.4),z=ez(h/.5);
  const cam={x:.1,y:2.4,z:h>0?mix(1.62,.42,z):1.62,ang:mix(.18,dx,l),hor:h>0?-40*z:mix(BAIXO,0,s)+Math.sin(t*2)*1};if(h>0)treme(h,7);const G=olha(cam,[{x:ex,y:13,t:'ele'}])[0];
  if(h<0){arma(t,0,0);mira()}else{morte(h);arcoDano(0,h)}HUD(h>0?0:100,30,t);
  const it=(s,k,a,y,on)=>{if(t<a)return;R(10,y-4,104,20,INK);R(11,y-3,102,18,on?k:'#3a3450');T(s,18,y,2,on?INK:'#fff','l',false)};
  T('VOCÊ',12,42,2,AZ,'l');it('1 SOBE',AZ,SO,62,t<AC);it('2 LADO',AZ,AC,84,t>=AC&&t<AT);it('3 ATIRA',AZ,AT,106,t>=AT&&t<EL);if(t>EL){T('ELE',258,42,2,VM,'r');R(156,58,104,20,INK);R(157,59,102,18,t>M?'#ff5a4e':'#3a3450');T('1 ATIRA',164,62,2,t>M?INK:'#fff','l',false)}
  if(G&&G.vis&&h<0){quadro(G.x,G.y-5,G.w/2+6+pisca(t,5)*2,G.h+8,'#ff5a4e');if(t<SO)pop('APARECEU',96,3,VM,t,AP)}if(h>.1)pop('TARDE',150,4,'#fff',t,M+.1);return}
 if(i==3){ // com a mira alta
  const AL=q('altura'),AP=q('aparece'),LA=q('lado'),TI=LA+.2,w=cl((t-D.b[3])/3),y=mix(-1,5,w),mv=w<1,ex=mix(-1.6,-.1,passo(t,AP-.1,.7)),l=passo(t,q('falta'),.75),r=raj(t,TI,3,.11),K=TI+.22,cam={x:.4,y,ang:mix(.16,Math.atan2(ex-.4,12.6-y),l),hor:mv?Math.sin(t*11)*2:-r.r*3};
  const G=olha(cam,[{x:ex,y:12.6,t:'ele',dor:r.r>.5,cai:ez((t-K)/.3)}],r.r>.5&&r.k==0?.5:0)[0];if(t>AL&&t<TI)pontilhado(224+cam.hor,AM,0,AW,t);arma(t,mv,r.r);mira(r.r>.5?'#fff':V,mv?4:r.r*4);if(r.r>.5)acerto('#fff');HUD(100,30-r.n,t);
  if(t<AP){pop('MIRA NA CABEÇA',96,2,AM,t,q('mira'))}else if(t<TI){if(t>q('falta')){pop('SÓ O LADO',92,3,AM,t,q('falta'));for(let k=0;k<3;k++)seta(118-k*15-Math.floor(t*10)%3*3,250,k?'#c8a02c':AM,-1)}else pop('JÁ NA ALTURA',96,2,V,t,AP)}else if(t>K){pop('PEGOU',96,4,V,t,K);abate('VOCÊ',AZ,'ELE',VM,t-K)}return}
 if(i==4){ // réguas do cenário
  const QU=q('qual'),US=q('usa'),CX=q('caixa'),PO=q('porta'),MR=q('marca'),AC=q('acha'),SE=q('segue'),L=[[CX,.42,1,'CAIXA'],[PO,-.72,2.6,'PORTA'],[MR,.36,4.4,'MARCA NA PAREDE']];
  let ang=.05,y=1;for(const[a,g,yy]of L){const s=passo(t,a-.35,.5);ang=mix(ang,g,s);y=mix(y,yy,s)}const f=passo(t,AC-.1,.6);ang=mix(ang,0,f);y+=f*0+passo(t,SE-.1,1.4)*3;const mv=t>SE&&t<SE+1.2,cam={x:-.2,y,ang,hor:Math.sin(t*(mv?11:1.7))*(mv?2:1)};
  olha(cam,t>AC?[{x:-.3,y:16,t:'ele',semSombra:0}]:[]);if(t>US)pontilhado(224+cam.hor,AM,0,AW,t);arma(t,mv,0,t<US?0:.25);mira();HUD(100,27,t);
  if(t<US){pop('QUAL ALTURA?',92,3,'#fff',t,QU)}else{const c_=L.filter(l=>t>l[0]).pop();if(!c_)pop('USA O CENÁRIO',96,2,AM,t,US);else if(t<AC){pop(c_[3],92,c_[3].length>7?2:3,AM,t,c_[0]);for(let k=0;k<3;k++){const x=70+k*65;for(let j=0;j<7;j++)R(x-j,250+j+pisca(t,5)*3,j*2+1,1,AM);R(x-2,257+pisca(t,5)*3,5,9,AM)}}else{pop('ACHA UMA VEZ',88,2,'#fff',t,AC);if(t>SE)pop('SEGUE A LINHA',112,2,AM,t,SE)}}return}
 if(i==5){ // escada e rampa
  const SU=q('subiu'),SO=q('sobe'),DE=q('desceu'),DC=q('desce'),ES=q('esquece'),ram=t>=DE-.1;MAPA=ram?RAMPA:ESCADA;let cam,G;
  if(!ram){const s=passo(t,SO-.35,.7),yc=-.5;cam={x:0,y:yc,ang:0,hor:mix(0,(1.62)*FOC/9.6,s)+Math.sin(t*2)};G=olha(cam,[{x:0,y:9.1,z:1.62,t:'ele',semSombra:1}])}
  else{const s=passo(t,DC-.35,.7);const v=t>ES-.4?1-passo(t,ES-.4,.4):1;cam={x:0,y:-1,z:3.24,ang:0,hor:-1.62*FOC/9.5*s*v+Math.sin(t*2)};G=olha(cam,[{x:0,y:8.5,t:'ele'}])}
  arma(t);const e=G[0];mira(t>ES-.1?'#ff5a4e':V);HUD(100,27,t);const p=ram?.1+.82*passo(t,DE,1.3):.1+.82*passo(t,SU,1.3);PERFIL(t,ram?1:0,p);
  if(e){const y=e.y+e.h*.1;for(let k=0;k<2;k++)pontilhado(y,AM,Math.max(0,e.x-70),e.x-16,t),pontilhado(y,AM,e.x+16,e.x+70,t)}
  if(t>ES-.2)pop('ESQUECEU',172,3,VM,t,ES-.2);else T(ram?'DESCEU':'SUBIU',22,60,2,'#fff','l');return}
 if(i==6){ // na rua se olha o chão
  const NO=q('jogo'),PG=q('perigo'),OL=q('olhos'),g=passo(t,NO-.15,.7),y=1+(t-D.b[6])*.9*(1-g)+passo(t,D.b[6],2.6)*0,mv=1-g,yy=t<NO?1+(t-D.b[6])*1:1+(NO-D.b[6]);const cam={x:.2,y:yy,ang:0,hor:mix(-235,0,g)+Math.sin(t*9)*3*mv},s=passo(t,PG-.1,.6);
  olha(cam,g>.5?[{x:mix(-1.7,.05,s),y:12.7,t:'ele'}]:[]);
  if(g<1){const P=(x,y,r)=>{const p=ponto(cam,x,y,0);if(p.d>.4&&p.y<AH+30){const k=Math.max(2,60*r/p.d*3);disco(p.x+2,p.y+3,Math.round(k),'#8f7650');disco(p.x,p.y,Math.round(k),'#6e6a7c');disco(p.x-k*.25,p.y-k*.3,Math.round(k*.6),'#9a96aa');disco(p.x-k*.35,p.y-k*.4,Math.round(k*.25),'#c8c4d6')}};P(.45,3.0,.14);P(-.35,4.1,.18);P(.3,5.2,.12);if(g<.6){c.save();c.translate(0,g*200);pes(t,t*7,1);c.restore()}}
  if(g>0)arma(t,0,0,1-g);if(g>.9)mira();if(t<NO)pop('NA RUA: CHÃO',80,2,'#fff',t,q('chão'));else{HUD(100,27,t);if(t>PG){pontilhado(224+cam.hor,VM,0,AW,t);pop('PERIGO NOS OLHOS',96,2,VM,t,PG)}else pop('NO JOGO',92,3,AM,t,NO)}return}
 if(i==7){ // espaço entre a mira e a quina
  const CO=q('cola'),DE=q('deixa'),ES=q('espaço'),VE=q('vem'),RE=q('reagir'),X=.7,Y=6.2,edge=Math.atan2(-1-X,11-Y),perto=edge+.012,longe=edge+.13;const k=passo(t,DE,.5),fase=t<DE,a0=CO-.15,ex=fase?mix(-1.7,.1,cl((t-a0)/1.1)):mix(-1.8,-.52,cl((t-VE)/1.7)),r=raj(t,RE+.02,3,.1),K=RE+.2,cam={x:X,y:Y,ang:mix(perto,longe,k),hor:Math.sin(t*2)-r.r*3},some=!fase&&t<DE+.2;
  const G=olha(cam,[{x:ex,y:11.9,t:'ele',oculto:!fase&&t<VE-.1,dor:r.r>.5,cai:ez((t-K)/.3)}],r.r>.5&&r.k==0?.5:0)[0];arma(t,0,r.r);mira(r.r>.5?'#fff':fase?'#ff5a4e':V,r.r*4);if(r.r>.5)acerto('#fff');HUD(100,27-r.n,t);const E=ponto(cam,-1,11,1.62);
  if(fase){pop('COLADA NA PAREDE',96,2,VM,t,CO);if(G&&t>CO+.35)xis(135,264,'#ff5a4e',9);if(t>CO+.8)pop('ELE JÁ PASSOU',274,2,VM,t,CO+.8)}
  else{const y=268,x0=Math.round(E.x);if(t>ES-.3&&t<K){R(x0,y-8,3,16,AM);R(133,y-8,3,16,AM);R(x0,y-1,134-x0,3,AM);T('ESPAÇO',(x0+135)/2,y+10,1,AM)}if(t<VE)pop('DEIXA UM ESPAÇO',96,2,AM,t,DE);else if(t<K)pop('ELE VEM ANDANDO',96,2,'#fff',t,VE);else{pop('PEGOU',92,4,V,t,K);abate('VOCÊ',AZ,'ELE',VM,t-K)}}return}
 if(i==8){ // treino
  const VA=q('vazio'),AN=q('anda'),SE=q('sem'),SO=q('só'),y=-2+(t-D.b[8])*2.3,cam={x:.5+Math.sin(t*.9)*.5,y,ang:Math.sin(t*1.2)*.16-.06,hor:Math.sin(t*11)*2+(t>SO?0:0)};olha(cam);arma(t,1);if(t>SO-.2)pontilhado(224+cam.hor,AM,0,AW,t);mira(V,3);pop('TREINO',36,3,AM,t,D.b[8]);pop('MAPA VAZIO',64,2,'#fff',t,VA);
  if(t>AN){caixa(16,92,86,34,AM);const s=Math.max(0,120-Math.round((t-AN)*30));T(Math.floor(s/60)+':'+String(s%60).padStart(2,'0'),59,102,2,AM)}if(t>SE){caixa(196,88,46,46,VM);R(212,98,12,5,'#d2814c');R(210,102,16,22,'#e8c46a');R(210,102,4,22,'#fff0b8');xis(219,111,'#ff5a4e',14)}if(t>SO)pop('SÓ A ALTURA',250,2,AM,t,SO);HUD(100,30,t);return}
 if(i==9){ // cada esquina precisa subir
  const CA=q('cada'),SU=q('subir'),BA=q('baixa'),n=t<SU-.1?0:1,s=passo(t,SU,.5),ba=passo(t,BA-.1,.3),y=7+(t-D.b[9])*.9,cam={x:mix(1,.4,cl(u/2)),y:Math.min(9.4,y),ang:-.16,hor:mix(mix(-58,0,s),-58,ba)+Math.sin(t*8)*1.5};olha(cam);arma(t,s<=0);const yh=224+cam.hor;pontilhado(yh,V,0,AW,t);mira(ba>0?'#ff5a4e':V);HUD(100,30,t);
  if(s>0&&ba<=0)for(let k=0;k<3;k++){const Y=290-k*14-Math.floor(t*12)%3*4;for(let j=0;j<9;j++)R(60-j,Y+j,j*2+1,2,k?'#c8a02c':AM)}
  if(t<SU)pop('CADA ESQUINA',56,2,'#fff',t,CA);else if(t<BA)pop('PRECISOU SUBIR?',56,2,AM,t,SU);else{pop('ESTAVA BAIXA',56,3,VM,t,BA-.1);const a=Math.round(yh);R(212,a,4,224-a,VM);R(204,222,20,4,VM)}return}
 if(i==10){ // repara onde parou
  const MO=q('morrer'),RE=q('repara'),PA=q('parou'),h=t-MO,z=ez(h/.6),y=3+(Math.min(t,MO)-D.b[10])*1.1,cam={x:.3,y,z:1.62,ang:-.05,hor:BAIXO*.8+(h<0?Math.sin(t*11)*2:0)};if(h>0&&h<.3)treme(h,6);olha(cam,t>MO-.35?[{x:mix(-1.6,-.3,passo(t,MO-.35,.35)),y:12.6,t:'ele'}]:[]);arma(t,h<0,0);
  if(h>0){R(0,0,AW,AH,`rgba(120,20,40,${.42})`);if(h<.1)morte(h);abate('ELE',VM,'VOCÊ',AZ,h)}mira(h>0?'#fff':V,h<0?4:0);HUD(h>0?0:100,30,t);
  if(t<MO)pop('PRÓXIMA PARTIDA',92,2,'#fff',t,D.b[10]);else{pop('MORREU',84,4,'#fff',t,MO);if(t>RE){anel(t,AM);if(t>PA-.4)pop('PAROU AQUI',256,2,AM,t,PA-.4)}}return}
 { // volta ao começo
  const F=D.b[11]+.1;if(t<F+.02){const k=(F-t);olha({...inicio(),y:2.4-k*3,hor:BAIXO+Math.sin(t*11)*2});arma(t,1);mira(V,4);HUD(100,30,0);return}congelado(t);if(t-F<.35)R(0,0,AW,AH,`rgba(255,255,255,${.35*(1-(t-F)/.35)})`);pop('CONGELA',84,4,'#fff',t,F);if(t>q('sua')&&t<D.d-.3)pop('SUA MIRA?',250,3,AM,t,q('sua'));HUD(100,30,0)}
}
function eventos(){const e=[],w=depois,b=D.b,ps=(a,z,n)=>{for(let k=0;k<n;k++)e.push([a+(z-a)*k/n,'passo',k%2])},ti=(a,n,g=.11)=>{for(let k=0;k<n;k++)e.push([a+k*g,'tiro'],[a+.28+k*g,'capsula'])};
 e.push([0,'trava'],[.02,'bip2'],[w('sua',0),'bip'],[w('chão',1),'alerta'],[w('perdendo',1),'bip2'],[w('aparece',2)-.1,'alerta'],[w('sobe',2),'conta',0],[w('acerta',2),'conta',1],[w('atira',2),'conta',2],[w('atira',2,2)-.02,'tiro_longe'],[w('atira',2,2)-.01,'impacto']);
 ps(b[3],b[3]+3,9);e.push([w('altura',3),'bip'],[w('aparece',3)-.1,'alerta']);ti(w('lado',3)+.2,3);e.push([w('lado',3)+.42,'abate'],[b[4],'troca'],[w('caixa',4),'encaixa'],[w('porta',4),'encaixa'],[w('marca',4),'encaixa'],[w('acha',4),'abre']);ps(w('segue',4),w('segue',4)+1.2,4);
 e.push([b[5],'troca'],[w('sobe',5),'abre'],[w('desceu',5),'troca'],[w('desce',5),'bip'],[w('esquece',5)-.2,'alerta']);ps(b[6],w('jogo',6)-.2,9);e.push([w('jogo',6)-.15,'ferrolho'],[w('perigo',6),'alerta'],[b[7],'troca'],[w('cola',7)+.5,'bip2'],[w('deixa',7),'abre']);ps(w('vem',7),w('vem',7)+1.6,5);ti(w('reagir',7)+.02,3,.1);e.push([w('reagir',7)+.22,'abate'],[b[8],'troca']);ps(b[8]+.3,b[9],14);e.push([w('sem',8),'seco'],[w('subir',9),'puxa'],[w('baixa',9)-.1,'alerta']);ps(b[10],w('morrer',10),6);e.push([w('morrer',10),'tiro_longe'],[w('morrer',10)+.01,'impacto'],[w('parou',10)-.4,'bip2'],[b[11]+.1,'trava'],[b[11]+.12,'bip2'],[w('sua',11),'bip']);return e}
const desenha=seguraCena;
