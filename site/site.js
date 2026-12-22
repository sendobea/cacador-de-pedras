const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const sem = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const foto = (p, cls, extra) =>
  p.foto ? `<img class="${cls}" src="${p.foto}" alt="Foto de ${p.nome}"${extra || ''}>`
         : `<div class="${cls}">${p.svg}</div>`;
/* as formas vem do conteudo.py, para existirem num lugar so */
const FORMAS = /*@FORMAS@*/;
const marca = (g, c) =>
  `<svg viewBox="0 0 16 16" class="mk" aria-hidden="true" style="--c:${c}">${FORMAS[g]}</svg>`;

const CURTO = { 'Mineral': 'mineral', 'Rocha magmática': 'magmática', 'Rocha sedimentar': 'sedimentar', 'Rocha metamórfica': 'metamórfica' };

/* ---------------- navegação ---------------- */
function irPara(sec) {
  $$('.sec').forEach(s => s.classList.toggle('on', s.id === 's-' + sec));
  $$('.mb').forEach(b => b.classList.toggle('on', b.dataset.sec === sec));
  /* no celular o menu e suspenso: fecha ele e escreve no botao onde voce esta */
  const bt = $$('.mb').find(b => b.dataset.sec === sec);
  fechaMenu();
  if (bt) $('#mnavt').textContent = bt.textContent.trim();
  window.scrollTo({ top: 0, behavior: 'instant' });
}
/* o menu suspenso do celular. No computador o botao nem aparece. */
function fechaMenu() {
  const b = $('#mnavb');
  if (!b) return;
  b.setAttribute('aria-expanded', 'false');
  $('#menu').classList.remove('aberto');
}
if ($('#mnavb')) {
  $('#mnavb').onclick = e => {
    e.stopPropagation();
    const b = $('#mnavb'), abre = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', abre ? 'true' : 'false');
    $('#menu').classList.toggle('aberto', abre);
  };
  document.addEventListener('click', e => {
    if (!e.target.closest('.mnav')) fechaMenu();
  });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') fechaMenu(); });
}
$$('.mb').forEach(b => b.onclick = () => irPara(b.dataset.sec));
$$('[data-go]').forEach(b => b.onclick = () => irPara(b.dataset.go));

function aba(k) {
  $$('.sb').forEach(b => b.classList.toggle('on', b.dataset.ab === k));
  $$('.pane').forEach(p => p.classList.toggle('on', p.id === 'ab-' + k));
}
$$('.sb').forEach(b => b.onclick = () => aba(b.dataset.ab));
aba('ciclo');

$$('.hot').forEach(r => r.onclick = () => { aba(r.dataset.ir); $('.subnav').scrollIntoView({ block: 'start' }); });

/* ---------------- tamanho da letra ---------------- */
const PASSOS = [1, 1.12, 1.26, 1.42, 1.6];
let passo = 1;   // ja abre um degrau acima do normal
try {
  const s = localStorage.getItem('letra');
  if (s !== null) passo = Math.min(PASSOS.length - 1, Math.max(0, +s || 0));
} catch (e) { }
function aplicaLetra() {
  document.documentElement.style.setProperty('--u', PASSOS[passo]);
  $('#lmenos').disabled = passo === 0;
  $('#lmais').disabled = passo === PASSOS.length - 1;
  try { localStorage.setItem('letra', passo); } catch (e) { }
}
$('#lmais').onclick = () => { passo = Math.min(PASSOS.length - 1, passo + 1); aplicaLetra(); };
$('#lmenos').onclick = () => { passo = Math.max(0, passo - 1); aplicaLetra(); };
aplicaLetra();

/* ---------------- galeria ---------------- */
let filtro = 'todas', busca = '', ordem = 'quadro';
const GRUPOS = [...new Set(DADOS.map(p => p.grupo))];

$('#chips').innerHTML =
  '<button class="chip on" data-f="todas">todas as 30</button>' +
  GRUPOS.map(g => {
    const c = DADOS.find(p => p.grupo === g).cor;
    const n = DADOS.filter(p => p.grupo === g).length;
    return `<button class="chip" data-f="${g}" style="--c:${c}">${marca(g, c)}${CURTO[g]} (${n})</button>`;
  }).join('');

$$('.chip').forEach(b => b.onclick = () => {
  filtro = b.dataset.f;
  $$('.chip').forEach(o => {
    o.classList.toggle('on', o === b);
    o.style.background = o === b && o.dataset.f !== 'todas' ? o.style.getPropertyValue('--c') : '';
  });
  if (b.dataset.f === 'todas') b.style.background = 'var(--tinta)';
  pinta();
});
$('#busca').oninput = e => { busca = sem(e.target.value.trim()); pinta(); };
$('#ordem').onchange = e => { ordem = e.target.value; pinta(); };

let lista = [];
function pinta() {
  lista = DADOS.map((p, i) => ({ ...p, i }));
  if (filtro !== 'todas') lista = lista.filter(p => p.grupo === filtro);
  if (busca) lista = lista.filter(p => sem(p.nome).includes(busca));
  if (ordem === 'dureza') lista.sort((a, b) => a.lo - b.lo || a.hi - b.hi || a.i - b.i);
  if (ordem === 'az') lista.sort((a, b) => sem(a.nome).localeCompare(sem(b.nome)));

  $('#conta').textContent = lista.length === DADOS.length
    ? 'Clique numa pedra para ver as curiosidades dela.'
    : lista.length + (lista.length === 1 ? ' pedra encontrada.' : ' pedras encontradas.');

  $('#grid').innerHTML = lista.length ? lista.map(p => `
    <button class="pd" style="--c:${p.cor}" data-n="${p.i}">
      ${foto(p, 'pfoto')}
      <span class="pn">${p.nome}</span>
      <span class="pg2">${marca(p.grupo, p.cor)}dureza ${p.dlab}</span>
    </button>`).join('')
    : '<p class="vazio">Nenhuma pedra com esse nome.<br>Tente outra palavra.</p>';

  $$('.pd').forEach(b => b.onclick = () => abrir(+b.dataset.n));
}

/* ---------------- detalhe ---------------- */
function escala(lo, hi, cor) {
  let o = '';
  for (let i = 1; i <= 10; i++)
    o += i >= lo && i <= hi ? `<i class="cel on" style="background:${cor}"></i>`
      : i < lo ? `<i class="cel mid" style="background:${cor}"></i>`
        : '<i class="cel"></i>';
  return o;
}
const losango = c => `<svg viewBox="0 0 16 16" class="bu"><polygon points="8,1 15,8 8,15 1,8" fill="${c}" stroke="#241F1A" stroke-width="2"/></svg>`;

let atual = 0;
function abrir(i) {
  atual = i;
  const p = DADOS[i];
  $('#det').innerHTML = `
    <div class="det-top">
      <span class="badge" style="background:${p.cor}">${marca(p.grupo, '#fff')}${p.grupo.toUpperCase()}</span>
      <button class="fechar" data-fechar aria-label="Fechar">&times;</button>
    </div>
    <h2>${p.nome}</h2>
    <div class="det-body">
      <div>
        ${foto(p, 'dfoto')}
        <div class="credito">${p.svg}<span>${p.autor ? 'Foto de ' + p.autor + (p.licenca ? ' &middot; ' + p.licenca : '') + ' &middot; Wikimedia Commons' : ''}</span></div>
      </div>
      <div>
        <div class="hard">
          <div class="hrow"><span class="hlab">DUREZA</span><span class="hval" style="color:${p.cor}">${p.dlab}</span></div>
          <div class="scale">${escala(p.lo, p.hi, p.cor)}</div>
          <div class="ends"><span>1 &middot; mole como talco</span><span>10 &middot; duro como diamante</span></div>
        </div>
        <ul class="curio">${p.cur.map(t => `<li>${losango(p.cor)}<span>${t}</span></li>`).join('')}</ul>
      </div>
    </div>
    <div class="nav2">
      <button class="nv" data-p="-1">&larr; ${DADOS[(i + DADOS.length - 1) % DADOS.length].nome}</button>
      <button class="nv" data-p="1">${DADOS[(i + 1) % DADOS.length].nome} &rarr;</button>
    </div>`;
  $('#ov').hidden = false;
  document.body.style.overflow = 'hidden';
  $$('[data-fechar]').forEach(b => b.onclick = fechar);
  $$('[data-p]').forEach(b => b.onclick = () => abrir((atual + +b.dataset.p + DADOS.length) % DADOS.length));
  $('.fechar').focus();
}
function fechar() { $('#ov').hidden = true; document.body.style.overflow = ''; }
$('.ov-bg').onclick = fechar;
document.onkeydown = e => {
  if ($('#ov').hidden) return;
  if (e.key === 'Escape') fechar();
  if (e.key === 'ArrowRight') abrir((atual + 1) % DADOS.length);
  if (e.key === 'ArrowLeft') abrir((atual + DADOS.length - 1) % DADOS.length);
};

/* atalhos: familias e nomes citados nos textos */
$$('.fam').forEach(b => b.onclick = () => {
  irPara('pedras');
  $$('.chip').find(c => c.dataset.f === b.dataset.g).click();
});
const porNome = n => DADOS.findIndex(p => sem(p.nome) === sem(n));
$$('.mcrow').forEach(el => {
  const i = porNome(el.dataset.pedra);
  if (i >= 0) el.onclick = () => abrir(i);
});
$$('.tag, .f7, .pf').forEach(el => {
  const i = porNome(el.textContent.trim());
  if (i >= 0) el.onclick = () => abrir(i);
  else el.style.cursor = 'default';
});

/* ---------------- jogos ---------------- */
const TOTAL = 10;
let q = 0, acertos = 0, perguntas = [], jogo = 0;
const baralha = a => a.map(v => [Math.random(), v]).sort((x, y) => x[0] - y[0]).map(v => v[1]);
const sorteia = (a, n) => baralha(a).slice(0, n);
const prim = n => sem(n).split(' ')[0];
/* As palavras que identificam a pedra. As curtas ("mel", "com", "de") ficam
   de fora: aparecem em qualquer texto e nao entregam nada. */
const palavrasDoNome = n => sem(n).split(/[^a-z0-9]+/).filter(p => p.length >= 4);
const FRASE = {
  'Mineral': 'um mineral', 'Rocha magmática': 'uma rocha magmática',
  'Rocha sedimentar': 'uma rocha sedimentar', 'Rocha metamórfica': 'uma rocha metamórfica'
};
const achaPedra = nome => DADOS.find(p => sem(p.nome) === sem(nome));

/* pedras que sao o mesmo mineral: nunca servem de alternativa errada uma da outra */
const FAMILIAS = [
  ['Quartzo incolor', 'Ametista', 'Quartzo rosa', 'Prásio', 'Ágata', 'Jaspe amarelo', 'Jaspe zebra'],
  ['Calcita mel', 'Calcita laranja', 'Calcário', 'Mármore'],
  ['Talco', 'Esteatito'],
  ['Dolomito', 'Dolomito com hematita', 'Hematita']
];
const parente = (a, b) => a === b || prim(a.nome) === prim(b.nome) ||
  FAMILIAS.some(f => f.includes(a.nome) && f.includes(b.nome));
const outrasQue = p => DADOS.filter(o => !parente(o, p));
/* curiosidades verdadeiras para mais de uma pedra do quadro */
const CUR_VAGAS = ['ferve quando leva vinagre', 'sensacao de sabonete molhado',
  'esculpir com uma faca'];

/* --- jogo 1: as pedras do quadro --- */
function jogoPedras() {
  const tipos = baralha([...Array(TOTAL)].map((_, i) => i % 3));
  return tipos.map(t => {
    if (t === 0) {
      let a, b, g = 0;
      do { [a, b] = sorteia(DADOS, 2); } while (!(a.lo > b.hi || b.lo > a.hi) && ++g < 80);
      if (!(a.lo > b.hi || b.lo > a.hi)) { a = achaPedra('Talco'); b = achaPedra('Quartzo incolor'); }
      const dura = a.hi > b.hi ? a : b, mole = dura === a ? b : a;
      return {
        tipo: 'dureza', texto: 'Qual destas duas é a mais dura?',
        opts: baralha([a, b]).map(p => ({ rot: p.nome, img: foto(p, 'qopt'), ok: p === dura })),
        dica: `${dura.nome} tem dureza ${dura.dlab} e ${mole.nome.toLowerCase()} tem ${mole.dlab}. Quanto maior o número, mais difícil é riscar a pedra.`
      };
    }
    if (t === 1) {
      const p = sorteia(DADOS, 1)[0];
      return {
        tipo: 'familia', arte: foto(p, 'qfoto2'), texto: `De que família é esta pedra?<br><span class="qn">${p.nome}</span>`,
        opts: baralha(GRUPOS).map(g => ({ rot: CURTO[g], ok: g === p.grupo })),
        dica: p.cur[0]
      };
    }
    const p = sorteia(DADOS, 1)[0];
    const iguais = DADOS.filter(o => o.grupo === p.grupo && o !== p);
    const outros = sorteia(iguais.length >= 3 ? iguais : DADOS.filter(o => o !== p), 3);
    return {
      tipo: 'nome', arte: foto(p, 'qfoto2'), texto: 'Que pedra é esta?',
      opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, ok: o === p })),
      dica: p.cur[0]
    };
  });
}

/* --- jogo 2: curiosidades, familias e dureza --- */
function jogoMais() {
  /* A dica so serve se nao disser o nome da pedra. Antes olhavamos so a
     primeira palavra, entao "o rosa vai clareando" passava e entregava o
     Quartzo rosa. Agora nenhuma palavra do nome pode aparecer. */
  const escondida = p => p.cur.filter(c =>
    !palavrasDoNome(p.nome).some(w => sem(c).includes(w)) &&
    !CUR_VAGAS.some(v => sem(c).includes(v)));
  const tipos = baralha([...Array(TOTAL)].map((_, i) => i % 3));
  return tipos.map(t => {
    if (t === 0) {
      const cand = DADOS.filter(p => escondida(p).length);
      const p = sorteia(cand, 1)[0];
      const c = sorteia(escondida(p), 1)[0];
      const outros = sorteia(outrasQue(p), 3);
      return {
        tipo: 'cur', texto: `De que pedra é esta curiosidade?<br><span class="qn">${c}</span>`,
        opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, ok: o === p })),
        dica: p.cur.find(x => x !== c) || `É a ${p.nome.toLowerCase()}.`
      };
    }
    if (t === 1) {
      const g = sorteia(GRUPOS, 1)[0];
      const p = sorteia(DADOS.filter(d => d.grupo === g), 1)[0];
      const outros = sorteia(DADOS.filter(d => d.grupo !== g), 3);
      return {
        tipo: 'grupo', texto: `Qual destas é ${FRASE[g]}?`,
        opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, img: foto(o, 'qopt'), ok: o === p })),
        dica: `${p.nome} é ${FRASE[g]}. ${p.cur[0]}`
      };
    }
    const p = sorteia(DADOS, 1)[0];
    const outras = sorteia([...new Set(DADOS.map(d => d.dlab))].filter(v => v !== p.dlab), 3);
    return {
      tipo: 'num', arte: foto(p, 'qfoto2'),
      texto: `Na escala de 1 a 10, qual é a dureza desta pedra?<br><span class="qn">${p.nome}</span>`,
      opts: baralha([p.dlab, ...outras]).map(v => ({ rot: v, ok: v === p.dlab })),
      dica: `${p.nome} tem dureza ${p.dlab}. O 1 é o talco, que você risca com a unha, e o 10 é o diamante.`
    };
  });
}

/* Quando o nome do bloco entrega a pedra, mostramos so o desenho.
   A comparacao e palavra por palavra, e nao pelo nome inteiro: "Calcita
   (calcite)" nao contem "Calcita mel", mas contem "calcita", e isso ja
   entrega. Palavras de ate 3 letras ("mel", "do", "de") nao contam. */
const entregaONome = (mc, pedra) =>
  palavrasDoNome(pedra).some(p => sem(mc).includes(p));

/* --- jogo 3: no Minecraft --- */
function jogoMine() {
  const pares = sorteia(MINE, 5).map(m => {
    const p = achaPedra(m.pedra);
    const outros = sorteia(outrasQue(p), 3);
    return {
      tipo: 'bloco', arte: `<div class="qbloco">${m.bloco}</div>`,
      texto: entregaONome(m.mc, p.nome)
        ? `Que pedra de verdade é este bloco do Minecraft?`
        : `No jogo isto é <b>${m.mc}</b>. Que pedra de verdade é essa?`,
      opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, img: foto(o, 'qopt'), ok: o === p })),
      dica: m.txt
    };
  });
  const fixas = sorteia(MCQ, TOTAL - pares.length).map(x => ({
    tipo: 'mc', texto: x.t,
    opts: baralha(x.o).map(o => ({ rot: o.rot, ok: o.ok })),
    dica: x.d
  }));
  return baralha([...pares, ...fixas]);
}

const JOGOS = [
  { nome: 'As pedras do quadro', sub: 'Dureza, família e nome das trinta pedras.', faz: jogoPedras },
  { nome: 'Curiosidades', sub: 'Dez perguntas novas, com as coisas estranhas de cada pedra.', faz: jogoMais },
  { nome: 'No Minecraft', sub: 'Os blocos do jogo e as pedras de verdade por trás deles.', faz: jogoMine }
];

function telaInicial() {
  $('#quiz').innerHTML = `
    <h2>Jogo das pedras</h2>
    <p class="sub">Três jogos, dez perguntas cada um. Sem tempo e sem pressa: dá para pensar à vontade e repetir quantas vezes quiser.</p>
    <div class="jgrid">${JOGOS.map((j, i) => `
      <button class="jcard" data-j="${i}">
        <span class="jnum">jogo ${i + 1}</span>
        <b>${j.nome}</b>
        <span class="jsub">${j.sub}</span>
      </button>`).join('')}</div>`;
  $$('.jcard').forEach(b => b.onclick = () => comeca(+b.dataset.j));
}

function comeca(i) {
  jogo = i; q = 0; acertos = 0; perguntas = JOGOS[i].faz(); mostra();
}

function mostra() {
  if (q >= TOTAL) return telaFinal();
  const p = perguntas[q];
  const duo = p.tipo === 'dureza' || p.opts.some(o => o.img);
  $('#quiz').innerHTML = `
    <div class="placar"><span>${JOGOS[jogo].nome} &middot; pergunta <b>${q + 1}</b> de ${TOTAL}</span><span>acertos <b>${acertos}</b></span></div>
    <div class="barra"><i style="width:${(q / TOTAL) * 100}%"></i></div>
    ${p.arte || ''}
    <p class="perg">${p.texto}</p>
    <div class="opts ${duo ? 'duo' : ''}" id="opts">
      ${p.opts.map((o, i) => `<button class="opt ${o.img ? 'foto' : ''}" data-o="${i}">${o.img || ''}<span>${o.rot}</span></button>`).join('')}
    </div>
    <div id="resp"></div>`;
  $$('.opt').forEach(b => b.onclick = () => responde(+b.dataset.o));
}

function responde(i) {
  const p = perguntas[q], certo = p.opts[i].ok;
  if (certo) acertos++;
  $$('.opt').forEach((b, j) => {
    b.disabled = true;
    if (p.opts[j].ok) b.classList.add('certo');
    else if (j === i) b.classList.add('errado');
  });
  const nomeCerto = p.opts.find(o => o.ok).rot;
  $('#resp').innerHTML = `
    <div class="resp ${certo ? 'ok' : 'no'}">
      <b>${certo ? 'Acertou!' : 'Era ' + nomeCerto + '.'}</b>${p.dica}
    </div>
    <button class="cta" id="prox" style="margin-top:18px">${q === TOTAL - 1 ? 'Ver o resultado' : 'Próxima'}</button>`;
  $('#prox').onclick = () => { q++; mostra(); };
  $('#prox').focus();
}

function telaFinal() {
  const msg = acertos === TOTAL ? 'Perfeito. Você acertou todas.'
    : acertos >= 7 ? 'Muito bom. Já dá para explicar essas pedras para alguém.'
      : acertos >= 4 ? 'Nada mal. Dá uma olhada nas fichas e tente de novo.'
        : 'Tudo bem, essas pedras são difíceis mesmo. Leia as fichas e volte aqui.';
  $('#quiz').innerHTML = `
    <h2>${acertos} de ${TOTAL}</h2>
    <p class="fim2">${msg}</p>
    <div class="barra"><i style="width:${(acertos / TOTAL) * 100}%"></i></div>
    <button class="cta" id="denovo">Jogar de novo</button>
    <button class="cta" id="voltar" style="margin-left:10px;background:var(--creme)">Escolher outro jogo</button>`;
  $('#denovo').onclick = () => comeca(jogo);
  $('#voltar').onclick = telaInicial;
}

pinta();
$('.chip').style.background = 'var(--tinta)';
telaInicial();
