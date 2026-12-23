// Aba "Temas" do acervo. Independente do script de index.html: só lê temas.json.
{
const e=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),lim=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const css=document.createElement('style');css.textContent=`
body.tm #lista,body.tm #v{display:none!important}body:not(.tm) #t{display:none}
.abas{background:var(--grass);padding-top:14px}.abas .in{display:flex;gap:10px}.abas button{flex:0 1 180px}
#t .bar{margin:0}#t .bar .in{align-items:center}#t select{font:inherit;min-height:44px;border-radius:0;border:2px solid var(--ink);background:var(--bg);color:var(--ink);padding:8px 10px}
#t h2{margin-top:30px}#t .cont{color:var(--mut);margin:6px 0 14px;max-width:66ch}
#t details{border-top:1px solid var(--line)}#t details:last-child{border-bottom:1px solid var(--line)}
#t summary{cursor:pointer;padding:14px 0;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 16px;list-style:none}#t summary::-webkit-details-marker{display:none}
#t summary b{font-size:18px;line-height:1.25}#t summary:hover b{color:var(--hot)}#t summary small{grid-column:1;font-size:15px;color:var(--mut);line-height:1.4}
#t summary i{font-style:normal;font-size:14px;font-weight:700;color:var(--mut);grid-column:2;grid-row:1;text-align:right}
#t .x{padding:0 0 20px;max-width:72ch}#t .x>*+*{margin-top:12px}#t .x ul{margin-top:12px}`;document.head.append(css);
const nav=document.createElement('div');nav.className='abas';nav.innerHTML='<div class="in"><button data-a="lista">Vídeos</button><button data-a="temas">Temas</button></div>';
const t=document.createElement('div');t.id='t';t.innerHTML=`<div class="bar"><div class="in"><input id="tq" type="search" placeholder="Buscar tema, obra ou fato" aria-label="Buscar temas"><select id="ts" aria-label="Situação"><option value="">Todos os temas</option><option value="livre">Sem vídeo ainda</option><option value="novo">Pesquisa mais recente</option><option value="feito">Já têm vídeo</option><option value="refazer">Formato antigo, a refazer</option></select><select id="tc" aria-label="Categoria"><option value="">Todas as categorias</option></select></div></div><main class="in" id="tm"><p class="cont">Carregando os temas…</p></main>`;
const L=document.getElementById('lista');L.before(nav);L.after(t);
const $=i=>document.getElementById(i);let T=null,vids=new Set();
const S={livre:'Sem vídeo',feito:'Já tem vídeo',refazer:'A refazer'};
const K={conta:' <em>(conta nossa)</em>',pesquisar:' <em>(falta fonte)</em>'};
const pedido=x=>`Crie o roteiro do tema ${x.id} do acervo realidadepixel: ${x.t}${x.o?` (${x.o})`:''}.`+(x.g?` Gancho: ${x.g}`:'');
function linha(x){return `<details data-id="${x.id}"><summary><b>${e(x.t)}</b><i>${S[x.s]}<br>nota ${x.n}</i><small>${x.o?e(x.o)+' · ':''}${e(x.c)}${x.g?'<br>'+e(x.g):''}</small></summary><div class="x">${x.v?`<p><b>Veredito provável:</b> ${e(x.v)}</p>`:''}${x.p?`<p><b>Falta ver:</b> ${e(x.p)}</p>`:''}${x.f.length?`<ul>${x.f.map(f=>`<li>${e(f.t)}${K[f.k]||''}${f.s.length?'<br>'+f.s.filter(s=>/^https?:\/\//.test(s.u)).map(s=>`<a href="${e(s.u)}" target="_blank" rel="noopener">${e(s.n)}</a>`).join(''):''}</li>`).join('')}</ul>`:''}<div class="a">${x.vd.filter(v=>vids.has(v)).map((v,i)=>`<button data-v="${e(v)}">${i?'Ver versão anterior':'Ver o vídeo'}</button>`).join('')}${x.s==='feito'?'':`<button data-p="${x.id}">Copiar pedido de roteiro</button>`}<span role="status"></span></div></div></details>`}
function mostra(){if(!T)return;const q=lim($('tq').value.trim()),s=$('ts').value,c=$('tc').value;
const r=T.filter(x=>(!s||(s==='novo'?x.l==='novo':x.s===s))&&(!c||x.c===c)&&(!q||x.b.includes(q)));
$('tm').innerHTML=`<h2>${r.length} ${r.length===1?'tema':'temas'}</h2><p class="cont">Os de nota maior vêm primeiro. Os fatos foram lidos em resumos de busca: abra a fonte antes de usar o número num roteiro.</p>`+(r.length?r.map(linha).join(''):'<p>Nada encontrado. Tente outra palavra ou troque o filtro.</p>')}
function troca(){const on=location.hash==='#temas';document.body.classList.toggle('tm',on);nav.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String((b.dataset.a==='temas')===on)));if(on&&!T)carrega()}
let indo=false;async function carrega(){if(indo)return;indo=true;try{const [a,v]=await Promise.all(['temas.json','videos.json'].map(f=>fetch(f).then(r=>{if(!r.ok)throw 0;return r.json()})));vids=new Set(v.map(x=>x.id));
const o={livre:0,refazer:1,feito:2};a.forEach(x=>x.b=lim([x.t,x.o,x.c,x.g,x.v,...x.f.map(f=>f.t)].join(' ')));T=a.sort((x,y)=>o[x.s]-o[y.s]||y.n-x.n||(y.l==='novo')-(x.l==='novo')||x.id-y.id);
$('tc').insertAdjacentHTML('beforeend',[...new Set(T.map(x=>x.c))].sort((a,b)=>a.localeCompare(b,'pt')).map(c=>`<option>${e(c)}</option>`).join(''));mostra()}catch{indo=false;$('tm').innerHTML='<p class="cont">Não deu para carregar os temas. Recarregue a página.</p>'}}
nav.onclick=x=>{const b=x.target.closest('button');if(b)location.hash=b.dataset.a};
$('tq').oninput=mostra;$('ts').onchange=mostra;$('tc').onchange=mostra;
$('tm').onclick=async x=>{const b=x.target.closest('button');if(!b)return;if(b.dataset.v){location.hash=b.dataset.v;return}const d=T.find(i=>i.id==b.dataset.p),o=b.parentNode.querySelector('[role=status]');try{await navigator.clipboard.writeText(pedido(d));o.textContent='Copiado. Cole numa sessão do Claude.'}catch{o.textContent=pedido(d)}};
addEventListener('hashchange',troca);troca();
}
