const $ = (s, r) => (r || document).querySelector(s);
const $$ = (s, r) => [...(r || document).querySelectorAll(s)];
const sem = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
/* alt: o que o leitor de tela diz. Vazio quando o nome ja esta escrito ao lado. */
const foto = (p, cls, alt = 'Foto de ' + p.nome) =>
  p.foto ? `<img class="${cls}" src="${p.foto}" alt="${alt}">`
         : `<div class="${cls}">${p.svg}</div>`;
const porNome = n => DADOS.findIndex(p => sem(p.nome) === sem(n));
/* as formas vem do conteudo.py, para existirem num lugar so */
const FORMAS = /*@FORMAS@*/;
const marca = (g, c) =>
  `<svg viewBox="0 0 16 16" class="mk" aria-hidden="true" style="--c:${c}">${FORMAS[g]}</svg>`;

const CURTO = { 'Mineral': 'mineral', 'Rocha magmática': 'magmática', 'Rocha sedimentar': 'sedimentar', 'Rocha metamórfica': 'metamórfica' };

/* As fotos e os blocos vao uma vez so para a pagina, nas listas DADOS e MINE.
   No meio dos textos fica so o nome, e aqui cada um ganha a sua imagem. */
$$('img[data-foto]').forEach(im => { im.src = DADOS[porNome(im.dataset.foto)].foto; });
$$('[data-bloco]').forEach(el => { el.innerHTML = MINE[+el.dataset.bloco].bloco; });

/* ---------------- navegação ----------------
   Cada lugar do site tem um endereco: #pedras, #nascem/mag, #ficha/agata.
   Assim o botao de voltar do celular funciona, recarregar nao perde o lugar
   e da para mandar o link de uma pedra para alguem. */
const SECOES = $$('.mb').map(b => b.dataset.sec);
const apelido = n => sem(n).replace(/[^a-z0-9]+/g, '-');
let secao = '';

function vai(end, troca, estado) {
  try { history[troca ? 'replaceState' : 'pushState'](estado || null, '', '#' + end); } catch (e) { }
  mostraEndereco(end);
}
function mostraEndereco(end) {
  let [sec, sub] = end.split('/');
  if (sec === 'ficha') {
    const i = DADOS.findIndex(p => apelido(p.nome) === sub);
    if (i >= 0) {
      if (!secao) irPara('pedras');
      return mostraFicha(i);
    }
    sec = 'pedras';
  }
  escondeFicha();
  if (!SECOES.includes(sec)) sec = 'home';
  if (sec !== secao) irPara(sec);
  if (sec === 'nascem') aba(sub);
  titulo();
}
const enderecoAtual = () => {
  try { return decodeURIComponent(location.hash.slice(1)); } catch (e) { return ''; }
};
function titulo(nome) {
  const t = nome || (secao === 'home' ? '' : $$('.mb').find(b => b.dataset.sec === secao).textContent.trim());
  document.title = (t ? t + ' · ' : '') + 'Caçador de Pedras';
}
const proTopo = () => window.scrollTo({ top: 0, behavior: 'instant' });

function irPara(sec) {
  secao = sec;
  cala();
  fechaMenu();
  $$('.sec').forEach(s => s.classList.toggle('on', s.id === 's-' + sec));
  $$('.mb').forEach(b => {
    b.classList.toggle('on', b.dataset.sec === sec);
    if (b.dataset.sec === sec) {
      b.setAttribute('aria-current', 'page');
      /* no celular o menu e suspenso: escreve no botao onde voce esta */
      $('#mnavt').textContent = b.textContent.trim();
    } else b.removeAttribute('aria-current');
  });
  proTopo();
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
$$('.mb').forEach(b => b.onclick = () => { fechaMenu(); vai(b.dataset.sec); proTopo(); });
$$('[data-go]').forEach(b => b.onclick = () => vai(b.dataset.go));

function aba(k) {
  if (!$$('.sb').some(b => b.dataset.ab === k)) k = 'ciclo';
  $$('.sb').forEach(b => {
    b.classList.toggle('on', b.dataset.ab === k);
    b.setAttribute('aria-pressed', b.dataset.ab === k);
  });
  $$('.pane').forEach(p => p.classList.toggle('on', p.id === 'ab-' + k));
  cala();
}
$$('.sb').forEach(b => b.onclick = () => vai('nascem/' + b.dataset.ab));

/* o que nao e <button> mas se clica: funciona tambem pelo teclado */
function comoBotao(el, acao) {
  el.onclick = acao;
  if (el.tagName === 'BUTTON') return;
  el.setAttribute('role', 'button');
  el.setAttribute('tabindex', '0');
  el.addEventListener('keydown', e => {
    if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); acao(); }
  });
}

/* ---------------- a paisagem do ciclo ---------------- */
let passoCiclo = 0;
const NOME_ABA = { mag: 'magmáticas', sed: 'sedimentares', met: 'metamórficas' };
function mostraPasso(i, focar) {
  passoCiclo = (i + PASSOS.length) % PASSOS.length;
  const p = PASSOS[passoCiclo];
  $$('.pino').forEach((b, k) => {
    b.classList.toggle('on', k === passoCiclo);
    b.setAttribute('aria-pressed', k === passoCiclo);
  });
  $('#passo').innerHTML = `
    <div class="pt"><h3>${passoCiclo + 1}. ${p.t}</h3><p>${p.d}</p></div>
    <div class="pb">
      ${p.ir ? `<button class="nv" id="pver">Ver as ${NOME_ABA[p.ir]}</button>` : ''}
      <button class="cta" id="pprox">${passoCiclo === PASSOS.length - 1 ? 'Dar outra volta' : 'Próximo passo'}</button>
    </div>`;
  if (p.ir) $('#pver').onclick = () => { vai('nascem/' + p.ir); proTopo(); };
  $('#pprox').onclick = () => mostraPasso(passoCiclo + 1, true);
  if (focar) $('#pprox').focus({ preventScroll: true });
}
$$('.pino').forEach((b, k) => b.onclick = () => mostraPasso(k));
mostraPasso(0);

/* ---------------- o celular e a casa: a lista acende o desenho ---------------- */
$$('.desm').forEach(dev => {
  const bts = $$('.dv', dev), partes = $$('[data-parte]', dev);
  let preso = null;
  const acende = n => {
    dev.classList.toggle('foco', n !== null);
    partes.forEach(g => g.classList.toggle('on', g.dataset.parte === n));
    bts.forEach(b => b.classList.toggle('on', b.dataset.liga === n));
  };
  const prende = n => {
    preso = preso === n ? null : n;
    bts.forEach(b => b.setAttribute('aria-pressed', b.dataset.liga === preso));
    acende(preso);
  };
  bts.forEach(b => {
    b.onclick = () => prende(b.dataset.liga);
    b.onmouseenter = () => acende(b.dataset.liga);
    b.onmouseleave = () => acende(preso);
  });
  partes.forEach(g => { g.onclick = () => prende(g.dataset.parte); });
});

/* ---------------- ouvir em vez de ler ----------------
   Usa a voz do proprio aparelho, e cada celular falha de um jeito: por isso as
   frases vao uma de cada vez, com um relogio que percebe quando a voz nao comecou.
   Se nao der mesmo, um aviso diz o que fazer, em vez de um botao que nao faz nada. */
const voz = window.speechSynthesis;
const IPHONE = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Mac/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
const ANDROID = /Android/.test(navigator.userAgent);
const ESPERA = 4000;   // quanto a voz pode demorar para comecar
const vozes = () => { try { return voz.getVoices() || []; } catch (e) { return []; } };
/* o Android escreve pt_BR ou por_BRA; a voz que ja mora no aparelho vem antes da que pede internet */
const vozPt = () => {
  const pt = vozes().filter(v => /^(pt|por)\b|^(pt|por)[-_]/i.test(v.lang));
  const br = pt.filter(v => /[-_]BR/i.test(v.lang));
  const boas = br.length ? br : pt;
  return boas.find(v => v.localService) || boas[0];
};
if (voz) vozes();   // a primeira chamada so avisa o navegador para carregar

let falando = null, leitura = 0, relogio = 0, dica = false, calou = -1e9;
let fala = null;    // guardada aqui para o navegador nao jogar fora no meio da frase
function cala() {
  if (!falando) return;
  const b = falando; falando = null; fala = null; leitura++;
  clearTimeout(relogio);
  voz.cancel(); calou = performance.now();
  b.textContent = 'Ouvir'; b.setAttribute('aria-pressed', 'false');
}
let somevoz = 0;
function avisaVoz(txt) {
  const a = $('#avisovoz');
  a.textContent = txt; a.classList.add('on');
  clearTimeout(somevoz);
  somevoz = setTimeout(() => a.classList.remove('on'), 9000);
}
function ouvir(bt, frases) {
  const era = falando === bt;
  cala();
  if (era) return;
  if (!voz || !window.SpeechSynthesisUtterance)
    return avisaVoz(`Este navegador não consegue ler em voz alta. Abra o site no ${IPHONE ? 'Safari' : 'Chrome'}.`);
  if (vozes().length && !vozPt())
    return avisaVoz('Este aparelho não tem voz em português. Dá para baixar uma nas configurações dele, em "conversão de texto em voz".');
  falando = bt; bt.textContent = 'Parar'; bt.setAttribute('aria-pressed', 'true');
  /* pede para o som sair mesmo no modo silencioso, nos iPhones que deixam */
  try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch (e) { }
  const minha = ++leitura;
  const desiste = () => {
    if (minha !== leitura) return;
    cala();
    avisaVoz(`A voz do aparelho não respondeu. Tente de novo ou abra o site no ${IPHONE ? 'Safari' : 'Chrome'}.`);
  };
  /* na primeira tentativa o aparelho escolhe a voz; na segunda, vai a escolhida aqui */
  const diz = (n, tentativa) => {
    if (minha !== leitura) return;
    if (n >= frases.length) return cala();
    const u = fala = new SpeechSynthesisUtterance(frases[n]);
    let fim = false, comecou = false;
    const pediu = performance.now();
    const vale = () => minha === leitura && fala === u && !fim;
    const falhou = () => {
      if (!vale()) return;
      fim = true; clearTimeout(relogio);
      if (tentativa) return desiste();
      voz.cancel();
      setTimeout(() => diz(n, 1), 150);   // falar logo depois de cancelar se perde em alguns celulares
    };
    u.lang = 'pt-BR'; u.rate = .95;
    if (tentativa && vozPt()) { u.voice = vozPt(); u.lang = u.voice.lang.replace('_', '-'); }
    u.onstart = () => {
      if (!vale()) return;
      comecou = true;
      /* daqui em diante o relogio so protege contra o fim que nunca e avisado */
      clearTimeout(relogio);
      relogio = setTimeout(() => { if (vale()) { fim = true; voz.cancel(); setTimeout(() => diz(n + 1, tentativa), 150); } }, 8000 + frases[n].length * 160);
      if (n === 0 && !dica && (IPHONE || ANDROID)) {
        dica = true;
        avisaVoz(IPHONE ? 'Sem som? Tire o iPhone do modo silencioso e aumente o volume.' : 'Sem som? Aumente o volume de mídia do celular.');
      }
    };
    /* ha aparelhos que dizem "terminei" na hora, sem ter falado nada */
    u.onend = () => { if (!comecou && performance.now() - pediu < 300) return falhou(); if (vale()) { fim = true; clearTimeout(relogio); diz(n + 1, tentativa); } };
    u.onerror = falhou;
    clearTimeout(relogio);
    relogio = setTimeout(falhou, ESPERA);
    if (voz.paused) voz.resume();
    voz.speak(u);
  };
  /* a primeira frase precisa sair no proprio toque: o iPhone nao aceita depois.
     So espera um instante quando acabou de calar outra leitura. */
  if (voz.speaking || voz.pending) { voz.cancel(); calou = performance.now(); }
  if (performance.now() - calou < 200) setTimeout(() => diz(0, 0), 200); else diz(0, 0);
}
/* sair da pagina ou trocar de aplicativo cala a voz */
addEventListener('pagehide', cala);
document.addEventListener('visibilitychange', () => { if (document.hidden) cala(); });
$$('.pane:not(#ab-ciclo)').forEach(p => {
  const b = document.createElement('button');
  b.className = 'ouvir'; b.textContent = 'Ouvir'; b.setAttribute('aria-pressed', 'false');
  b.onclick = () => ouvir(b, $$('h2, .sub, .fphrase, .st span, .lead2, .li, .note, .dv', p).map(e => e.textContent.replace(/\s+/g, ' ')));
  p.prepend(b);
});

/* ---------------- tamanho da letra ---------------- */
const LETRAS = [1, 1.12, 1.26, 1.42, 1.6];
let passo = 1;   // ja abre um degrau acima do normal
try {
  const s = localStorage.getItem('letra');
  if (s !== null) passo = Math.min(LETRAS.length - 1, Math.max(0, +s || 0));
} catch (e) { }
function aplicaLetra() {
  document.documentElement.style.setProperty('--u', LETRAS[passo]);
  $('#lmenos').disabled = passo === 0;
  $('#lmais').disabled = passo === LETRAS.length - 1;
  try { localStorage.setItem('letra', passo); } catch (e) { }
}
$('#lmais').onclick = () => { passo = Math.min(LETRAS.length - 1, passo + 1); aplicaLetra(); };
$('#lmenos').onclick = () => { passo = Math.max(0, passo - 1); aplicaLetra(); };
aplicaLetra();

/* ---------------- o quadro da primeira tela ----------------
   Cada ficha aberta conta como pedra conhecida, e isso fica no aparelho. */
let vistas = [];
try { vistas = (JSON.parse(localStorage.getItem('vistas')) || []).filter(n => porNome(n) >= 0); } catch (e) { }
const jaViu = p => vistas.includes(p.nome);

$('#quadro').innerHTML = DADOS.map((p, i) =>
  `<button class="slot" data-n="${i}" aria-label="${p.nome}">${foto(p, '', '')}</button>`).join('');
$$('.slot').forEach(b => {
  const n = +b.dataset.n;
  b.onclick = () => abrir(n);
  b.onmouseenter = b.onfocus = () => { $('#qnome').textContent = DADOS[n].nome; };
});
$('#quadro').onmouseleave = legendaQuadro;
function legendaQuadro() { $('#qnome').textContent = 'As 30 pedras, na ordem do quadro'; }
legendaQuadro();

function pintaVistas() {
  $$('.slot').forEach(b => {
    const p = DADOS[+b.dataset.n];
    b.classList.toggle('vista', jaViu(p));
    b.setAttribute('aria-label', p.nome + (jaViu(p) ? ', já vista' : ''));
  });
  $$('.pd').forEach(b => b.classList.toggle('vista', jaViu(DADOS[+b.dataset.n])));
  const n = vistas.length, tot = DADOS.length;
  $('#progresso').innerHTML = `
    <span>${n === 0 ? 'Você ainda não abriu nenhuma pedra.'
      : n === tot ? 'Você já conhece o quadro inteiro.'
        : `Você já conhece <b>${n}</b> de ${tot} pedras.`}</span>
    <i class="pbarra"><i style="width:${n / tot * 100}%"></i></i>`;
}
function marcaVista(p) {
  if (!jaViu(p)) {
    vistas.push(p.nome);
    try { localStorage.setItem('vistas', JSON.stringify(vistas)); } catch (e) { }
  }
  pintaVistas();
}
/* a surpresa e sempre uma pedra que voce ainda nao abriu, enquanto houver */
$('#surpresa').onclick = () => {
  const novas = TODAS.filter(i => !jaViu(DADOS[i])), de = novas.length ? novas : TODAS;
  abrir(de[Math.floor(Math.random() * de.length)]);
};

/* ---------------- galeria ---------------- */
let filtro = 'todas', busca = '', ordem = 'quadro';
const GRUPOS = [...new Set(DADOS.map(p => p.grupo))];

$('#chips').innerHTML =
  '<button class="chip on" data-f="todas" aria-pressed="true">todas as 30</button>' +
  GRUPOS.map(g => {
    const c = DADOS.find(p => p.grupo === g).cor;
    const n = DADOS.filter(p => p.grupo === g).length;
    return `<button class="chip" data-f="${g}" aria-pressed="false" style="--c:${c}">${marca(g, c)}${CURTO[g]} (${n})</button>`;
  }).join('');

$$('.chip').forEach(b => b.onclick = () => {
  filtro = b.dataset.f;
  $$('.chip').forEach(o => {
    o.classList.toggle('on', o === b);
    o.setAttribute('aria-pressed', o === b);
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
      ${foto(p, 'pfoto', '')}
      <span class="pn">${p.nome}</span>
      <span class="pg2">${marca(p.grupo, p.cor)}dureza ${p.dlab}</span>
    </button>`).join('')
    : '<p class="vazio">Nenhuma pedra com esse nome.<br>Tente outra palavra.</p>';

  $$('.pd').forEach(b => b.onclick = () => abrir(+b.dataset.n, lista.map(p => p.i)));
  pintaVistas();
}

/* ---------------- detalhe ---------------- */
function escala(lo, hi, cor) {
  let o = '';
  for (let i = 1; i <= 10; i++)
    o += `<i class="cel ${i >= lo && i <= hi ? 'on' : i < lo ? 'mid' : ''}"${i <= hi ? ` style="background:${cor}"` : ''}></i>`;
  return o;
}
/* a dureza dita com coisas que todo mundo conhece */
const naPratica = p =>
  p.hi <= 2 ? 'A sua unha risca esta pedra.'
    : p.dlab === '2,5' ? 'Tem quase a mesma dureza da sua unha.'
    : p.hi <= 3 ? 'Mais dura que a unha, mas uma moeda de cobre já risca.'
      : p.lo >= 6 ? 'Ela risca o vidro.'
        : p.lo >= 5 ? 'Tem quase a mesma dureza do vidro.'
          : p.hi >= 7 ? 'De um lado risca o vidro, do outro não.'
            : 'O vidro é mais duro que ela.';
const losango = c => `<svg viewBox="0 0 16 16" class="bu"><polygon points="8,1 15,8 8,15 1,8" fill="${c}" stroke="#241F1A" stroke-width="2"/></svg>`;

let atual = 0;
/* As setas da ficha andam por aqui. Quando voce abre pela lista das pedras,
   sao so as que estao na tela, na ordem da tela. */
const TODAS = DADOS.map((_, i) => i);
let fila = TODAS, quemAbriu = null;
const vizinha = d => {
  const f = fila.includes(atual) ? fila : TODAS;
  return f[(f.indexOf(atual) + d + f.length) % f.length];
};
const endFicha = i => 'ficha/' + apelido(DADOS[i].nome);

function abrir(i, grupo) {
  fila = grupo && grupo.length > 1 ? grupo : TODAS;
  quemAbriu = document.activeElement;
  vai(endFicha(i), false, { daqui: true });
}
/* trocar de pedra nao cria outro passo no voltar: um toque so ja fecha a ficha */
function troca(d) { vai(endFicha(vizinha(d)), true, history.state); }

function mostraFicha(i) {
  const jaAberta = !$('#ov').hidden, lado = document.activeElement.dataset.p;
  atual = i;
  const p = DADOS[i];
  marcaVista(p);
  cala();
  const irmas = DADOS.filter(o => o !== p && MESMO_MINERAL.some(f => f.includes(o.nome) && f.includes(p.nome)));
  $('#det').innerHTML = `
    <div class="det-top" style="background:${p.cor}">
      <div><span class="badge">${marca(p.grupo, '#fff')}${p.grupo}</span><h2 id="detn">${p.nome}</h2></div>
      <button class="ouvir" aria-pressed="false">Ouvir</button>
      <button class="fechar" aria-label="Fechar">&times;</button>
    </div>
    <div class="det-body">
      <div>
        ${foto(p, 'dfoto')}
        <p class="credito">${p.autor ? 'Foto de ' + p.autor + (p.licenca ? ' &middot; ' + p.licenca : '') + ' &middot; Wikimedia Commons' : ''}</p>
        ${irmas.length ? `<div class="irmas"><h3>Tem o mesmo mineral</h3><div class="tags">${irmas.map(o =>
    `<button class="tag" data-i="${DADOS.indexOf(o)}">${o.nome}</button>`).join('')}</div></div>` : ''}
      </div>
      <div>
        <div class="hard">
          <div class="hrow"><span class="hlab">Dureza</span><span class="hval" style="color:${p.cor}">${p.dlab}</span><span class="hpr">${naPratica(p)}</span></div>
          <div class="scale" aria-hidden="true">${escala(p.lo, p.hi, p.cor)}</div>
          <div class="ends"><span>1 &middot; talco</span><span>10 &middot; diamante</span></div>
        </div>
        <ul class="curio">${p.cur.map(t => `<li>${losango(p.cor)}<span>${t}</span></li>`).join('')}</ul>
      </div>
    </div>
    <div class="nav2">
      <button class="nv" data-p="-1">&larr; ${DADOS[vizinha(-1)].nome}</button>
      <button class="nv" id="disputa">Pôr numa disputa</button>
      <button class="nv" data-p="1">${DADOS[vizinha(1)].nome} &rarr;</button>
    </div>`;
  $$('#det .tag').forEach(b => b.onclick = () => vai(endFicha(+b.dataset.i), true, history.state));
  $('#det .ouvir').onclick = e =>
    ouvir(e.currentTarget, [p.nome + '. ' + p.grupo + '.', 'Dureza ' + p.dlab + '. ' + naPratica(p), ...p.cur]);
  $('#disputa').onclick = () => { quemAbriu = null; disputa[0] = i; if (disputa[1] === i) disputa[1] = porNome(p.nome === 'Talco' ? 'Quartzo incolor' : 'Talco'); pintaDuelo(); vai('dureza', true); };
  $('#ov').hidden = false;
  document.body.style.overflow = 'hidden';
  /* o resto da pagina fica parado: o Tab nao escapa para tras da ficha */
  [$('.top'), $('main')].forEach(e => { e.inert = true; });
  $('.fechar').onclick = fechar;
  $$('.nv[data-p]').forEach(b => b.onclick = () => troca(+b.dataset.p));
  const alvo = jaAberta && lado ? $(`.nv[data-p="${lado}"]`) : $('.fechar');
  alvo.focus({ preventScroll: true });
  $('#det').scrollTop = 0;
  titulo(p.nome);
}
function escondeFicha() {
  if ($('#ov').hidden) return;
  $('#ov').hidden = true;
  cala();
  document.body.style.overflow = '';
  [$('.top'), $('main')].forEach(e => { e.inert = false; });
  if (quemAbriu && quemAbriu.isConnected) quemAbriu.focus({ preventScroll: true });
  quemAbriu = null;
}
function fechar() {
  if (history.state && history.state.daqui) history.back();
  else vai(secao, true);
}
$('.ov-bg').onclick = fechar;
document.addEventListener('keydown', e => {
  if ($('#ov').hidden) return;
  if (e.key === 'Escape') fechar();
  if (e.key === 'ArrowRight') troca(1);
  if (e.key === 'ArrowLeft') troca(-1);
});

/* atalhos: familias e nomes citados nos textos */
$$('.fam').forEach(b => b.onclick = () => {
  vai('pedras');
  $$('.chip').find(c => c.dataset.f === b.dataset.g).click();
});
$$('.mcrow').forEach(el => {
  const i = porNome(el.dataset.pedra);
  if (i >= 0) el.onclick = () => abrir(i);
});
$$('.tag, .f7, .pf').forEach(el => {
  const i = porNome(el.textContent.trim());
  if (i >= 0) comoBotao(el, () => abrir(i));
  else el.style.cursor = 'default';
});

/* ---------------- quem risca quem ---------------- */
let disputa = [porNome('Quartzo incolor'), porNome('Talco')];
const opcoes = DADOS.map((p, i) => [p.nome, i]).sort((a, b) => sem(a[0]).localeCompare(sem(b[0])));
['a', 'b'].forEach((l, k) => {
  $('#dl' + l).innerHTML = `
    <div class="dft"></div>
    <select aria-label="${k ? 'Segunda' : 'Primeira'} pedra">${opcoes.map(([n, i]) => `<option value="${i}">${n}</option>`).join('')}</select>
    <p class="ddz"></p>`;
  $('#dl' + l + ' select').onchange = e => { disputa[k] = +e.target.value; pintaDuelo(); };
});
const RISCO = '<svg class="risco" viewBox="0 0 100 100" aria-hidden="true"><path pathLength="1" d="M14,72 L38,52 L46,60 L88,24"/></svg>';
function pintaDuelo() {
  const [a, b] = disputa.map(i => DADOS[i]);
  let ganha = null, titulo, texto;
  if (a === b) { titulo = 'Mesma pedra'; texto = 'Escolha duas pedras diferentes.'; }
  else if (separadas(a, b)) {
    ganha = a.lo > b.hi ? a : b;
    const perde = ganha === a ? b : a;
    titulo = `${ganha.nome} ganha`;
    texto = `A dureza de ${ganha.nome} é ${ganha.dlab}, e a de ${perde.nome} é ${perde.dlab}. Esfregando as duas, só a segunda fica riscada.`;
  } else if (a.dlab === b.dlab) {
    titulo = 'Empate'; texto = `As duas têm dureza ${a.dlab}. Uma quase não consegue marcar a outra.`;
  } else {
    titulo = 'Depende do pedaço'; texto = `Uma tem dureza ${a.dlab} e a outra ${b.dlab}. São tão próximas que o resultado muda de um pedaço para outro.`;
  }
  [a, b].forEach((p, k) => {
    const el = $('#dl' + 'ab'[k]);
    el.className = 'dlado' + (ganha ? (p === ganha ? ' ganha' : ' perde') : '');
    $('.dft', el).innerHTML = foto(p, '') + (ganha && p !== ganha ? RISCO : '');
    $('select', el).value = disputa[k];
    $('.ddz', el).textContent = 'dureza ' + p.dlab;
  });
  $('#dres').innerHTML = `<h2>${titulo}</h2><p>${texto}</p>`;
}
$('#dsorte').onclick = () => { disputa = sorteia(TODAS, 2); pintaDuelo(); };

/* a regua: do diamante, em cima, ate o talco, embaixo */
const MOHS = { 7: 'quartzo', 6: 'ortoclásio', 5: 'apatita', 4: 'fluorita', 3: 'calcita', 2: 'gipsita', 1: 'talco' };
const MARCAS = { 6: ['5,5', 'vidro de janela'], 4: ['3,5', 'moeda de cobre'], 3: ['2,5', 'a sua unha'], 7: ['6,5', 'lima de aço'] };
$('#regua').innerHTML = `
  <div class="rl vazia"><span class="rn">8 a 10</span><div class="rc"><p>Topázio, coríndon e diamante. Nenhuma pedra do seu quadro chega aqui.</p></div></div>` +
  [7, 6, 5, 4, 3, 2, 1].map(n => {
    const ps = DADOS.map((p, i) => ({ ...p, i })).filter(p => p.lo === n || (p.dlab === '7' && n === 7));
    return `<div class="rl"><span class="rn d${n}">${n}<small>${MOHS[n]}</small></span>
      <div class="rc">${ps.length ? ps.map(p => `<button class="pf" data-n="${p.i}">${foto(p, '', '')}<span>${p.nome}${p.lo !== p.hi ? ` <em>${p.dlab}</em>` : ''}</span></button>`).join('')
        : '<p>Nenhuma do seu quadro.</p>'}</div></div>` +
      (MARCAS[n] ? `<div class="rm"><b>${MARCAS[n][0]}</b> ${MARCAS[n][1]}</div>` : '');
  }).join('');
$$('#regua .pf').forEach(b => b.onclick = () => abrir(+b.dataset.n));

/* ---------------- jogos ---------------- */
const TOTAL = 10;
let q = 0, acertos = 0, perguntas = [], jogo = 0, erradas = [];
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
const achaPedra = nome => DADOS[porNome(nome)];
/* Tira as pedras de um monte embaralhado, para a mesma nao cair duas vezes na
   partida. "serve" escolhe quais valem; se acabarem no monte, repete uma. */
function monte() {
  const m = baralha(DADOS);
  return (serve = () => true) => {
    const i = m.findIndex(serve);
    return i >= 0 ? m.splice(i, 1)[0] : sorteia(DADOS.filter(serve), 1)[0];
  };
}
/* durezas que nao se encostam: "6" e "6 a 7" se confundem, "3" e "7" nao */
const separadas = (a, b) => a.lo > b.hi || b.lo > a.hi;

/* pedras que sao o mesmo mineral: nunca servem de alternativa errada uma da outra */
const FAMILIAS = [
  ['Quartzo incolor', 'Ametista', 'Quartzo rosa', 'Prásio', 'Ágata', 'Jaspe amarelo', 'Jaspe zebra'],
  ['Calcita mel', 'Calcita laranja', 'Calcário', 'Mármore'],
  ['Talco', 'Esteatito'],
  ['Dolomito', 'Dolomito com hematita', 'Hematita']
];
/* o que a ficha mostra. E outra lista porque a de cima e so para o jogo: la o
   dolomito e a hematita andam juntos para nao confundir, mas nao sao parentes. */
const MESMO_MINERAL = [
  [...FAMILIAS[0], 'Quartzito'], FAMILIAS[1], FAMILIAS[2],
  ['Dolomito', 'Dolomito com hematita'], ['Hematita', 'Dolomito com hematita']
];
const parente = (a, b) => a === b || prim(a.nome) === prim(b.nome) ||
  FAMILIAS.some(f => f.includes(a.nome) && f.includes(b.nome));
const outrasQue = p => DADOS.filter(o => !parente(o, p));
/* curiosidades verdadeiras para mais de uma pedra do quadro */
const CUR_VAGAS = ['ferve quando leva vinagre', 'sensacao de sabonete molhado',
  'esculpir com uma faca', 'riscar um vidro', 'risca vidro', 'ponta de um prego',
  'polimento muito liso', 'completamente opaco', 'bem perto de derreter',
  'escorregadia ao toque', 'vira piso, bancada'];

/* A dica so serve se nao disser o nome da pedra. Antes olhavamos so a
   primeira palavra, entao "o rosa vai clareando" passava e entregava o
   Quartzo rosa. Agora nenhuma palavra do nome pode aparecer. */
/* e a que comeca falando de uma frase anterior, sozinha, nao faz sentido */
const SOLTA = /^(isso|ess[ea]s?|por causa disso|foi por causa dess|mesmo depois disso|ao mesmo tempo)/;
const escondida = p => p.cur.filter(c => !SOLTA.test(sem(c)) &&
  !palavrasDoNome(p.nome).some(w => sem(c).includes(w)) &&
  !CUR_VAGAS.some(v => sem(c).includes(v)));

/* --- jogo 1: as pedras do quadro --- */
function jogoPedras() {
  const tipos = baralha([...Array(TOTAL)].map((_, i) => i % 3)), tira = monte();
  return tipos.map(t => {
    if (t === 0) {
      const a = tira(), b = tira(o => separadas(a, o));
      const dura = a.hi > b.hi ? a : b, mole = dura === a ? b : a;
      return {
        tipo: 'dureza', pedra: dura, texto: 'Qual destas duas é a mais dura?',
        opts: baralha([a, b]).map(p => ({ rot: p.nome, img: foto(p, 'qopt', ''), ok: p === dura })),
        dica: `${dura.nome} tem dureza ${dura.dlab} e ${mole.nome.toLowerCase()} tem ${mole.dlab}. Quanto maior o número, mais difícil é riscar a pedra.`
      };
    }
    if (t === 1) {
      const p = tira();
      return {
        tipo: 'familia', pedra: p, arte: foto(p, 'qfoto2'), texto: `De que família é esta pedra?<br><span class="qn">${p.nome}</span>`,
        opts: baralha(GRUPOS).map(g => ({ rot: CURTO[g], ok: g === p.grupo })),
        dica: p.cur[0]
      };
    }
    const p = tira();
    const iguais = DADOS.filter(o => o.grupo === p.grupo && o !== p);
    const outros = sorteia(iguais.length >= 3 ? iguais : DADOS.filter(o => o !== p), 3);
    return {
      tipo: 'nome', pedra: p, arte: foto(p, 'qfoto2', 'Foto da pedra da pergunta'), texto: 'Que pedra é esta?',
      opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, ok: o === p })),
      dica: p.cur[0]
    };
  });
}

/* --- jogo 2: curiosidades, familias e dureza --- */
function jogoMais() {
  const tipos = baralha([...Array(TOTAL)].map((_, i) => i % 3)), tira = monte();
  const vez = baralha(GRUPOS);   // cada pergunta de familia usa uma familia diferente
  return tipos.map(t => {
    if (t === 0) {
      const p = tira(o => escondida(o).length);
      const c = sorteia(escondida(p), 1)[0];
      const outros = sorteia(outrasQue(p), 3);
      return {
        tipo: 'cur', pedra: p, texto: `De que pedra é esta curiosidade?<br><span class="qn">${c}</span>`,
        opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, ok: o === p })),
        dica: p.cur.find(x => x !== c) || `É a ${p.nome.toLowerCase()}.`
      };
    }
    if (t === 1) {
      const g = vez.pop();
      const p = tira(d => d.grupo === g);
      const outros = sorteia(DADOS.filter(d => d.grupo !== g), 3);
      return {
        tipo: 'grupo', pedra: p, texto: `Qual destas é ${FRASE[g]}?`,
        opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, img: foto(o, 'qopt', ''), ok: o === p })),
        dica: `${p.nome} é ${FRASE[g]}. ${p.cur[0]}`
      };
    }
    const p = tira();
    const outras = sorteia([...new Set(DADOS.filter(d => separadas(d, p)).map(d => d.dlab))], 3);
    return {
      tipo: 'num', pedra: p, arte: foto(p, 'qfoto2'),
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
      tipo: 'bloco', pedra: p, arte: `<div class="qbloco">${m.bloco}</div>`,
      texto: entregaONome(m.mc, p.nome)
        ? `Que pedra de verdade é este bloco do Minecraft?`
        : `No jogo isto é <b>${m.mc}</b>. Que pedra de verdade é essa?`,
      opts: baralha([p, ...outros]).map(o => ({ rot: o.nome, img: foto(o, 'qopt', ''), ok: o === p })),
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

/* --- jogo 4: detetive ---
   Cinco pedras escondidas. A primeira pista vale 3 pontos, a segunda 2, a
   terceira 1: arriscar cedo rende mais. */
let casos = [], caso = 0, pontos = 0, pistas = 1;
function jogoDetetive() {
  const tira = monte();
  casos = [...Array(5)].map(() => {
    const p = tira(o => escondida(o).length >= 1);
    const [x, y] = sorteia(escondida(p), 2);
    const familia = `É ${FRASE[p.grupo]}`, dureza = `dureza é ${p.dlab}. ${naPratica(p)}`;
    return {
      pedra: p, opts: baralha([p, ...sorteia(outrasQue(p), 5)]),
      /* com uma curiosidade so, a familia e a dureza viram duas pistas */
      pistas: y ? [`${familia}, e a ${dureza}`, x, y] : [familia + '.', 'A ' + dureza, x]
    };
  });
  caso = 0; pontos = 0; pistas = 1; erradas = [];
  mostraCaso();
}
function mostraCaso() {
  const c = casos[caso], vale = 4 - pistas;
  $('#quiz').innerHTML = `
    <div class="placar"><span>Detetive &middot; pedra <b>${caso + 1}</b> de ${casos.length}</span><span>pontos <b>${pontos}</b></span></div>
    <div class="barra"><i style="width:${caso / casos.length * 100}%"></i></div>
    <p class="perg" id="perg" tabindex="-1">Que pedra é esta?</p>
    <ol class="pistas">${c.pistas.slice(0, pistas).map(t => `<li>${t}</li>`).join('')}</ol>
    ${pistas < 3 ? `<button class="nv" id="mais">Quero mais uma pista (acertar passa a valer ${vale - 1})</button>` : ''}
    <div class="opts seis">${c.opts.map((o, i) => `<button class="opt foto" data-o="${i}">${foto(o, 'qopt', '')}<span>${o.nome}</span></button>`).join('')}</div>
    <div id="resp" role="status"></div>
    <button class="sair" id="sair">Sair deste jogo</button>`;
  $('#sair').onclick = () => { telaInicial(); proTopo(); };
  if ($('#mais')) $('#mais').onclick = () => { pistas++; mostraCaso(); };
  $('#perg').focus({ preventScroll: true });
  proTopo();
  $$('.opt').forEach(b => b.onclick = () => {
    const certo = c.opts[+b.dataset.o] === c.pedra;
    if (certo) pontos += vale; else erradas.push(c.pedra);
    $$('.opt').forEach((o, j) => {
      o.disabled = true;
      if (c.opts[j] === c.pedra) o.classList.add('certo'); else if (o === b) o.classList.add('errado');
    });
    if ($('#mais')) $('#mais').remove();
    $('#resp').innerHTML = `
      <div class="resp ${certo ? 'ok' : 'no'}">${foto(c.pedra, 'rfoto', '')}<b>${certo ? `Acertou! Mais ${vale} ${vale === 1 ? 'ponto' : 'pontos'}.` : 'Era ' + c.pedra.nome + '.'}</b>${c.pistas[2]}</div>
      <button class="cta" id="prox" style="margin-top:18px">${caso === casos.length - 1 ? 'Ver o resultado' : 'Próxima pedra'}</button>`;
    $('#prox').onclick = () => { caso++; pistas = 1; caso < casos.length ? mostraCaso() : telaFinal(pontos, 15); };
    mostraResposta();
  });
}

const capa = (...n) => n.map(x => foto(achaPedra(x), '', '')).join('');
const JOGOS = [
  { nome: 'As pedras do quadro', sub: 'Dez perguntas de dureza, família e nome.', max: 10, faz: jogoPedras, capa: () => capa('Ametista', 'Granito', 'Prásio') },
  { nome: 'Curiosidades', sub: 'Dez perguntas com as coisas estranhas de cada pedra.', max: 10, faz: jogoMais, capa: () => capa('Obsidiana', 'Cianita', 'Mica') },
  { nome: 'No Minecraft', sub: 'Os blocos do jogo e as pedras de verdade por trás deles.', max: 10, faz: jogoMine, capa: () => [0, 5, 7].map(i => MINE[i].bloco).join('') },
  { nome: 'Detetive', sub: 'Cinco pedras escondidas. Quanto menos pistas, mais pontos.', max: 15, joga: jogoDetetive, capa: () => '<span class="lupa">?</span>' + capa('Hematita', 'Selenita') }
];

/* o melhor resultado de cada jogo fica guardado no aparelho */
let recordes = {};
try { recordes = JSON.parse(localStorage.getItem('recordes')) || {}; } catch (e) { }

function telaInicial() {
  $('#quiz').className = 'quiz solto';
  $('#quiz').innerHTML = `
    <div class="jgrid">${JOGOS.map((j, i) => `
      <button class="jcard" data-j="${i}">
        <span class="jcapa j${i}">${j.capa()}</span>
        <span class="jt"><b>${j.nome}</b><span class="jsub">${j.sub}</span>
        ${recordes[i] ? `<span class="jrec">Seu melhor: ${recordes[i]} de ${j.max}</span>` : ''}</span>
      </button>`).join('')}</div>`;
  $$('.jcard').forEach(b => b.onclick = () => comeca(+b.dataset.j));
}

function comeca(i) {
  jogo = i;
  $('#quiz').className = 'quiz';
  if (JOGOS[i].joga) return JOGOS[i].joga();
  q = 0; acertos = 0; erradas = []; perguntas = JOGOS[i].faz(); mostra();
}

function mostra() {
  if (q >= TOTAL) return telaFinal(acertos, TOTAL);
  const p = perguntas[q];
  const duo = p.tipo === 'dureza' || p.opts.some(o => o.img);
  $('#quiz').innerHTML = `
    <div class="placar"><span>${JOGOS[jogo].nome} &middot; pergunta <b>${q + 1}</b> de ${TOTAL}</span><span>acertos <b>${acertos}</b></span></div>
    <div class="barra"><i style="width:${(q / TOTAL) * 100}%"></i></div>
    ${p.arte || ''}
    <p class="perg" id="perg" tabindex="-1">${p.texto}</p>
    <div class="opts ${duo ? 'duo' : ''}" id="opts">
      ${p.opts.map((o, i) => `<button class="opt ${o.img ? 'foto' : ''}" data-o="${i}">${o.img || ''}<span>${o.rot}</span></button>`).join('')}
    </div>
    <div id="resp" role="status"></div>
    <button class="sair" id="sair">Sair deste jogo</button>`;
  $('#sair').onclick = () => { telaInicial(); proTopo(); };
  /* a pergunta nova comeca sempre do alto da tela */
  $('#perg').focus({ preventScroll: true });
  proTopo();
  $$('.opt').forEach(b => b.onclick = () => responde(+b.dataset.o));
}

function responde(i) {
  const p = perguntas[q], certo = p.opts[i].ok;
  if (certo) acertos++;
  else if (p.pedra && !erradas.includes(p.pedra)) erradas.push(p.pedra);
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
  mostraResposta();
}

/* rola so o necessario para a explicacao aparecer, sem esconder as opcoes a toa */
function mostraResposta() {
  const b = $('#prox');
  b.focus({ preventScroll: true });
  const falta = b.getBoundingClientRect().bottom + 24 - innerHeight;
  const sobra = $('#resp').getBoundingClientRect().top - $('.top').offsetHeight - 8;
  if (falta > 0) scrollBy(0, Math.min(falta, sobra));
}

function telaFinal(fez, max) {
  const recorde = fez > (recordes[jogo] || 0);
  if (recorde) {
    recordes[jogo] = fez;
    try { localStorage.setItem('recordes', JSON.stringify(recordes)); } catch (e) { }
  }
  const msg = fez === max ? 'Perfeito. Você acertou todas.'
    : fez >= max * .7 ? 'Muito bom. Já dá para explicar essas pedras para alguém.'
      : fez >= max * .4 ? 'Nada mal. Dá uma olhada nas fichas e tente de novo.'
        : 'Tudo bem, essas pedras são difíceis mesmo. Leia as fichas e volte aqui.';
  $('#quiz').innerHTML = `
    <h2 id="perg" tabindex="-1">${fez} de ${max}${JOGOS[jogo].joga ? ' pontos' : ''}</h2>
    <p class="fim2">${msg}${recorde ? '<br><b>É o seu melhor resultado neste jogo.</b>' : ''}</p>
    <div class="barra"><i style="width:${(fez / max) * 100}%"></i></div>
    ${erradas.length ? `<div class="rever"><p class="pfti">Vale rever estas pedras</p>
      <div class="pfrow">${erradas.map(p => `<button class="pf" data-n="${DADOS.indexOf(p)}">${foto(p, '', '')}<span>${p.nome}</span></button>`).join('')}</div></div>` : ''}
    <div class="fimb">
      <button class="cta" id="denovo">Jogar de novo</button>
      <button class="cta" id="voltar" style="background:var(--creme)">Escolher outro jogo</button>
    </div>`;
  $$('#quiz .pf').forEach(b => b.onclick = () => abrir(+b.dataset.n, erradas.map(p => DADOS.indexOf(p))));
  $('#perg').focus({ preventScroll: true });
  proTopo();
  $('#denovo').onclick = () => comeca(jogo);
  $('#voltar').onclick = () => { telaInicial(); proTopo(); };
}

pinta();
pintaDuelo();
$('.chip').style.background = 'var(--tinta)';
telaInicial();

window.addEventListener('popstate', () => mostraEndereco(enderecoAtual()));
mostraEndereco(enderecoAtual());
