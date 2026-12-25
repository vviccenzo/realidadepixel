// Decide o que postar e guarda o que já foi. Não acessa a internet. Uso: node publicar.js <comando>
//   proximos [max]                    lista o que programar agora (JSON)
//   inicio  ID youtube|tiktok "AAAA-MM-DD HH:MM"   marca que o envio começou
//   feito   ID youtube|tiktok [link]  marca como programado
//   falhou  ID youtube|tiktok "motivo"
//   importa ARQUIVO                   junta as marcações lidas da página Agenda
//   doc     ID                        mostra o registro para gravar na página
//   precisa                           sai com 1 se não há nada a programar agora
//   resumo
const fs=require('fs'),path=require('path'),P=n=>path.join(__dirname,n);
const A=JSON.parse(fs.readFileSync(P('agenda.json'),'utf8')),arq=P('estado.json');
let E=fs.existsSync(arq)?JSON.parse(fs.readFileSync(arq,'utf8')):{};
const salva=()=>{fs.writeFileSync(arq+'.tmp',JSON.stringify(E,null,1));fs.renameSync(arq+'.tmp',arq)};
const DIAS={youtube:21,tiktok:9},agora=()=>process.env.AGORA?new Date(process.env.AGORA):new Date();
const quando=(d,h)=>new Date(`${d}T${h}:00-03:00`),dia=t=>new Date(t.getTime()-108e5).toISOString().slice(0,10);
const [,,cmd,id,pl,extra]=process.argv,item=()=>{const x=A.find(x=>x.id===id);if(!x||!(pl in DIAS))throw Error('id ou plataforma inválida');return x};
const poe=o=>{item();E[id]=E[id]||{id};E[id][pl]={...E[id][pl],...o,em:new Date().toISOString()};salva();console.log(JSON.stringify(E[id]))};
if(cmd==='proximos'||cmd==='precisa'){
 const max=+id||6,n=agora(),out={agora_brasilia:new Date(n-108e5).toISOString().slice(0,16).replace('T',' ')};
 for(const p in DIAS){
  const uso=new Set(),fim=n.getTime()+DIAS[p]*864e5,min=n.getTime()+36e5;
  for(const x of A){const e=E[x.id]?.[p];if(e?.quando&&e.s!=='pendente')uso.add(x.canal+e.quando);else if(quando(x.data,x.hora)>=min)uso.add(`${x.canal}${x.data} ${x.hora}`)}
  const r=[];for(const x of A){const e=E[x.id]?.[p];if(e?.s==='feito'||(e?.tentativas>=2&&e.s==='falhou'))continue;let q=`${x.data} ${x.hora}`,atrasado=false;
   if(quando(x.data,x.hora)>fim)continue;
   if(quando(x.data,x.hora)<min){atrasado=true;q='';for(let k=0;k<60&&!q;k++){const d=dia(new Date(n.getTime()+k*864e5));if(quando(d,'21:00')>=min&&quando(d,'21:00')<=fim&&!uso.has(`${x.canal}${d} 21:00`)){q=`${d} 21:00`;uso.add(x.canal+q)}}if(!q)continue}
   const f=P(path.join('videos',x.arquivo)),tem=fs.existsSync(f);
   r.push({id:x.id,canal:x.canal,programar_para:q,...(atrasado?{atrasado}:{}),...(e?.s==='enviando'?{conferir_antes:'um envio começou e não terminou; veja se já está na plataforma'}:{}),...(tem?{arquivo:f}:{falta_arquivo:x.arquivo,onda:x.onda}),...(p==='youtube'?{titulo:x.titulo,descricao:x.descricao}:{legenda:x.tiktok})})}
  r.sort((a,b)=>a.programar_para<b.programar_para?-1:1);out[p]=r.slice(0,max);out[p+'_restam_na_janela']=Math.max(0,r.length-max)}
 if(cmd==='precisa'){const n=out.youtube.length+out.tiktok.length;console.log(n?'Há vídeos para programar.':'Tudo em dia.');process.exitCode=n?0:1}else console.log(JSON.stringify(out,null,1))}
else if(cmd==='inicio'){if(!/^\d{4}-\d\d-\d\d \d\d:\d\d$/.test(extra||''))throw Error('diga a data: "AAAA-MM-DD HH:MM"');poe({s:'enviando',quando:extra})}
else if(cmd==='feito')poe({s:'feito',link:extra||''});
else if(cmd==='falhou')poe({s:'falhou',motivo:extra||'',tentativas:(E[id]?.[pl]?.tentativas||0)+1});
else if(cmd==='importa'){let n=0;const v=new Set(A.map(x=>x.id));for(const l of fs.readFileSync(id,'utf8').split('\n')){let o;try{o=JSON.parse(l.trim().replace(/,$/,''))}catch{continue}for(const r of Array.isArray(o)?o:o.docs||[o]){const d=r.data||r;if(!v.has(d.id))continue;for(const p in DIAS)if(d[p]?.em&&d[p].em>(E[d.id]?.[p]?.em||'')){E[d.id]=E[d.id]||{id:d.id};E[d.id][p]=d[p];n++}}}salva();console.log(n+' marcações novas')}
else if(cmd==='doc')console.log(JSON.stringify(E[id]||{id}));
else if(cmd==='resumo'){for(const p in DIAS){const c={};for(const x of A){const s=E[x.id]?.[p]?.s||'pendente';c[s]=(c[s]||0)+1}console.log(p,JSON.stringify(c))}for(const x of A)for(const p in DIAS)if(E[x.id]?.[p]?.s==='falhou')console.log('falhou:',x.id,p,E[x.id][p].motivo)}
else{console.log('comandos: proximos, inicio, feito, falhou, importa, doc, precisa, resumo');process.exitCode=1}
