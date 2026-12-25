// Painel local de publicação. Só prepara: não faz login, não publica e não lê senha, cookie ou token.
// Abrir: node painel.cjs   (ou dois cliques em "Abrir painel.bat"). Sem dependências; usa ffmpeg e ffprobe.
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os'), zlib = require('zlib'), { execFile, spawn } = require('child_process');
const BASE = process.env.PAINEL_BASE || __dirname, PORTA = +(process.env.PAINEL_PORTA || 4747), P = (...a) => path.join(BASE, ...a);
const FILA = P('fila'), PRONTO = P('pronto'), ARQ = P('estado.json');
const REDES = JSON.parse(fs.readFileSync(path.join(__dirname, 'redes.json'), 'utf8'));
for (const d of [FILA, PRONTO]) fs.mkdirSync(d, { recursive: true });

// ---- estado (um JSON só, gravado de forma atômica, com cópia da versão anterior)
let E = { config: { inicio: '2027-01-05', por_dia: 1, horarios: ['18:00', '12:00', '21:00'], redes: {} }, videos: {} };
if (fs.existsSync(ARQ)) { const g = JSON.parse(fs.readFileSync(ARQ, 'utf8')); E = { config: { ...E.config, ...g.config }, videos: g.videos || {} }; }
function salva() { if (fs.existsSync(ARQ)) fs.copyFileSync(ARQ, ARQ + '.bak'); fs.writeFileSync(ARQ + '.tmp', JSON.stringify(E, null, 1)); fs.renameSync(ARQ + '.tmp', ARQ); }
const ativas = () => REDES.filter(r => E.config.redes[r.id] ?? r.ativa);
const hoje = () => { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };
const soma = (d, n) => new Date(Date.parse(d + 'T00:00:00Z') + n * 864e5).toISOString().slice(0, 10);
class Aviso extends Error {}

// ---- fila: uma pasta por episódio, com um MP4 e, se houver, a capa
const pastas = () => fs.readdirSync(FILA, { withFileTypes: true }).filter(d => d.isDirectory()).map(d => d.name);
const acha = (id, re) => { const f = fs.readdirSync(path.join(FILA, id)).filter(x => re.test(x)).sort()[0]; return f && path.join(FILA, id, f); };
const video = id => acha(id, /\.mp4$/i), capa = id => acha(id, /\.(png|jpe?g|webp)$/i) || (fs.existsSync(path.join(PRONTO, id + '.jpg')) ? path.join(PRONTO, id + '.jpg') : null);
const reg = id => (E.videos[id] ||= { titulo: '', descricao: '', tags: '', ordem: 9999, redes: {} });

// ---- validação e cópia limpa
const roda = (c, a) => new Promise((ok, ruim) => execFile(c, a, { maxBuffer: 1 << 26, windowsHide: true }, (e, o, s) => e ? ruim(e.code === 'ENOENT' ? new Aviso('Falta o ffmpeg. No terminal: winget install Gyan.FFmpeg. Depois feche e abra o painel.') : new Aviso((s || e.message).trim().split('\n').pop())) : ok(o)));
const sonda = async f => JSON.parse(await roda('ffprobe', ['-v', 'error', '-show_streams', '-show_format', '-of', 'json', f]));
function confere(j) {
  const v = j.streams.find(s => s.codec_type === 'video') || {}, a = j.streams.find(s => s.codec_type === 'audio') || {}, seg = +(+j.format.duration).toFixed(1), [n, d] = (v.r_frame_rate || '0/1').split('/');
  const erros = [], avisos = [];
  if (v.width !== 1080 || v.height !== 1920) erros.push(`Tamanho ${v.width || '?'}x${v.height || '?'}; o certo é 1080x1920.`);
  if (v.codec_name !== 'h264') erros.push(`Vídeo em ${v.codec_name || 'formato desconhecido'}; o certo é H.264.`);
  if (Math.abs(n / d - 30) > .01) erros.push(`${+(n / d).toFixed(2)} fps; o certo é 30.`);
  if (a.codec_name !== 'aac') erros.push(a.codec_name ? `Áudio em ${a.codec_name}; o certo é AAC.` : 'Sem áudio.');
  else if (a.sample_rate !== '48000') erros.push(`Áudio em ${a.sample_rate} Hz; o certo é 48000.`);
  if (seg <= 60) avisos.push(`Tem ${seg} s: o TikTok só paga vídeo com mais de 1 minuto.`);
  for (const r of ativas()) if (r.maximo_seg && seg > r.maximo_seg) avisos.push(`${r.nome}: passa do limite de ${r.maximo_seg} s.`);
  return { seg, erros, avisos };
}
async function prepara(id) {
  const f = video(id); if (!f) throw new Aviso('Não há MP4 na pasta deste episódio.');
  const s = fs.statSync(f), c = confere(await sonda(f)), limpo = path.join(PRONTO, id + '.mp4'), tmp = path.join(PRONTO, id + '.tmp.mp4');
  if (!c.erros.length) {
    await roda('ffmpeg', ['-v', 'error', '-y', '-i', f, '-map', '0:v:0', '-map', '0:a:0', '-map_metadata', '-1', '-map_chapters', '-1', '-c', 'copy', '-bsf:v', 'filter_units=remove_types=6', '-fflags', '+bitexact', '-flags:v', '+bitexact', '-flags:a', '+bitexact', '-movflags', '+faststart', tmp]);
    const j = await sonda(tmp), sobra = [j.format, ...j.streams].flatMap(x => Object.keys(x.tags || {})).filter(k => !/^(major_brand|minor_version|compatible_brands|language|handler_name|vendor_id)$/.test(k));
    if (sobra.length || Math.abs(+j.format.duration - c.seg) > .5) { fs.rmSync(tmp); throw new Aviso('A cópia limpa não passou na conferência: ' + (sobra.join(', ') || 'duração diferente')); }
    fs.renameSync(tmp, limpo);
  } else fs.rmSync(limpo, { force: true });
  if (!acha(id, /\.(png|jpe?g|webp)$/i)) await roda('ffmpeg', ['-v', 'error', '-y', '-ss', '1', '-i', f, '-frames:v', '1', '-vf', 'scale=540:-1', path.join(PRONTO, id + '.jpg')]);
  reg(id).check = { ...c, tam: s.size, mt: s.mtimeMs };
}
let vez = Promise.resolve(); const andando = { n: 0, erro: '' };
function preparaNovos() { // um de cada vez, em segundo plano
  for (const id of pastas()) {
    const f = video(id), k = reg(id).check; if (!f || reg(id).naFila) continue; const s = fs.statSync(f);
    if (k && k.tam === s.size && k.mt === s.mtimeMs && (k.erros.length || fs.existsSync(path.join(PRONTO, id + '.mp4')))) continue;
    Object.defineProperty(reg(id), 'naFila', { value: true, configurable: true }); andando.n++;
    vez = vez.then(() => prepara(id)).then(() => { andando.erro = ''; salva(); }, e => { andando.erro = `${id}: ${e.message}`; }).finally(() => { delete reg(id).naFila; andando.n--; });
  }
}

// ---- textos: escritos uma vez, adaptados por rede
const corta = (t, n) => [...t].length <= n ? t : [...t].slice(0, n - 1).join('').replace(/\s+\S*$/, '') + '…';
function textos(r, v) {
  const tags = [...new Set((v.tags.match(/#[^\s#]+/g) || []).map(t => t.toLowerCase()))].filter(t => r.id === 'youtube' || t !== '#shorts').slice(0, r.tags).join(' '), sobra = r.limite - (tags ? tags.length + 2 : 0);
  if (r.id === 'youtube') return { titulo: corta(v.titulo, 100), descricao: [corta(v.descricao || v.titulo, sobra), tags].filter(Boolean).join('\n\n') };
  const longo = r.id === 'meta' && v.descricao ? `${v.titulo}\n\n${v.descricao}` : v.titulo;
  return { legenda: [corta(longo, sobra), tags].filter(Boolean).join(r.id === 'meta' ? '\n\n' : ' ') };
}

// ---- agenda: quem já tem data fica nela; o resto ocupa os próximos dias livres, a partir de hoje
function lista() {
  const c = E.config, A = ativas(), L = pastas().map(id => ({ id, ...reg(id) })).sort((a, b) => a.ordem - b.ordem || (a.id < b.id ? -1 : 1)), uso = {};
  for (const v of L) { v.falta = A.filter(r => !['agendado', 'publicado'].includes(v.redes[r.id]?.s)).map(r => r.id); v.dia = Object.values(v.redes).filter(x => x.s !== 'rascunho' && x.data).map(x => x.data).sort()[0]; v.fixo = !!v.dia; if (v.dia) uso[v.dia] = (uso[v.dia] || 0) + 1; }
  let d = c.inicio > hoje() ? c.inicio : hoje();
  for (const v of L) if (!v.dia) { while ((uso[d] || 0) >= c.por_dia) d = soma(d, 1); v.dia = d; v.hora = c.horarios[uso[d] || 0] || '18:00'; uso[d] = (uso[d] || 0) + 1; }
  for (const v of L) { v.hora ||= Object.values(v.redes).find(x => x.data === v.dia && x.hora)?.hora || c.horarios[0]; v.textos = Object.fromEntries(REDES.map(r => [r.id, textos(r, v)])); v.temVideo = !!video(v.id); v.temCapa = !!capa(v.id); v.pronto = fs.existsSync(path.join(PRONTO, v.id + '.mp4')); }
  return L.sort((a, b) => a.dia < b.dia ? -1 : a.dia > b.dia ? 1 : a.hora < b.hora ? -1 : 1);
}

// ---- ZIP das ondas ("Baixar todos (ZIP)" no acervo): cada vídeo vira uma pasta na fila
function* leZip(f) {
  const h = fs.openSync(f, 'r'); try {
    const T = fs.fstatSync(h).size, le = (p, n) => { const b = Buffer.alloc(n); if (fs.readSync(h, b, 0, n, p) !== n) throw new Aviso('ZIP incompleto: ' + path.basename(f)); return b; };
    const n = Math.min(T, 65557), fim = le(T - n, n), i = fim.lastIndexOf(Buffer.from([80, 75, 5, 6])); if (i < 0) throw new Aviso('ZIP incompleto: ' + path.basename(f) + '. Baixe de novo.');
    const dir = le(fim.readUInt32LE(i + 16), fim.readUInt32LE(i + 12));
    for (let p = 0; p + 46 <= dir.length;) {
      const m = dir.readUInt16LE(p + 10), crc = dir.readUInt32LE(p + 16), c = dir.readUInt32LE(p + 20), nl = dir.readUInt16LE(p + 28), o = dir.readUInt32LE(p + 42), nome = dir.toString('utf8', p + 46, p + 46 + nl);
      yield { nome, dados: () => { const l = le(o, 30), b = le(o + 30 + l.readUInt16LE(26) + l.readUInt16LE(28), c), r = m ? zlib.inflateRawSync(b) : b; if (zlib.crc32 && zlib.crc32(r) !== crc) throw new Aviso('Arquivo corrompido no ZIP: ' + nome); return r; } };
      p += 46 + nl + dir.readUInt16LE(p + 30) + dir.readUInt16LE(p + 32);
    }
  } finally { fs.closeSync(h); }
}
function importa() {
  const dirs = [process.env.PAINEL_DOWNLOADS || path.join(os.homedir(), 'Downloads'), BASE], Z = dirs.filter(d => fs.existsSync(d)).flatMap(d => fs.readdirSync(d).filter(f => /^onda-\d+-realidadepixel.*\.zip$/i.test(f)).map(f => path.join(d, f)));
  if (!Z.length) throw new Aviso('Nenhum ZIP de onda em ' + dirs[0] + '. Baixe em "Baixar todos (ZIP)", na página da onda.');
  let novos = 0, ja = 0;
  for (const z of Z) {
    const onda = +path.basename(z).match(/\d+/)[0], itens = [...leZip(z)].map(x => x.nome), I = {};
    for (const x of leZip(z)) if (x.nome === 'videos.json') for (const v of JSON.parse(x.dados().toString('utf8'))) I[v.id] = v;
    if (!itens.length) continue;
    for (const x of leZip(z)) {
      const id = (x.nome.match(/^([a-z0-9][a-z0-9-]*)\.mp4$/i) || [])[1]; if (!id) continue;
      const dir = path.join(FILA, id); if (fs.existsSync(dir) && video(id)) { ja++; continue; }
      fs.mkdirSync(dir, { recursive: true }); fs.writeFileSync(path.join(dir, id + '.parte'), x.dados()); fs.renameSync(path.join(dir, id + '.parte'), path.join(dir, id + '.mp4'));
      const i = I[id], r = reg(id); if (i && !r.titulo) Object.assign(r, { titulo: `${i.titulo}: ${i.pergunta}`, descricao: 'Ficção científica na vida real, em pixel art.', tags: i.tags, ordem: onda * 100 + i.ordem }); novos++;
    }
  }
  salva(); return `${novos} vídeos novos` + (ja ? `, ${ja} já estavam na fila` : '') + '.';
}

// ---- ações do painel
const DATA = /^\d{4}-\d\d-\d\d$/, HORA = /^([01]\d|2[0-3]):[0-5]\d$/;
const acoes = {
  importar: () => ({ msg: importa() }),
  salvar: b => { const r = reg(b.id); for (const k of ['titulo', 'descricao', 'tags']) r[k] = String(b[k] ?? r[k]).trim(); salva(); return { msg: 'Textos salvos.' }; },
  preparar: b => { delete reg(b.id).check; return { msg: 'Conferindo o arquivo…' }; },
  marcar: b => {
    if (!REDES.some(r => r.id === b.rede) || !['rascunho', 'agendado', 'publicado'].includes(b.s)) throw new Aviso('Rede ou situação inválida.');
    if (b.s !== 'rascunho' && (!DATA.test(b.data) || !HORA.test(b.hora))) throw new Aviso('Preencha a data e a hora.');
    if (b.link && !/^https:\/\//.test(b.link)) throw new Aviso('O link precisa começar com https://');
    reg(b.id).redes[b.rede] = { s: b.s, data: b.data || '', hora: b.hora || '', link: b.link || '', em: new Date().toISOString() }; salva(); return { msg: { rascunho: 'Voltou para rascunho.', agendado: 'Marcado como agendado.', publicado: 'Marcado como publicado.' }[b.s] };
  },
  mostrar: b => {
    const f = path.join(PRONTO, b.id + '.mp4'); if (!fs.existsSync(f)) throw new Aviso('A cópia limpa ainda não está pronta.');
    if (process.platform === 'win32') spawn('explorer.exe', [`/select,"${f}"`], { windowsVerbatimArguments: true, detached: true, stdio: 'ignore' }).unref();
    else spawn(process.platform === 'darwin' ? 'open' : 'xdg-open', process.platform === 'darwin' ? ['-R', f] : [PRONTO], { stdio: 'ignore' }).on('error', () => {});
    return { msg: 'Arquivo: ' + f };
  },
  config: b => { const c = E.config; if (DATA.test(b.inicio)) c.inicio = b.inicio; if ([1, 2, 3].includes(+b.por_dia)) c.por_dia = +b.por_dia; if (HORA.test(b.hora)) c.horarios[0] = b.hora; for (const r of REDES) if (typeof b.redes?.[r.id] === 'boolean') c.redes[r.id] = b.redes[r.id]; salva(); return { msg: 'Ajustes salvos.' }; }
};
function manda(res, cod, t, corpo) { res.writeHead(cod, { 'content-type': t, 'cache-control': 'no-store', 'x-content-type-options': 'nosniff', 'x-frame-options': 'DENY', 'content-security-policy': "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'" }); res.end(corpo); }
function arquivo(req, res, f, t) { // com Range, para o vídeo poder avançar
  const n = fs.statSync(f).size, m = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || ''); let a = 0, z = n - 1;
  if (m && (m[1] || m[2])) { if (m[1]) { a = +m[1]; if (m[2]) z = Math.min(z, +m[2]); } else a = Math.max(0, n - m[2]); if (a > z) { res.writeHead(416, { 'content-range': `bytes */${n}` }); return res.end(); } }
  res.writeHead(m ? 206 : 200, { 'content-type': t, 'accept-ranges': 'bytes', 'content-length': z - a + 1, ...(m ? { 'content-range': `bytes ${a}-${z}/${n}` } : {}) }); fs.createReadStream(f, { start: a, end: z }).on('error', () => res.destroy()).pipe(res);
}
const S = http.createServer((req, res) => {
  const casas = [`127.0.0.1:${PORTA}`, `localhost:${PORTA}`]; // só esta máquina e só esta página
  if (!casas.includes(req.headers.host) || (req.headers.origin && !casas.some(c => req.headers.origin === 'http://' + c))) return manda(res, 403, 'text/plain', 'proibido');
  const u = new URL(req.url, 'http://x'), J = (c, o) => manda(res, c, 'application/json; charset=utf-8', JSON.stringify(o));
  try {
    if (req.method === 'GET') {
      if (u.pathname === '/') return manda(res, 200, 'text/html; charset=utf-8', fs.readFileSync(path.join(__dirname, 'painel.html')));
      if (u.pathname === '/api/tudo') { preparaNovos(); return J(200, { hoje: hoje(), config: E.config, redes: REDES.map(r => ({ ...r, ativa: ativas().includes(r) })), videos: lista(), andando, pasta: FILA }); }
      const m = /^\/(video|capa)\/([^/]+)$/.exec(u.pathname), id = m && decodeURIComponent(m[2]);
      if (m && pastas().includes(id)) { const f = m[1] === 'video' ? video(id) : capa(id); if (f) return arquivo(req, res, f, { '.mp4': 'video/mp4', '.png': 'image/png', '.webp': 'image/webp' }[path.extname(f).toLowerCase()] || 'image/jpeg'); }
      return manda(res, 404, 'text/plain', 'não achei');
    }
    const fn = req.method === 'POST' && Object.hasOwn(acoes, u.pathname.slice(5)) && u.pathname.startsWith('/api/') && acoes[u.pathname.slice(5)];
    if (!fn || !/^application\/json/.test(req.headers['content-type'] || '')) return J(400, { erro: 'Pedido inválido.' });
    let t = ''; req.setEncoding('utf8'); req.on('data', d => { t += d; if (t.length > 1e5) req.destroy(); });
    req.on('end', () => { try { const b = JSON.parse(t || '{}'); if (['salvar', 'preparar', 'marcar', 'mostrar'].includes(u.pathname.slice(5)) && !pastas().includes(b.id)) throw new Aviso('Episódio não encontrado na fila.'); J(200, fn(b)); } catch (e) { if (!(e instanceof Aviso)) console.error(e); J(400, { erro: e instanceof Aviso ? e.message : 'Algo deu errado: ' + e.message }); } });
  } catch (e) { console.error(e); J(500, { erro: e.message }); }
});
const abre = () => { const u = `http://127.0.0.1:${PORTA}`; console.log('Painel aberto em ' + u + '\nPara fechar, feche esta janela.'); if (process.platform === 'win32' && !process.env.PAINEL_QUIETO) spawn('cmd', ['/c', 'start', '', u], { detached: true, stdio: 'ignore' }).unref(); };
S.on('error', e => { if (e.code === 'EADDRINUSE') { console.log('O painel já estava aberto.'); abre(); setTimeout(() => process.exit(0), 1500); } else throw e; });
S.listen(PORTA, '127.0.0.1', abre);
