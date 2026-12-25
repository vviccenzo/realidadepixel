/* Freio: tocar a tecla contrária para o boneco na hora. Tudo é função de t. */
const PATIO=[[-7,9,7,9.6,0,3.4,0],[-7,8.9,7,9,3.4,3.6,6],[-9,14,9,14.6,0,6,1],[-7.6,-6,-7,14,0,5,1],[7,-6,7.6,14,0,5.4,1],[-8,-6.6,8,-6,0,5,0],
[-6.4,7.4,-5.1,8.7,0,1.25,2],[-6.2,7.6,-5.3,8.5,1.25,2.1,2],[5.2,7.2,6.5,8.5,0,1.25,2],[-3.2,8.8,-1.6,9,0,2.6,3],[-3.4,8.7,-3.2,9,0,2.8,6],[-1.6,8.7,-1.4,9,0,2.8,6],[-3.4,8.7,-1.4,9,2.6,2.85,6],[2.4,8.1,5,8.95,2.75,2.87,5],
{r:.34,x:4.4,y:8.4,z0:0,z1:.98,tx:4},{r:.34,x:-4.4,y:8.3,z0:0,z1:.98,tx:4},{r:.34,x:3.7,y:8.5,z0:0,z1:.98,tx:4}];
MAPA=PATIO;CARTAZ=[43,1.3];
const V0=2.6,HUD=(v,b,t)=>painel(v,b,49-Math.floor(t*.5)),X0=-.1;
/* posição = soma da velocidade desde o começo da fala */
const soma=(fv,a,t)=>{let s=0;const n=Math.max(1,Math.ceil((t-a)/.02)),d=(t-a)/n;for(let k=0;k<n;k++)s+=fv(a+(k+.5)*d)*d;return s};
const bal=(t,v)=>Math.sin(t*12)*2.4*Math.min(1,Math.abs(v)/V0);
const solta=(h)=>h<0?1:Math.max(0,1-h/.75),freia=h=>h<0?1:Math.max(0,1-h/.14);
const linhas=(t,v)=>{const k=Math.abs(v)/V0;if(k<.3)return;for(let j=0;j<9;j++){const y=40+j*42+rui(j,3)*20,x=((rui(j,1)*300-t*520*Math.sign(v))%330+330)%330-30;R(x,y,24*k,1,'rgba(255,255,255,.55)')}};
const ABERTA=v=>4+Math.abs(v)/V0*24;
const desvio=(j,e)=>[(rui(j,11)-.5)*2*e+(rui(j,11)>.5?e*.35:-e*.35),(rui(j,12)-.6)*1.3*e];
/* parede de treino: mostra dois alvos de papel */
const papel=(cam,x,z)=>{const P=ponto(cam,x,8.97,z),e=FOC/P.d,w=.62*e,h=.8*e;R(P.x-w/2-1,P.y-h/2-1,w+2,h+2,INK);R(P.x-w/2,P.y-h/2,w,h,'#efe4c6');for(const[r,k]of[[.27,'#c83e32'],[.2,'#efe4c6'],[.13,'#c83e32'],[.06,'#efe4c6']])disco(P.x,P.y,Math.max(1,Math.round(r*e)),k)};
const estado=(x,y,s,k)=>placa(s,x,y,2,k);
function cena(t,i,u){const q=(p,n)=>depois(p,i,n);
 if(i==0){ // dois metros e errou tudo
  const v=V0,x=mix(-.9,.75,(t+.4)/3.4),cx=a=>({x:mix(-.9,.75,(a+.4)/3.4),y:5.6,ang:-(mix(-.9,.75,(a+.4)/3.4)-.05)*.36,hor:Math.sin(a*12)*2.4}),cam=cx(t),L=[...Array(12)].map((_,j)=>{const s=j%2?1:-1;return[.1+j*.17,s*(46+rui(j,4)*62),(rui(j,5)-.55)*110]}).filter(l=>l[0]<2.1),r=recuo(t,L);if(r)treme((1-r)*.13,2);
  olha(cam,[{x:.05,y:7.75,t:'ele'}],r>.5?.35:0);furos(cam,L,cx,t,9);arma(t,1,r);mira('#fff',ABERTA(v)-6+r*4);HUD(100,30-L.filter(l=>t>=l[0]).length,t);linhas(t,v);teclas(44,424-34,['D']);
  if(t<q('errou'))pop('2 METROS',92,4,AM,t,.05);else pop('ERROU TUDO',92,3,VM,t,q('errou'));return}
 if(i==1){ // foi o pé
  const PE=q('pé'),FO=q('foi',2),g=passo(t,FO-.15,.45),cam={x:.2+(t-D.b[1])*.5,y:5.2,ang:0,hor:mix(0,-240,g)+bal(t,V0)*2};olha(cam,g<.5?[{x:.6,y:7.75,t:'ele'}]:[]);if(g<1)arma(t,1,0,g);if(g>.4){c.save();c.translate(0,(1-g)*170);pes(t,t*13,1);c.restore();for(let k=0;k<6;k++){const h=(t*3+k/6)%1;R(110+(k%2)*52+(rui(k,2)-.5)*40*h,452-h*16,5-h*4,5-h*4,'rgba(240,220,174,.8)')}}else mira('#fff',22);
  if(t<FO){pop('A MIRA?',92,3,'#fff',t,q('mira')-.3);if(t>q('mira'))okk(135,136,V)}else{pop('O PÉ',84,5,VM,t,PE);for(let k=0;k<2;k++)seta(84+pisca(t,5)*4,392,AM,-1),seta(186-pisca(t,5)*4,392,AM,1)}return}
 if(i==2){ // correndo o tiro espalha
  const CO=q('corre'),ES=q('espalha'),MI=q('mira'),BA=q('bala'),OU=q('outro'),f=a=>a<CO-.2?0:V0*(a<MI-.6?1:Math.cos((a-MI+.6)*2.6)),xs=a=>-1.6+soma(f,D.b[2],a)*.62,c1=a=>({x:xs(a),y:4.6,ang:0,hor:bal(a,f(a))}),cam=c1(t),v=f(t),L=[];for(let k=0;k<5;k++)L.push([q('tiro')+k*.2,...desvio(k,70)]);for(let k=0;k<4;k++)L.push([BA+.1+k*.28,(k%2?1:-1)*(50+k*12),-46+k*26]);const r=recuo(t,L);
  olha(cam,[],r>.5?.3:0);furos(cam,L,c1,t,9);arma(t,Math.abs(v)>.2,r);mira('#fff',ABERTA(v)-6);HUD(100,24-L.filter(l=>t>=l[0]).length,t);linhas(t,v);teclas(44,390,v>.3?['D']:v<-.3?['A']:[]);
  if(t<CO)pop('COUNTER-STRIKE',92,2,'#fff',t,D.b[2]);else if(t<MI){pop(t<ES?'CORRENDO':'ESPALHA',90,3,t<ES?AM:VM,t,t<ES?CO:ES)}else{disco(135,224,3,V);pop('MIRA AQUI',84,2,V,t,MI);if(t>BA)pop('BALA PRA LÁ',108,2,VM,t,BA);const h=t-BA;if(h>0){const l=L.slice(5).filter(l=>t>=l[0]).pop();if(l){const X=135+l[1],Y=224+l[2];for(let a=0;a<30;a++)disco(X+Math.cos(a*.21)*13,Y+Math.sin(a*.21)*13,1,VM);linha(135,224,X,Y,VM,2,3)}}}return}
 if(i==3){ // soltou a tecla: escorrega
  const SO=q('solta'),AT=q('atira'),AN=q('ainda'),ER=q('erra'),PO=q('porque'),ES=q('escorrega'),PA=q('parar'),g=t<PO-.1,s0=g?SO:PO+.25,dur=g?1.5:2.2,f=a=>{const h=a-(a<PO-.1?SO:PO+.25);return V0*(h<0?1:Math.max(0,1-h/(a<PO-.1?1.35:2.0)))},ini=g?D.b[3]:PO-.1,x0=g?-1.5:-1.4,cc=a=>({x:x0+soma(f,ini,a)*.55,y:4.6,ang:0,hor:bal(a,f(a))}),cam=cc(t),v=f(t),L=g?[[AT,64,-30],[AT+.16,-52,18],[AT+.32,40,34]]:[],r=recuo(t,L);
  olha(cam,[{x:cc(g?AT:99).x*0+.35,y:8.2,t:'ele'}],r>.5?.3:0);furos(cam,L,cc,t,9);arma(t,v>.3,r);mira('#fff',ABERTA(v)-6);HUD(100,15-L.filter(l=>t>=l[0]).length,t);linhas(t,v);teclas(44,390,t<s0?['D']:[]);
  grafico(140,78,112,76,cl((t-s0+.35)/dur),[[z=>solta((z*dur-.35)/(g?1.8:2.7)),VM]]);T('VELOCIDADE',196,66,1,'#fff');T('CERTEIRO',146,131,1,V,'l');
  if(t<AT)pop('SOLTOU',92,2,'#fff',t,SO,66);else if(g)pop('AINDA ERRA',92,2,VM,t,AN-.2,70);else pop('ESCORREGA',92,2,VM,t,ES-.2,70);return}
 if(i==4){ // a tecla contrária
  const TR=q('truque'),CO=q('contrária'),DI=q('direita'),UM=q('um'),ES=q('esquerda'),FR=q('freia'),B=ES,f=a=>a<DI-.7?0:a<B?V0:V0*freia(a-B),x=-1.4+soma(f,D.b[4],t)*.55,v=f(t),cam={x,y:4.6,ang:0,hor:bal(t,v)};olha(cam,[{x:.9,y:8.2,t:'ele'}]);arma(t,v>.3);mira(v<.2&&t>B?V:'#fff',ABERTA(v)-6);HUD(100,30,t);linhas(t,v);
  const on=t<TR?[]:t<DI-.7?(t>CO?['A']:t>TR&&pisca(t,2)?['A']:['D']):t<B?['D']:t<B+.18?['A']:[];for(const[s,x]of[['A',52],['D',218]]){c.save();c.translate(x,176);c.scale(2,2);tecla(s,0,0,on.includes(s),s=='A'?V:AM);c.restore()}
  if(t<DI-.7){pop('O TRUQUE',84,3,AM,t,TR);if(t>CO)pop('TECLA CONTRÁRIA',112,2,'#fff',t,CO)}else{if(t<B)pop('ANDA: D',90,3,AM,t,DI-.6);else{pop(t<FR?'TOCA: A':'FREOU',90,3,V,t,t<FR?B:FR);if(t>FR)for(let k=0;k<8;k++){const h=cl((t-FR)/.5);R(60+k*22-h*30,300-h*20*rui(k,1),6-h*5,6-h*5,'#f0dcae')}}}return}
 if(i==5){ // se segurar, corre para o outro lado
  const SG=q('segurar'),OU=q('outro'),B=q('toque'),f=a=>a<B?V0*.9:a<SG-.45?V0*.9*freia(a-B):a<SG?V0*.9:Math.max(-V0,V0*.9-(a-SG)/.14*V0*.9*(a-SG<.14?1:0)-(a-SG>=.14?V0*.9+(a-SG-.14)*3.4:0)),x=-1.1+soma(f,D.b[5],t)*.5,v=f(t),cam={x,y:4.6,ang:0,hor:bal(t,v)};olha(cam,[{x:.6,y:8.2,t:'ele'}]);arma(t,Math.abs(v)>.3);mira(Math.abs(v)<.2?V:'#fff',ABERTA(v)-6);HUD(100,30,t);linhas(t,v);teclas(44,390,t<B?['D']:t<B+.18?['A']:t<SG-.45?[]:t<SG?['D']:['A'],t>SG?'#ff5a4e':V);
  if(t<SG-.45){pop('SÓ UM TOQUE',92,2,V,t,D.b[5]);okk(135,132,V)}else{pop('SEGUROU',84,3,VM,t,SG);if(t>OU-.4){pop('PRO OUTRO LADO',112,2,'#fff',t,OU-.4);for(let k=0;k<3;k++)seta(150-k*24-Math.floor(t*12)%4*2,152,k?'#c84a40':VM,-1)}}return}
 if(i==6){ // freou, atira, anda
  const FR=q('freou'),AT=q('atira'),AN=q('anda'),AL=q('alvo'),TI=q('dois'),f=a=>a<FR?V0:a<AN-.05?V0*freia(a-FR):-V0*cl((a-AN+.05)/.2),cc=a=>({x:-.55+soma(f,D.b[6],a)*.5+(0),y:4.4,ang:0,hor:bal(a,f(a))}),x1=cc(FR+.3).x,L=[[AT,-2,2],[TI,3,-1],[TI+.45,-2,-3]],r=recuo(t,L),cam=cc(t),v=f(t),K=TI+.5,ex=x1;cam.hor-=r*3;
  const G=olha(cam,[{x:ex,y:8.2,t:'ele',dor:r>.5,cai:ez((t-K)/.3)}],r>.6?.35:0);furos(cam,t>K?[]:[],cc,t,9);arma(t,Math.abs(v)>.3,r);mira(r>.5?'#fff':Math.abs(v)<.2?V:'#fff',ABERTA(v)-6+r*3);if(r>.5)acerto('#fff');HUD(100,30-L.filter(l=>t>=l[0]).length,t);linhas(t,v);teclas(44,390,t<FR?['D']:t<FR+.18?['A']:t>AN-.05?['A']:[],t<FR+.18?V:AM);
  if(t<AT)pop('FREOU',92,3,V,t,FR);else if(t<AN){if(t>K){pop('PEGOU',92,4,V,t,K);abate('VOCÊ',AZ,'ELE',VM,t-K)}else pop('ATIRA',92,3,AM,t,AT)}else{pop('ANDA DE NOVO',92,2,AM,t,AN);if(t>AL){const h=(t-AL)*9;for(let j=0;j<3;j++)R(255-h*40-j*30,214+j*9,16,2,'#fff2b0')}}return}
 if(i==7){ // agachar
  const AG=q('agachar'),CE=q('certeiro'),LE=q('lento'),CA=q('cabeça'),FA=q('fácil'),g=passo(t,AG+.1,.3),L=[[CE-.1,-2,2],[CE+.1,2,-2],[CE+.3,1,3]],r=recuo(t,L),cc=a=>({x:.2,y:4.6,z:1.05,ang:0,hor:0}),lt=t>LE-.5?Math.sin(t*3.4)*.12:0;
  const cam={x:.2+lt,y:4.6,z:mix(1.62,1.05,g),ang:0,hor:-r*3};
  if(t<CA-.15){olha(cam,[],r>.6?.3:0);furos(cam,L,cc,t,9);arma(t,0,r);mira(V,mix(2,-2,g)+r*2);HUD(100,30-L.filter(l=>t>=l[0]).length,t);c.save();teclas(44,390,t>LE-.3?['D']:[]);c.restore();R(12,418,64,18,INK);R(13,419,62,16,g>0?V:'#d8d2ea');T('CTRL',44,423,1,INK,'c',false);
   if(t<LE-.35){pop('AGACHA',84,3,V,t,AG);if(t>CE-.1)pop('MAIS CERTEIRO',112,2,'#fff',t,CE-.1)}else{pop('MAS LENTO',84,3,VM,t,LE-.35);barra(76,136,118,.3,VM,'')}}
  else{const G=olha({x:.2,y:8.3,ang:PI,hor:mix(0,-30,passo(t,CA,.5))},[{x:.2,y:4.6,z:-.58,t:'eu'}])[0];mira('#ff5a4e');T('O QUE ELE VÊ',135,40,2,VM);R(0,0,AW,4,'#ff5a4e');R(0,AH-4,AW,4,'#ff5a4e');R(0,0,4,AH,'#ff5a4e');R(AW-4,0,4,AH,'#ff5a4e');if(G){quadro(G.x,G.y-6,G.w*.32+pisca(t,5)*2,G.h*.32,AM);if(t>FA-.2)pop('CABEÇA FÁCIL',92,2,AM,t,FA-.2)}}return}
 if(i==8){ // faca para chegar, arma antes da esquina
  const FA=q('faca'),CO=q('corre'),SE=q('serve'),NA=q('não'),TR=q('troca'),AN=q('antes'),EQ=q('esquina'),NO=q('não',2),v=t<TR?1:.0,y=-5+(Math.min(t,EQ)-D.b[8])*1.75,g=passo(t,TR,.3),g2=passo(t,TR+.25,.35),cam={x:mix(3.6,3.2,cl((t-D.b[8])/4)),y:Math.min(y,3.9),ang:-.12-.25*passo(t,EQ,.6),hor:Math.sin(t*13)*3*(t<EQ?1:0)};
  olha(cam);if(t<EQ)for(let k=0;k<8;k++){const a=k*.785+.3;linha(135+Math.cos(a)*(130+pisca(t+k,9)*12),224+Math.sin(a)*210,135+Math.cos(a)*180,224+Math.sin(a)*280,'rgba(255,255,255,.5)',2)}if(g<1)faca(t,1,g,0);if(g2>0)arma(t,t<EQ,0,1-g2);if(g2>.8)mira(V,t<EQ?5:0);
  if(t<TR){barra(24,88,222,cl((t-CO)/.5)*1,V,'FACA');barra(24,130,222,cl((t-CO)/.5)*.86,'#ff8a5e','FUZIL');if(t>NA)pop('CHEGAR, NÃO BRIGAR',170,2,AM,t,NA)}else{pop(t<NO?'TROCA ANTES':'DEPOIS, NÃO',92,2,t<NO?V:VM,t,t<NO?TR:NO);const E=ponto(cam,-1.4,8.7,1.6)}HUD(100,g2>.5?30:'',t);return}
 if(i==9||i==10){ // treino na parede
  if(i==9){const PA=q('parede'),AN=q('anda'),FR=q('freia'),TI=q('tiro'),BU=q('buraco'),f=a=>a<AN?0:a<FR?V0:V0*freia(a-FR),cc=a=>({x:-1.2+soma(f,D.b[9],a)*.55,y:5.2,ang:0,hor:bal(a,f(a))}),xf=cc(FR+.3).x,L=[[TI,2,-2]],r=recuo(t,L),cam=cc(t),v=f(t);cam.hor-=r*3;const z=passo(t,BU-.2,.5);cam.y=mix(5.2,7.2,z);olha(cam,[],r>.6?.3:0);papel(cam,xf,1.62);papel(cam,xf-1.9,1.62);furos(cam,L,a=>({...cc(a)}),t,8.96);arma(t,v>.3,r,z*.6);mira(v<.2?V:'#fff',ABERTA(v)-6+r*3);HUD(100,30-(t>TI?1:0),t);linhas(t,v);teclas(44,390,t>AN&&t<FR?['D']:t>=FR&&t<FR+.18?['A']:[],t<FR?AM:V);
   if(t<AN)pop('TREINO',84,4,AM,t,D.b[9]);else if(t<BU-.2)pop(t<FR?'1 ANDA':t<TI-.1?'2 FREIA':'3 ATIRA',84,3,t<FR?'#fff':t<TI-.1?V:AM,t,t<FR?AN:t<TI-.1?FR:TI-.1);else pop('OLHA O BURACO',84,2,'#fff',t,BU-.3);return}
  const JU=q('juntos'),CE=q('certo'),ES=q('espalhados'),CD=q('cedo'),g=passo(t,q('se',2)-.15,.6),cam={x:mix(-1.2,1.2,g),y:6.3,ang:Math.sin(t*1.4)*.01,hor:Math.sin(t*1.8)};olha(cam);papel(cam,-1.2,1.62);papel(cam,1.2,1.62);const J=[[0,0],[4,-3],[-4,2],[2,5],[-2,-5],[5,3]],E=[[-44,-30],[36,-46],[52,22],[-60,34],[14,58],[-20,-64]];
  furos(cam,J.map(([a,b],k)=>[D.b[10]-.6+k*.14,a,b]),a=>({x:-1.2,y:6.3}),t,8.96);furos(cam,E.map(([a,b],k)=>[q('se',2)+k*.12,a,b]),a=>({x:1.2,y:6.3}),t,8.96);arma(t,0,0,.75);HUD(100,24,t);
  if(g<.5){const P=ponto(cam,-1.2,8.97,1.62);if(t>JU){for(let a=0;a<44;a++)disco(P.x+Math.cos(a*.143)*(22+pisca(t,4)*2),P.y+Math.sin(a*.143)*(22+pisca(t,4)*2),1,V)}pop('JUNTOS',84,4,V,t,JU);if(t>CE-.4){okk(135,140,V)}}else{pop('ESPALHADOS',84,3,VM,t,ES);if(t>CD-.4)pop('ATIROU CEDO',114,2,'#fff',t,CD-.4)}return}
 { // ritmo e volta à abertura
  const A=q('anda'),F=q('freia'),T_=q('atira'),RE=q('repete'),FI=D.d-.4,P=.52;if(t>=FI){const a=t-D.d,cx=a=>({x:mix(-.9,.75,(a+.4)/3.4),y:5.6,ang:-(mix(-.9,.75,(a+.4)/3.4)-.05)*.36,hor:Math.sin(a*12)*2.4});olha(cx(a),[{x:.05,y:7.75,t:'ele'}]);arma(a,1);mira('#fff',22);linhas(a,V0);teclas(44,390,['D']);HUD(100,30,0);return}
  const cic=(a)=>{if(a<RE-.1)return a<F?0:a<T_?1:2;const z=((a-RE+.1)%(P*3))/P;return Math.floor(z)},ini=a=>a<RE-.1?(a<F?A:a<T_?F:T_):RE-.1+Math.floor((a-RE+.1)/P)*P,k=cic(t),h=t-ini(t),n=t<RE-.1?0:1+Math.floor((t-RE+.1)/(P*3)),d=n%2?-1:1,v=k==0?V0*d:k==1?V0*d*freia(h):0,xc=.9*(t<RE-.1?1:1)*d,x=k==0?mix(-xc,xc,cl(h/(t<RE-.1?F-A:P))):xc+(k==1?.06*d*cl(h/.14):.06*d),cam={x,y:4.6,ang:0,hor:bal(t,v)},r=k==2&&h<.13?1-h/.13:0;cam.hor-=r*4;
  olha(cam,[{x:xc+.06*d,y:8.2,t:'ele',dor:k==2&&h<.1,cai:k==2?ez((h-.08)/.3):0,oculto:k==0&&h<.1}],r>.6?.35:0);arma(t,k==0,r);mira(k?V:'#fff',ABERTA(v)-6+r*3);if(r>.4)acerto('#fff');HUD(100,30-(t<RE-.1?0:n)-(k==2?1:0),t);linhas(t,v);teclas(44,390,k==0?[d>0?'D':'A']:k==1&&h<.18?[d>0?'A':'D']:[],k==1?V:AM);
  ['ANDA','FREIA','ATIRA'].forEach((s,j)=>{const on=j==k,y=60+j*30;R(66,y-6,138,26,INK);R(67,y-5,136,24,on?[AM,V,'#ff8a5e'][j]:'#3a3450');T(s,135,y,2,on?INK:'#b4aecd','c',false)})}
}
function eventos(){const e=[],w=depois,b=D.b,ps=(a,z,n)=>{for(let k=0;k<n;k++)e.push([Math.max(0,a+(z-a)*k/n),'passo',k%2])},ti=(L)=>{for(const a of L)e.push([a,'tiro'],[a+.28,'capsula'])};
 ps(.02,2.8,12);ti([...Array(12)].map((_,j)=>.1+j*.17).filter(x=>x<2.1));e.push([w('errou',0),'alerta'],[w('mira',1),'bip'],[w('foi',1,2)-.1,'troca'],[w('pé',1),'bip2']);ps(w('foi',1,2),b[2],7);
 ps(w('corre',2)-.2,b[3],20);ti([...Array(5)].map((_,k)=>w('tiro',2)+k*.2));ti([...Array(4)].map((_,k)=>w('bala',2)+.1+k*.28));ps(b[3],w('solta',3),2);ti([0,.16,.32].map(x=>w('atira',3)+x));e.push([w('solta',3),'trava'],[w('ainda',3),'bip2'],[w('escorrega',3)-.1,'puxa']);
 e.push([b[4],'abre'],[w('contrária',4),'trava']);ps(w('direita',4)-.7,w('esquerda',4),6);e.push([w('esquerda',4),'trava'],[w('esquerda',4)+.1,'ferrolho'],[w('freia',4),'abate']);ps(b[5],w('toque',5),2);e.push([w('toque',5),'trava']);e.push([w('segurar',5),'trava'],[w('outro',5)-.4,'alerta']);ps(w('segurar',5)+.3,b[6],9);
 e.push([w('freou',6),'trava'],[w('freou',6)+.08,'ferrolho']);ti([w('atira',6),w('dois',6),w('dois',6)+.45]);e.push([w('dois',6)+.5,'abate'],[w('dois',6)+.8,'queda']);ps(w('anda',6),b[7],8);e.push([w('alvo',6)+.1,'tiro_longe'],[w('agachar',7)+.1,'puxa']);ti([-.1,.1,.3].map(x=>w('certeiro',7)+x));e.push([w('lento',7)-.35,'bip2'],[w('cabeça',7)-.15,'troca'],[w('fácil',7)-.2,'alerta']);
 e.push([b[8],'ferrolho']);ps(b[8],w('esquina',8),22);e.push([w('troca',8)+.3,'ferrolho'],[w('não',8,2),'bip2'],[b[9],'abre']);ps(w('anda',9),w('freia',9),3);e.push([w('freia',9),'trava']);ti([w('tiro',9)]);e.push([w('juntos',10),'abate'],[w('espalhados',10),'alerta']);for(let k=0;k<6;k++)e.push([w('se',10,2)+k*.12,'tiro_longe']);
 ps(w('anda',11),w('freia',11),3);e.push([w('freia',11),'trava']);ti([w('atira',11)]);const R0=w('repete',11)-.1;for(let k=0;k<6;k++){const a=R0+k*.52;if(a>D.d-.45)break;if(k%3==0)ps(a,a+.5,3);else if(k%3==1)e.push([a,'trava']);else ti([a])}return e.filter(x=>x[0]<D.d-.02)}
const desenha=seguraCena;
