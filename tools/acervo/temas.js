// Aba "Temas" do acervo. Independente do script de index.html: só lê temas.json.
{
const e=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),lim=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const css=document.createElement('style');css.textContent=`
body.tm #lista,body.tm #v{display:none!important}body:not(.tm) #t{display:none}
.abas{background:var(--grass);padding-top:14px}.abas .in{display:flex;gap:10px}.abas button{flex:0 1 180px}
#t .bar{margin:0}#t .bar .in{align-items:center}#t select{font:inherit;min-height:44px;border-radius:0;border:2px solid var(--ink);background:var(--bg);color:var(--ink);padding:8px 10px}
#t h2{margin-top:30px}#t h3.grupo{margin:30px 0 4px;padding-bottom:8px;border-bottom:3px solid var(--ink)}#t .cont{color:var(--mut);margin:6px 0 14px;max-width:66ch}
#t details{border-top:1px solid var(--line)}#t details:last-child{border-bottom:1px solid var(--line)}
#t summary{cursor:pointer;padding:14px 0;display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:2px 16px;list-style:none}#t summary::-webkit-details-marker{display:none}
#t summary b{font-size:18px;line-height:1.25}#t summary:hover b{color:var(--hot)}#t summary small{grid-column:1;font-size:15px;color:var(--mut);line-height:1.4}
#t summary i{font-style:normal;font-size:14px;font-weight:700;color:var(--mut);grid-column:2;grid-row:1;text-align:right}
#t .dec{display:none;grid-column:3;grid-row:1/span 2;gap:6px;align-items:start}#t.comdb .dec{display:flex}#t .dec button{padding:6px 10px;font-size:15px}#t .dec button[data-d=aprovar][aria-pressed=true]{background:#2f7d3a;border-color:#2f7d3a;color:#fff}#t .dec button[data-d=recusar][aria-pressed=true]{background:var(--hot);border-color:var(--hot);color:var(--onhot)}#t .muda textarea{display:block;width:100%;min-height:88px;font:inherit;border:2px solid var(--ink);border-radius:0;background:var(--bg);color:var(--ink);padding:8px;margin-top:6px}#t .muda button{margin-top:8px}#t .muda label{display:block;margin-top:14px}#t .modo{font-weight:700}#tdec{color:var(--mut);margin-top:4px}@media(max-width:760px){#t .dec{grid-column:1/-1;grid-row:auto;flex-wrap:wrap}}
#t .x{padding:0 0 20px;max-width:72ch}#t .x>*+*{margin-top:12px}#t .x ul{margin-top:12px}`;document.head.append(css);
const nav=document.createElement('div');nav.className='abas';nav.innerHTML='<div class="in"><button data-a="lista">Vídeos</button><button data-a="temas">Temas</button></div>';
const t=document.createElement('div');t.id='t';t.innerHTML=`<div class="bar"><div class="in"><input id="tq" type="search" placeholder="Buscar tema, obra ou fato" aria-label="Buscar temas"><select id="ts" aria-label="Situação"><option value="">Todos os temas</option><option value="livre">Sem vídeo ainda</option><option value="novo">Pesquisa mais recente</option><option value="feito">Já têm vídeo</option><option value="refazer">Formato antigo, a refazer</option><option value="d:nenhuma">Sem decisão sua</option><option value="d:aprovar">Aprovados</option><option value="d:recusar">Recusados</option><option value="d:mudar">Para mudar</option></select><select id="tc" aria-label="Tipo de obra"><option value="">Todo tipo de obra</option></select><select id="tg" aria-label="Agrupar"><option value="m">Agrupar por tipo de obra</option><option value="x">Agrupar por contexto</option><option value="">Sem agrupar</option></select></div></div><main class="in" id="tm"><p class="cont">Carregando os temas…</p></main>`;
const L=document.getElementById('lista');L.before(nav);L.after(t);
const $=i=>document.getElementById(i);let T=null,vids=new Set();
const O={m:['Anime de mangá','Anime de jogo ou brinquedo','Desenho animado (TV)','Animação de cinema','Super-heróis (HQ)','Filme','Série','Game','Livro','Mitologia e folclore','Vida real'],x:['Força, luta e treino','Poderes de energia e elementos','Virar outra coisa','Voar, pular e correr','Corpo humano no limite','Mente e sentidos','Bichos e monstros','Objetos e equipamentos','Tecnologia, robôs e IA','Espaço','Tempo','Terra, clima e desastres','Cenas famosas: dá pra fazer?']};
const S={livre:'Sem vídeo',feito:'Já tem vídeo',refazer:'A refazer'};
const K={conta:' <em>(conta nossa)</em>',pesquisar:' <em>(falta fonte)</em>'};
const pedido=x=>`Crie o roteiro do tema ${x.id} do acervo realidadepixel: ${x.t}${x.o?` (${x.o})`:''}.`+(x.g?` Gancho: ${x.g}`:'');
function linha(x){return `<details data-id="${x.id}"><summary><b>${e(x.t)}</b><i>${S[x.s]}<br>nota ${x.n}</i><span class="dec"><button data-d="aprovar" aria-pressed="false">Aprovar</button><button data-d="recusar" aria-pressed="false">Recusar</button><button data-d="mudar" aria-pressed="false">Mudar</button></span><small>${x.o?e(x.o)+' · ':''}${e(x.m)} · ${e(x.x)}${x.g?'<br>'+e(x.g):''}</small></summary><div class="x"><div class="muda" hidden><p class="modo"></p><button data-troca>Só trocar por outro tema</button><label>Ou escreva o que ajustar neste tema:<textarea></textarea></label><button data-salva>Salvar o ajuste</button> <span class="ok" role="status"></span></div>${x.v?`<p><b>Veredito provável:</b> ${e(x.v)}</p>`:''}${x.p?`<p><b>Falta ver:</b> ${e(x.p)}</p>`:''}${x.f.length?`<ul>${x.f.map(f=>`<li>${e(f.t)}${K[f.k]||''}${f.s.length?'<br>'+f.s.filter(s=>/^https?:\/\//.test(s.u)).map(s=>`<a href="${e(s.u)}" target="_blank" rel="noopener">${e(s.n)}</a>`).join(''):''}</li>`).join('')}</ul>`:''}<div class="a">${x.vd.filter(v=>vids.has(v)).map((v,i)=>`<button data-v="${e(v)}">${i?'Ver versão anterior':'Ver o vídeo'}</button>`).join('')}${x.s==='feito'?'':`<button data-p="${x.id}">Copiar pedido de roteiro</button>`}<span role="status"></span></div></div></details>`}
function mostra(){if(!T)return;const q=lim($('tq').value.trim()),s=$('ts').value,c=$('tc').value;
const r=T.filter(x=>(!s||(s==='novo'?x.l==='novo':s.startsWith('d:')?(D[x.id]?.acao||'nenhuma')===s.slice(2):x.s===s))&&(!c||x.m===c)&&(!q||x.b.includes(q)));
const g=$('tg').value,G=g?[...new Set(r.map(x=>x[g]))].sort((a,b)=>(O[g].indexOf(a)+1||99)-(O[g].indexOf(b)+1||99)):[''];
$('tm').innerHTML=`<h2>${r.length} ${r.length===1?'tema':'temas'}</h2><p id="tdec" role="status"></p><p class="cont">Os de nota maior vêm primeiro. Os fatos foram lidos em resumos de busca: abra a fonte antes de usar o número num roteiro.</p>`+(r.length?G.map(n=>{const q=g?r.filter(x=>x[g]===n):r,l=q.filter(x=>x.s==='livre').length;return (g?`<h3 class="grupo">${e(n)}: ${q.length} ${q.length===1?'tema':'temas'}, ${l} sem vídeo</h3>`:'')+q.map(linha).join('')}).join(''):'<p>Nada encontrado. Tente outra palavra ou troque o filtro.</p>');pinta()}
let db=null,D={};
const ROT={aprovar:'Aprovado',recusar:'Recusado',mudar:'Para mudar'};
function pinta(){const c={aprovar:0,recusar:0,trocar:0,ajustar:0};Object.values(D).forEach(d=>{const k=d.acao==='mudar'?tipo(d):d.acao;if(c[k]!=null)c[k]++});
const p=$('tdec');if(p)p.textContent=db?`Suas decisões: ${c.aprovar} aprovados, ${c.recusar} recusados, ${c.trocar} para trocar, ${c.ajustar} para ajustar. Quando terminar, avise o Claude no chat.`:'';
document.querySelectorAll('#tm details').forEach(el=>{const d=D[el.dataset.id],m=el.querySelector('.muda'),ta=m.querySelector('textarea');
el.querySelectorAll('.dec button').forEach(b=>b.setAttribute('aria-pressed',String(!!d&&d.acao===b.dataset.d)));
m.hidden=!(d&&d.acao==='mudar');if(d&&d.acao==='mudar')m.querySelector('.modo').textContent=tipo(d)==='ajustar'?'Vou ajustar este tema como você escreveu.':'Vou trocar este tema por outro, do mesmo tipo de obra e contexto.';if(d&&document.activeElement!==ta&&!ta.dataset.sujo)ta.value=d.nota||''})}
const tipo=d=>d.tipo||(d.nota?'ajustar':'trocar');
async function grava(id,acao,nota,tp){const x=T.find(i=>i.id==id),ref=db.doc('decisoes/'+id);
if(acao)await ref.set({id:x.id,titulo:x.t,acao,tipo:acao==='mudar'?(tp||'trocar'):'',nota:nota||'',quando:new Date().toISOString()});else await ref.delete()}
window.claude?.use?.('db').then(x=>{if(!x)return;db=x;$('t').classList.add('comdb');
db.collection('decisoes').onSnapshot(sn=>{const n={};sn.docs.forEach(d=>{const v=d.data();if(v&&v.id!=null)n[v.id]=v});D=n;
const f=$('ts').value;if(f.startsWith('d:')&&!document.activeElement?.closest?.('.muda'))mostra();else pinta()},()=>{})}).catch(()=>{});
function troca(){const on=location.hash==='#temas';document.body.classList.toggle('tm',on);nav.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String((b.dataset.a==='temas')===on)));if(on&&!T)carrega()}
let indo=false;async function carrega(){if(indo)return;indo=true;try{const [a,v]=await Promise.all(['temas.json','videos.json'].map(f=>fetch(f).then(r=>{if(!r.ok)throw 0;return r.json()})));vids=new Set(v.map(x=>x.id));
const o={livre:0,refazer:1,feito:2};a.forEach(x=>x.b=lim([x.t,x.o,x.c,x.m,x.x,x.g,x.v,...x.f.map(f=>f.t)].join(' ')));T=a.sort((x,y)=>o[x.s]-o[y.s]||y.n-x.n||(y.l==='novo')-(x.l==='novo')||x.id-y.id);
$('tc').insertAdjacentHTML('beforeend',O.m.filter(m=>T.some(x=>x.m===m)).map(c=>`<option>${e(c)}</option>`).join(''));mostra()}catch{indo=false;$('tm').innerHTML='<p class="cont">Não deu para carregar os temas. Recarregue a página.</p>'}}
nav.onclick=x=>{const b=x.target.closest('button');if(b)location.hash=b.dataset.a};
$('tq').oninput=mostra;$('ts').onchange=mostra;$('tc').onchange=mostra;$('tg').onchange=mostra;
$('tm').oninput=x=>{if(x.target.matches('.muda textarea'))x.target.dataset.sujo='1'};
$('tm').onclick=async x=>{const b=x.target.closest('button');if(!b)return;
if(b.dataset.d||b.dataset.salva!=null||b.dataset.troca!=null){x.preventDefault();if(!db)return;const el=b.closest('details'),id=el.dataset.id,cur=D[id]?.acao,ok=el.querySelector('.ok'),ta=el.querySelector('textarea');
try{if(b.dataset.d==='mudar'){el.open=true;if(cur!=='mudar')await grava(id,'mudar','','trocar');el.querySelector('.muda').hidden=false;ta.focus()}
else if(b.dataset.d){await grava(id,cur===b.dataset.d?null:b.dataset.d)}
else if(b.dataset.troca!=null){ta.value='';delete ta.dataset.sujo;await grava(id,'mudar','','trocar');ok.textContent='Salvo.'}
else{const t=ta.value.trim();if(!t){ok.textContent='Escreva o que ajustar, ou use Só trocar.';ta.focus();return}await grava(id,'mudar',t,'ajustar');delete ta.dataset.sujo;ok.textContent='Salvo.'}}catch{const m='Não deu para salvar. Tente de novo.';if(b.dataset.salva!=null)ok.textContent=m;else $("tdec").textContent=m}return}if(b.dataset.v){location.hash=b.dataset.v;return}const d=T.find(i=>i.id==b.dataset.p),o=b.parentNode.querySelector('[role=status]');try{await navigator.clipboard.writeText(pedido(d));o.textContent='Copiado. Cole numa sessão do Claude.'}catch{o.textContent=pedido(d)}};
addEventListener('hashchange',troca);troca();
}
