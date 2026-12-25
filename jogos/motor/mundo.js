/* Visão em primeira pessoa. Medidas em metros; y+ é pra frente. Peça: [x0,y0,x1,y1,z0,z1,textura] ou cilindro {x,y,r,z0,z1,tx}. */
const FOC=244,FC=document.createElement('canvas');FC.width=AW;FC.height=AH;
const FX=FC.getContext('2d',{willReadFrequently:true}),FI=FX.createImageData(AW,AH),FB=FI.data,ZB=new Float32Array(AW*AH);
const SOL=[-.5,-.72,1];let MAPA=[],CARTAZ=[-99,0];
const rui=(a,b)=>{let h=Math.imul(a|0,374761393)+Math.imul(b|0,668265263)|0;h=Math.imul(h^h>>>13,1274126177);return((h^h>>>16)>>>0)/4294967296};
const mod=(a,n)=>((a%n)+n)%n;let tr=0,tg=0,tb=0;const S3=(r,g,b)=>{tr=r;tg=g;tb=b};
/* letra pintada na parede */
const LET={};['A','B'].forEach(k=>LET[k]=new Set(FONTE[k].px.map(p=>p[0]+','+p[1])));
function tijolo(a,b,r,g,z){const l=Math.floor(b/4),p=a+(l&1)*5,j=mod(b,4)==0||mod(p,10)==0,n=rui(Math.floor(p/10),l)*26-8+(rui(a,b)>.9?-12:0);S3(r+n,g+n,z+n*.7);if(j)S3(r-38,g-38,z-34);else if(mod(b,4)==3)S3(tr+12,tg+11,tb+8)}
/* u,v em metros na face */
function tex(k,u,v){const a=Math.floor(u*20),b=Math.floor(v*20);
 if(k==0){ // reboco com tijolo aparente
  const m=rui(Math.floor(a/13),Math.floor(b/9)),m2=rui(Math.floor((a+5)/7),Math.floor((b+3)/6));
  if(m>.8||(m>.62&&m2>.6))tijolo(a,b,186,126,84);else{const n=rui(a>>1,b>>1)*10-5+rui(Math.floor(a/9),Math.floor(b/3))*10;S3(224+n,190+n,136+n*.8);if(m2>.93&&mod(a+b,9)==0)S3(tr-34,tg-32,tb-26)}
  const fa=Math.floor(u*80),fb=Math.floor(v*80);{const n=rui(fa>>1,fb>>1);if(n>.93)S3(tr-16,tg-16,tb-13);else if(n<.05)S3(tr+13,tg+12,tb+9);const tr1=Math.floor(Math.sin(v*5)*5+Math.sin(v*17)*2.5+Math.floor(u/1.7)*136+60);if(Math.abs(fa-tr1)<1&&mod(fb,140)<88)S3(tr-46,tg-44,tb-36)}
  {const w=u-CARTAZ[0],h=v-CARTAZ[1];if(w>0&&w<.42&&h>0&&h<.56&&!(w>.34&&h>.46)){const x=Math.floor(w*50),y=Math.floor((.56-h)*50);S3(238,224,190);if(x<1||y<1||x>19||y>26)S3(206,184,140);if(y>=3&&y<8)S3(200,62,50);if(y>=3&&y<8&&x%3==1&&y>3&&y<7)S3(250,236,206);const d=Math.hypot(x-10,y-16);if((d>5&&d<6.3)||(d<1.2)||((x==10||y==16)&&d<8&&d>3.2))S3(52,44,66);if(y>24&&x%2)S3(150,130,110);if(rui(fa>>2,fb>>2)>.93)S3(tr-22,tg-22,tb-20)}}
  if(b<9){S3(tr*.74,tg*.7,tb*.68);if(b==8)S3(120,86,62)}if(b>66)S3(tr-26,tg-26,tb-20)}
 else if(k==1){ // prédio de tijolo com janelas e pintura
  tijolo(a,b,200,154,104);const p=mod(a,90),w=p-30,h=b-46;
  if(w>=0&&w<26&&h>=0&&h<30){if(w<2||w>23||h<2||h>27)S3(110,74,48);else if(w<8||w>17){S3(70,104,92);if(mod(h,4)==0)S3(48,76,70)}else{S3(44,42,66);if(w-h>-6&&w-h<-2)S3(84,92,122);if(w==12||h==15)S3(110,74,48)}}
  if(w>=-2&&w<28&&h<0&&h>=-3)S3(230,204,156);
  const lx=Math.floor((a-8)/5),ly=6-Math.floor((b-22)/5);if(u<20&&LET.A.has(lx+','+ly)&&rui(a,b)>.12)S3(190,58,44);
  if(b<7)S3(tr*.7,tg*.68,tb*.68)}
 else if(k==2){ // caixote
  const m=mod(a,25),n=mod(b,25),t=rui(a,Math.floor(b/7))*18;S3(186+t-8,128+t-8,68+t*.6);if(mod(m,6)==0)S3(tr-30,tg-26,tb-16);
  const q=Math.abs(m-n)<2.5;if(q){S3(150,98,50);if(m-n==2)S3(112,70,36)}if(m<3||m>21||n<3||n>21){S3(160,106,54);if(m==2||n==2||m==22||n==22)S3(104,64,32);if(m==0||n==24)S3(206,150,88)}
  if((m==1||m==23)&&(n==1||n==23))S3(226,216,190)}
 else if(k==3){ // porta de madeira
  const m=mod(a,7);S3(122+rui(a,b>>2)*14,78,50);if(m==0)S3(76,46,32);if(mod(b,24)<3){S3(70,66,78);if(mod(a,6)==2)S3(150,146,160)}if(a==mod(a,1000)&&Math.abs(mod(a,46)-22)<1)S3(48,30,24)}
 else if(k==4){ // tambor
  S3(64,120,116);if(mod(b,8)==0)S3(38,80,82);if(mod(b,8)==1)S3(104,166,158);if(rui(a,b>>1)>.86)S3(156,92,54);if(b>=8&&b<13)S3(224,178,66)}
 else if(k==5){S3(...(mod(Math.floor(a/6),2)?[206,72,58]:[240,224,190]));if(mod(a,6)==0)S3(tr-24,tg-24,tb-24)}
 else if(k==6){const n=rui(a,b)*12;S3(236-n,210-n,160-n);if(mod(a,18)==0)S3(170,138,96)}
 else{S3(150+rui(a,b>>2)*20,100,56);if(mod(b,5)==0)S3(100,62,36)}}
const sombra=(x,y,z,gente)=>{for(const B of MAPA){let t0=.02,t1=99;if(B.r){continue}
  for(let i=0;i<3;i++){const p=i==0?x:i==1?y:z,s=SOL[i],a=i<2?B[i]:B[4],b=i<2?B[i+2]:B[5],m=(a-p)/s,n=(b-p)/s;t0=Math.max(t0,Math.min(m,n));t1=Math.min(t1,Math.max(m,n));if(t1<=t0)break}if(t1>t0)return true}
 for(const G of gente){if(G.semSombra||G.z)continue;const k=(G.y-y)/SOL[1];if(k>0&&z+k<1.8*(G.h||1)&&Math.abs(x+SOL[0]*k-G.x)<(z+k<.85?.17:.26))return true}return false};
/* céu: panorama desenhado uma vez */
const PW=1536,PH=260;const PAN=(()=>{const v=document.createElement('canvas');v.width=PW;v.height=PH;const g=v.getContext('2d'),r=(x,y,w,h,k)=>{g.fillStyle=k;g.fillRect(Math.round(x),Math.round(y),w,h)};
 const F=['#5fa8e0','#6fb3e6','#82c0ea','#97cdee','#aed9f0','#c6e4ef','#dcecea','#efeedd','#f8ecc8'];F.forEach((k,i)=>r(0,i*29,PW,30,k));F.slice(1).forEach((k,i)=>{for(let x=0;x<PW;x+=4)r(x,(i+1)*29-2+(x/4&1)*2-2,2,2,k)});
 for(let i=0;i<34;i++){const x=rui(i,7)*PW,y=20+rui(i,9)*130,w=30+rui(i,3)*70;for(let k=0;k<4;k++){r(x+k*w/5,y-k%2*6-4,w/3,12,'#fff')}r(x-8,y+4,w+16,8,'#fff');r(x-4,y+10,w+6,4,'#d4e6f2')}
 for(let i=0;i<46;i++){const x=i*34+rui(i,1)*16,h=26+rui(i,2)*52,w=26+rui(i,4)*26,k=i%2?'#d6b98e':'#c6a67c';r(x,PH-h,w,h,k);r(x,PH-h,w,3,'#ecd6ac');r(x+w-6,PH-h,6,h,'#b08f68');for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(rui(i*9+a,b)>.4)r(x+5+a*8,PH-h+9+b*13,4,7,'#7d6250');
  if(i%6==2){for(let j=0;j<13;j++){const q=Math.round(Math.sqrt(1-(1-j/13)**2)*13);r(x+w/2-q,PH-h-13+j,q*2,1,'#8fb0a0');r(x+w/2-q,PH-h-13+j,3,1,'#b7d2bf')}r(x+w/2-1,PH-h-20,2,8,'#e0c060')}
  if(i%5==1){const X=x+w+4,Y=PH-h-26;for(let j=0;j<60;j++)r(X+Math.round(Math.sin(j/18)*3),Y+j,3,1,'#7a5a3c');for(const[a,b]of[[-1,.3],[-1,-.35],[1,.3],[1,-.35],[-.4,-.9],[.5,-.9]])for(let j=0;j<17;j++)r(X+a*j,Y+b*j*.7+j*j*.035,3,3,j%3?'#3f7d4a':'#5da35c')}}
 return g.getImageData(0,0,PW,PH).data})();
/* bonecos 48 x 96 */
function boneco(p,q){return molde(48,96,g=>{const r=(x,y,w,h,k)=>{g.fillStyle=k;g.fillRect(x,y,w,h)};const{a,b,d,e,pele}=p,cos=q=='costas';
 r(13,56,10,33,b);r(25,56,10,33,b);r(13,56,3,33,d);r(32,56,3,33,d);r(20,58,3,30,d);r(13,66,10,2,d);r(25,66,10,2,d);r(12,70,11,7,e);r(25,70,11,7,e);r(13,71,8,2,'#8a8898');r(26,71,8,2,'#8a8898');r(11,88,13,8,'#2c2838');r(24,88,13,8,'#2c2838');r(11,93,13,3,'#5a4a42');r(24,93,13,3,'#5a4a42');
 r(9,24,30,32,b);r(12,25,24,28,a);r(12,25,4,28,p.a2);r(32,25,4,28,d);for(let i=0;i<3;i++){r(14+i*7,42,6,9,e);r(14+i*7,42,6,2,'#8a8898');r(16+i*7,45,2,2,'#d8c890')}r(12,53,24,4,'#4a3a34');r(22,53,5,4,'#e0b84a');
 if(cos){r(14,27,20,15,p.a2);r(15,28,18,3,'#ffffff40');r(17,33,14,7,d);r(22,24,4,20,e)}else{r(14,27,8,5,p.a2);r(26,27,8,5,p.a2);r(30,33,5,6,'#4a4858');r(31,29,1,5,'#2c2838')}
 r(5,25,9,17,b);r(34,25,9,17,b);r(5,25,9,4,a);r(34,25,9,4,a);r(5,30,3,12,d);r(40,30,3,12,d);
 r(20,20,8,5,pele);r(15,4,18,18,a);r(15,4,18,4,p.a2);if(cos){r(16,8,16,12,d);r(16,14,16,3,p.a2);r(14,9,3,8,'#3a3846');r(31,9,3,8,'#3a3846')}else{r(17,10,14,7,pele);r(17,15,14,6,e);r(18,9,12,3,'#3a3846');r(19,11,4,3,'#bfe6ff');r(25,11,4,3,'#bfe6ff');r(21,12,2,2,'#17122b');r(27,12,2,2,'#17122b');r(14,9,3,8,'#3a3846');r(31,9,3,8,'#3a3846')}
 if(!cos){r(7,38,11,6,b);r(28,40,13,6,b);r(16,35,20,8,'#3a3846');r(17,36,18,2,'#767488');r(20,33,9,8,'#24202e');r(22,35,5,4,'#4c4a5a');r(23,36,3,2,'#0c0a14');r(18,43,6,11,'#8a5a34');r(19,43,2,11,'#b07a48');r(13,39,6,6,'#2c2838');r(30,40,6,6,'#2c2838')}else{r(5,40,8,7,b);r(35,40,8,7,b);r(36,34,4,14,'#3a3846')}
}).getContext('2d').getImageData(0,0,48,96).data}
const VERM={a:'#c8463a',a2:'#ec7060',b:'#6a4440',d:'#8e2f2c',e:'#4a3440',pele:'#e8b088'},AZUL={a:'#3470d4',a2:'#6aa2f4',b:'#2c4270',d:'#234c9c',e:'#26304e',pele:'#f0c090'};
const TIPO={ele:boneco(VERM),eu:boneco(AZUL),costas:boneco(AZUL,'costas')};
/* cam {x,y,z,ang,hor}; gente {x,y,t,dor,cai 0..1} -> devolve a caixa de cada um na tela */
function mundo(cam,gente=[],clarao=0){const{x:ox,y:oy,ang=0}=cam,ez0=cam.z??1.62,H=Math.round(224+(cam.hor||0)),fx=Math.sin(ang),fy=Math.cos(ang);ZB.fill(1e9);
 const put=(o,t,s)=>{const f=Math.min(.42,t*.022);FB[o]=tr*s*(1-f)+238*f;FB[o+1]=tg*s*(1-f)+214*f;FB[o+2]=tb*s*(1-f)+178*f+(1-s)*26;FB[o+3]=255};
 for(let X=0;X<AW;X++){const k=(X-AW/2+.5)/FOC,dx=fx+fy*k,dy=fy-fx*k,hs=[];
  for(const B of MAPA){let t0,t1,lado,uu;if(B.r){const ax=ox-B.x,ay=oy-B.y,a=dx*dx+dy*dy,b=ax*dx+ay*dy,cc=ax*ax+ay*ay-B.r*B.r,q=b*b-a*cc;if(q<=0)continue;const s=Math.sqrt(q);t0=(-b-s)/a;t1=(-b+s)/a;if(t0<.05)continue;const nx=(ax+dx*t0)/B.r,ny=(ay+dy*t0)/B.r;uu=Math.atan2(ny,nx)*B.r+9;hs.push([t0,t1,B.z0,B.z1,B.tx,uu,.62+.42*Math.max(0,-nx*.6-ny*.75),0,0,B])}
   else{const m=(B[0]-ox)/dx,n=(B[2]-ox)/dx,p=(B[1]-oy)/dy,q=(B[3]-oy)/dy,x0=Math.min(m,n),y0=Math.min(p,q);t0=Math.max(x0,y0);t1=Math.min(Math.max(m,n),Math.max(p,q));if(t1<=t0||t0<.03)continue;lado=x0>y0;const nx=lado?-Math.sign(dx):0,ny=lado?0:-Math.sign(dy),lz=nx*SOL[0]+ny*SOL[1];uu=lado?oy+dy*t0+40:ox+dx*t0+40;if((lado?B[3]-B[1]:B[2]-B[0])<4)uu-=(lado?B[1]:B[0])+40;hs.push([t0,t1,B[4],B[5],B[6],uu,lz>0?(lado?.9:1.03):.6,lz>0,lado,B])}}
  hs.sort((a,b)=>a[0]-b[0]);
  for(const[t0,t1,z0,z1,tx,uu,luz,sol]of hs){const wx=ox+dx*t0,wy=oy+dy*t0,a=Math.round(H+(ez0-z1)*FOC/t0),z=Math.round(H+(ez0-z0)*FOC/t0);let ov=99,os=1;
   for(let Y=Math.max(0,a);Y<z&&Y<AH;Y++){const i=Y*AW+X;if(ZB[i]<=t0)continue;const v=ez0-(Y+.5-H)*t0/FOC;tex(tx,uu,v-(z1-z0<1.5?z0:0));let s=luz;if(sol){const q=Math.floor(v*16);if(q!=ov){ov=q;os=sombra(Math.round(wx*16)/16-dx*.02,Math.round(wy*16)/16-dy*.02,q/16,gente)?.66:1}s*=os}if(v<.12&&z0==0)s*=.8;ZB[i]=t0;put(i*4,t0,s)}
   if(z1<ez0){const f=Math.max(0,Math.round(H+(ez0-z1)*FOC/t1));for(let Y=f;Y<a&&Y<AH;Y++){const t=(ez0-z1)*FOC/(Y+.5-H),i=Y*AW+X;if(t<=0||ZB[i]<=t)continue;tex(tx==4?4:tx,ox+dx*t+20,tx==4?.7:oy+dy*t+20);ZB[i]=t;put(i*4,t,sombra(ox+dx*t,oy+dy*t,z1+.01,gente)?.74:1.12)}}
   if(z0>ez0){const f=Math.min(AH,Math.round(H+(ez0-z0)*FOC/t1));for(let Y=Math.max(0,z);Y<f;Y++){const t=(ez0-z0)*FOC/(Y+.5-H),i=Y*AW+X;if(ZB[i]<=t)continue;tex(tx,ox+dx*t+20,oy+dy*t+20);ZB[i]=t;put(i*4,t,.5)}}}
  const pa=mod(Math.floor((ang+Math.atan(k))*FOC),PW);
  for(let Y=0;Y<AH;Y++){const i=Y*AW+X;if(ZB[i]<1e8)continue;const o=i*4;if(Y<=H){const p=(Math.max(0,Math.min(PH-1,PH-1-(H-Y)))*PW+pa)*4;FB[o]=PAN[p];FB[o+1]=PAN[p+1];FB[o+2]=PAN[p+2];FB[o+3]=255}
   else{const t=ez0*FOC/(Y+.5-H),wx=ox+dx*t,wy=oy+dy*t,a=Math.floor(wx*16),b=Math.floor(wy*16),l=Math.floor(b/10),p=a+(l&1)*8,n=rui(a,b)*12+rui(Math.floor(p/16),l)*22-16;S3(214+n,180+n,128+n*.8);const jx=mod(p,16)==0,jy=mod(b,10)==0;if((jx||jy)&&rui(a>>1,b>>1)>.2)S3(tr-40,tg-38,tb-32);else if(mod(p,16)==1||mod(b,10)==9)S3(tr+10,tg+10,tb+8);const e=rui(Math.floor(a/7),Math.floor(b/5));if(e>.86&&rui(a,b)>.3)S3(232,202,150);if(rui(a*3,b*7)>.992)S3(130,104,78);ZB[i]=t;put(o,t,sombra((a+.5)/16,(b+.5)/16,0,gente)?.66:1.04)}}}
 const r=[];for(const G of gente){if(G.oculto){r.push(null);continue}const rx=G.x-ox,ry=G.y-oy,d=rx*fx+ry*fy,l=rx*fy-ry*fx;if(d<.2){r.push(null);continue}const s=FOC/d,cai=G.cai||0,w=.9*s,h=1.8*s,cx=AW/2+l*s,y0=H+(ez0-1.8-(G.z||0))*s,T0=TIPO[G.t],pe=H+(ez0-(G.z||0))*s,ang2=cai*PI/2,co=Math.cos(ang2),se=Math.sin(ang2);let vis=0,mx=999;
  const x0=Math.max(0,Math.floor(cx-w/2-(cai?h:0))),x1=Math.min(AW,Math.ceil(cx+w/2+(cai?h:0)));for(let X=x0;X<x1;X++)for(let Y=Math.max(0,Math.floor(y0));Y<Math.min(AH,Math.ceil(pe+(cai?w*.3:0)));Y++){const i=Y*AW+X;if(ZB[i]<d)continue;let px=X+.5-cx,py=pe-Y-.5;if(cai){py+=w*.16*cai;const a=px*co-py*se,b=px*se+py*co;px=a;py=b}const a=Math.floor((px/w+.5)*48),b=Math.floor((1-py/h)*96);if(a<0||a>47||b<0||b>95)continue;const q=(b*48+a)*4;if(T0[q+3]<9)continue;const o=i*4;vis++;mx=Math.min(mx,X);const lu=G.sombra?.72:1;if(G.dor){FB[o]=Math.min(255,T0[q]+120);FB[o+1]=Math.min(255,T0[q+1]+110);FB[o+2]=Math.min(255,T0[q+2]+100)}else{FB[o]=T0[q]*lu;FB[o+1]=T0[q+1]*lu;FB[o+2]=T0[q+2]*lu+(1-lu)*30}ZB[i]=d}
  r.push({x:cx,y:y0,w,h,vis,mx})}
 if(clarao)for(let i=0;i<FB.length;i+=4){const Y=(i>>2)/AW|0,k=clarao*Math.max(.25,Y/AH);FB[i]=Math.min(255,FB[i]+k*70);FB[i+1]=Math.min(255,FB[i+1]+k*50);FB[i+2]+=k*12}
 FX.putImageData(FI,0,0);return r}
const pinta=(x=0,y=0,w=AW,h=AH,sx=0,sy=0,sw=AW,sh=AH)=>{c.imageSmoothingEnabled=false;c.drawImage(FC,Math.round(sx),Math.round(sy),Math.round(sw),Math.round(sh),x,y,w,h)};
/* fuzil e braços, desenho próprio */
const FUZIL=molde(210,190,g=>{const P=(k,...p)=>poli(g,p,k);
 P('#33456f',[14,190],[58,112],[96,132],[74,190]);P('#46608f',[14,190],[58,112],[70,118],[30,190]);P('#22304f',[62,190],[88,130],[96,134],[78,190]);for(let i=0;i<4;i++)P('#2a3a60',[24+i*11,176-i*18],[60+i*8,190-i*18],[60+i*8,192-i*18],[24+i*11,178-i*18]);
 P('#33456f',[158,190],[176,150],[210,172],[210,190]);P('#46608f',[158,190],[176,150],[184,155],[172,190]);
 P('#4a4c5e',[93,6],[99,6],[104,30],[92,30]);P('#34364a',[94,28],[104,26],[140,96],[122,104]);P('#6e7288',[95,28],[98,27],[130,96],[126,98]);P('#2a2b3c',[90,30],[106,26],[110,36],[94,42]);
 P('#8a5630',[98,56],[116,48],[144,96],[122,108]);P('#b57a48',[99,57],[107,53],[131,98],[122,106]);P('#6a3f22',[112,52],[116,48],[144,96],[138,99]);for(let i=0;i<4;i++)P('#5a341c',[108+i*6,66+i*9],[118+i*6,61+i*9],[119+i*6,63+i*9],[109+i*6,68+i*9]);
 P('#3c3e52',[118,104],[148,90],[196,166],[170,190],[150,190]);P('#565a72',[119,105],[132,99],[172,190],[152,190]);P('#7c8198',[132,99],[136,97],[180,184],[174,188]);P('#282a3a',[148,90],[153,94],[201,164],[195,168]);
 P('#232434',[140,122],[156,114],[164,130],[148,138]);P('#8f94aa',[142,124],[152,119],[154,122],[144,127]);P('#a8adc2',[160,140],[164,138],[166,142],[162,144]);P('#a8adc2',[170,160],[174,158],[176,162],[172,164]);
 P('#4a4c5e',[116,92],[132,84],[138,94],[122,102]);P('#7c8198',[117,92],[123,89],[128,98],[122,101]);P('#1c1d2a',[122,84],[126,82],[128,90],[124,92]);P('#1c1d2a',[93,12],[96,4],[99,12]);P('#7be36b',[95,7],[97,7],[97,10],[95,10]);
 P('#5a341c',[134,140],[150,134],[134,190],[106,190]);P('#7c4a28',[136,141],[142,139],[124,190],[108,190]);for(let i=0;i<5;i++)P('#40240f',[130-i*5,152+i*8],[144-i*4,148+i*8],[144-i*4,150+i*8],[130-i*5,154+i*8]);
 P('#2c2838',[60,112],[84,84],[104,88],[116,104],[102,126],[80,138]);P('#433e54',[62,111],[84,86],[92,88],[74,116]);P('#e2ad80',[88,84],[104,78],[112,84],[98,94]);P('#e2ad80',[98,94],[113,87],[120,93],[106,103]);P('#e2ad80',[105,103],[119,96],[124,103],[112,112]);P('#f6cda0',[90,84],[103,79],[105,82],[93,88]);P('#f6cda0',[100,94],[112,88],[114,91],[103,98]);P('#f6cda0',[107,103],[118,98],[120,100],[110,107]);P('#5d5670',[66,112],[78,98],[84,104],[72,120]);
 P('#2c2838',[166,150],[184,138],[202,156],[196,176],[178,176]);P('#e2ad80',[164,146],[178,136],[186,142],[172,154]);P('#f6cda0',[166,146],[178,138],[180,140],[169,149])});
function arma(t,mv=0,tiro=0,baixa=0){const p=mv?Math.sin(t*11)*5:Math.sin(t*2)*1.6,X=Math.round(58+p+tiro*5),Y=Math.round(296+(mv?Math.abs(Math.cos(t*11))*5:Math.cos(t*1.6)*1.4)+tiro*11+baixa*150),bx=X+96,by=Y+3;
 if(tiro>.35){for(let k=0;k<8;k++){const a=k*.785+t*7,r=18+(k&1)*14;linha(bx,by,bx+Math.cos(a)*r,by+Math.sin(a)*r*.9,k&1?'#ffd86a':'#ff9a3a',3)}disco(bx,by,11,'#ffb03a');disco(bx,by,7,'#fff2b0');disco(bx,by,4,'#fff')}
 c.drawImage(FUZIL,X,Y);if(tiro>0){for(let k=0;k<3;k++){const q=1-tiro+k*.22;if(q<1){const x=X+150+q*46+k*5,y=Y+110-q*60+q*q*90;R(x-1,y-1,6,4,INK);R(x,y,4,2,'#f0c050')}}}
 if(tiro<.6&&tiro>0)for(let k=0;k<3;k++)disco(bx-3+k*4,by-8-(1-tiro)*18-k*5,2+k,'rgba(240,236,226,.35)')}
const mira=(k='#7be36b',ab=0,y=224)=>{for(const[a,b,w,h]of[[-13-ab,-1,8,2],[5+ab,-1,8,2],[-1,-13-ab,2,8],[-1,5+ab,2,8]]){R(134+a,y+b-1,w+2,h+2,'rgba(10,8,20,.55)');R(135+a,y+b,w,h,k)}};
const acerto=k=>{for(const[a,b]of[[-1,-1],[1,-1],[-1,1],[1,1]])linha(135+a*7,224+b*7,135+a*14,224+b*14,k,2)};
/* placar, vida e munição (pente inteiro na reserva, como no jogo desde março de 2026) */
function painel(v,bala,seg=72,pl=[7,6],pen=3){R(83,8,104,20,'rgba(20,16,34,.72)');R(83,8,26,20,'#2f62b8');R(161,8,26,20,'#b8402e');T(''+pl[0],96,11,2,'#fff');T(''+pl[1],174,11,2,'#fff');T('1:'+String(seg).padStart(2,'0').slice(-2),135,11,2,'#fff');
 const y=442;R(8,y-6,98,28,'rgba(20,16,34,.72)');const k=v>50?'#7be36b':v>0?'#ff9a3a':'#ff5a4e';R(14,y+5,12,4,k);R(18,y+1,4,12,k);T(''+v,32,y,2,'#fff','l');R(14,y+17,86,3,'#3a3450');R(14,y+17,Math.round(86*v/100),3,k);
 R(168,y-6,94,28,'rgba(20,16,34,.72)');T(''+bala,206,y,2,bala<8?'#ff8a7e':'#fff','r');T('/',212,y,2,'#8d86a8','l');for(let i=0;i<3;i++){R(228+i*10,y,7,13,i<pen?'#e8c46a':'#3a3450');R(229+i*10,y+2,5,9,i<pen?'#8a6a34':'#221d36')}}
function abate(a,ka,b,kb,u){const w=108,x=262-Math.round(w*ez(u/.18));R(x,34,w,20,'rgba(20,16,34,.8)');R(x,34,w,1,'#ff5a4e');R(x,53,w,1,'#ff5a4e');const l=larg(a,1);T(a,x+7,40,1,ka,'l',false);const X=x+14+l;R(X,43,22,3,'#fff');R(X+4,41,10,2,'#fff');R(X+9,46,4,5,'#fff');R(X+19,46,3,3,'#fff');T(b,X+30,40,1,kb,'l',false)}
/* radar da mesma cena */
/* ponto do mundo -> tela */
function ponto(cam,x,y,z){const fx=Math.sin(cam.ang||0),fy=Math.cos(cam.ang||0),a=x-cam.x,b=y-cam.y,d=a*fx+b*fy;return{x:AW/2+(a*fy-b*fx)*FOC/d,y:224+(cam.hor||0)+((cam.z??1.62)-z)*FOC/d,d}}
function radar(X,Y,S,eu,ele,e,cy=2.3){R(X-2,Y-2,S+4,S+4,INK);R(X-1,Y-1,S+2,S+2,'#8f9a80');R(X,Y,S,S,'#38432f');c.save();c.beginPath();c.rect(X,Y,S,S);c.clip();const f=(x,y)=>[X+S*.52+x*e,Y+S*.5-(y-cy)*e];for(let i=0;i<S;i+=12){R(X+i,Y,1,S,'#414d37');R(X,Y+i,S,1,'#414d37')}
 for(const B of MAPA){if(B.r){const[a,b]=f(B.x,B.y);disco(a,b,Math.max(1,Math.round(B.r*e)),'#4f8c88');continue}if(B[4]>.1)continue;const[a,b]=f(B[0],B[3]),w=(B[2]-B[0])*e,h=(B[3]-B[1])*e,alto=B[5]>2.6;R(a,b,w,h,alto?'#cdbb90':'#94693a');if(e>10){R(a,b,w,2,alto?'#eadcb6':'#c0905a')}}
 const P=(p,k,k2,s)=>{const[a,b]=f(...p),r=Math.max(3,Math.round(e*.34));c.fillStyle=k2;for(let j=0;j<e*1.6;j++)c.fillRect(Math.round(a-j*.5),Math.round(b-s*(r+j)),Math.round(j)+1,1);disco(a,b,r+1,INK);disco(a,b,r,k);if(r>3)disco(a-1,b-1,Math.max(1,r-4),'#ffffff80')};if(ele)P(ele,'#ff5a4e','rgba(255,90,78,.35)',-1);if(eu)P(eu,'#58a8ff','rgba(88,168,255,.35)',1);c.restore();return f}
