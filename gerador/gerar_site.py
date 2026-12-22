# -*- coding: utf-8 -*-
"""Junta os textos, as fotos, os desenhos e as pecas da pagina no docs/index.html."""
import json, re, runpy, sys, io, os, unicodedata
from urllib.parse import quote

# Este arquivo mora em gerador/. Tudo que ele le ou escreve e procurado a
# partir da raiz do projeto, e nao da pasta de onde voce chamou o comando,
# entao ele funciona chamado de qualquer lugar.
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)

def caminho(*partes):
    return os.path.join(RAIZ, *partes)

sys.path.insert(0, AQUI or ".")

import cenas
import minecraft
G = runpy.run_path(os.path.join(AQUI, "conteudo.py"), run_name="conteudo")

art, P, NUM, CORES = G["art"], G["P"], G["NUM"], G["CORES"]
PEDRAS, MIN = G["PEDRAS"], G["MIN"]
FONTES = G["FONTES"]


def bloco(chave):
    return P[NUM[chave] - 1][1]


def semente(nome):
    return sum(ord(c) * (i + 3) for i, c in enumerate(nome)) % 9999


FOTOS = {}
if os.path.exists(os.path.join(AQUI, "fotos.json")):
    FOTOS = json.load(io.open(os.path.join(AQUI, "fotos.json"), encoding="utf-8"))

DADOS = []
for nome, grupo, (dlab, lo, hi), kind, c1, c2, cur in PEDRAS:
    f = FOTOS.get(nome, {})
    DADOS.append({
        "nome": nome, "grupo": grupo, "cor": CORES[grupo],
        "dlab": dlab, "lo": lo, "hi": hi,
        "svg": art(kind, c1, c2, seed=semente(nome)),
        "cur": cur,
        "foto": f.get("uri", ""), "autor": f.get("autor", ""), "licenca": f.get("licenca", ""),
    })


def confere():
    """Para aqui se o conteudo tiver um furo que so apareceria no meio do jogo."""
    erros = []
    nomes = [d["nome"] for d in DADOS]
    for d in DADOS:
        if not d["foto"]:
            erros.append("%s esta sem foto no fotos.json" % d["nome"])
        if len(d["cur"]) != 4:
            erros.append("%s tem %d curiosidades, e nao 4" % (d["nome"], len(d["cur"])))
    if len(set(nomes)) != len(nomes):
        erros.append("tem pedra com nome repetido")
    for nome_mc, pedra, _, _ in minecraft.PARES:
        if pedra not in nomes:
            erros.append("o bloco %s aponta para uma pedra que nao existe: %s" % (nome_mc, pedra))
    for x in minecraft.QUIZ:
        if sum(ok for _, ok in x["o"]) != 1:
            erros.append("esta pergunta precisa de exatamente uma resposta certa: " + x["t"])
    if erros:
        raise SystemExit("o site nao foi gerado:\n- " + "\n- ".join(erros))


confere()


def img(nome, classe=""):
    """A foto de uma pedra no meio do texto. As fotos vao uma vez so para a
    pagina, na lista DADOS; aqui fica so o nome, e o site.js poe a foto."""
    return '<img %sdata-foto="%s" alt="Foto de %s">' % (
        'class="%s" ' % classe if classe else "", nome, nome)


def sem_acento(t):
    return "".join(c for c in unicodedata.normalize("NFD", t)
                   if not unicodedata.combining(c)).lower()


TEXTO_FONTE = (
    '<details class="cred"><summary>De onde vêm as informações</summary>'
    '<p class="credp">O texto deste site foi escrito especialmente para ele, a partir de duas '
    'coisas. A primeira é o livreto que veio junto com o kit, <i>Estudando e Conhecendo os '
    'Minerais e as Rochas</i>: é dele que vem a lista das trinta pedras do quadro, com os nomes '
    'e a família de cada uma. A segunda é o conteúdo comum de mineralogia e geologia, que você '
    'encontra em qualquer livro didático da área: o ciclo das rochas, a escala de dureza de Mohs '
    '(de 1 a 10, criada por Friedrich Mohs em 1812) e a composição e a forma de cada mineral.</p>'
    '<p class="credp">Nada aqui foi copiado palavra por palavra: as explicações foram reescritas '
    'do zero, em frases curtas e diretas, para ficarem fáceis de ler. Se quiser conferir alguma '
    'informação ou ir mais fundo numa pedra, duas fontes públicas e confiáveis são o '
    '<a href="https://www.mindat.org" target="_blank" rel="noopener">Mindat</a>, que é o maior '
    'catálogo de minerais do mundo, e o site do '
    '<a href="https://www.sgb.gov.br" target="_blank" rel="noopener">Serviço Geológico do '
    'Brasil</a>.</p>'
    '<p class="credp">As texturas dos blocos do Minecraft são da Mojang e vieram da '
    '<a href="https://minecraft.wiki/w/Block" target="_blank" rel="noopener">Minecraft Wiki</a>. '
    'Este site não é um produto oficial do Minecraft, e não foi aprovado pela Mojang nem pela '
    'Microsoft.</p>'
    '<p class="credp">O site foi montado com o apoio do Claude, da Anthropic.</p></details>')


def creditos():
    linhas = []
    for nome, f in sorted(FOTOS.items(), key=lambda x: sem_acento(x[0])):
        if nome.startswith("@"):
            rot = "Foto de abertura (" + f.get("pedra", "") + ")"
        else:
            rot = nome
        if not f.get("pagina"):
            continue
        linhas.append(
            '<li><b>%s</b> &middot; %s &middot; %s &middot; '
            '<a href="%s" target="_blank" rel="noopener">Wikimedia Commons</a></li>'
            % (rot, f.get("autor") or "autor não indicado", f.get("licenca") or "licença livre",
               f.get("pagina")))
    if not linhas:
        return ""
    return ('<details class="cred"><summary>De onde vêm as fotos</summary>'
            '<p class="credp">Todas as fotos são de domínio público ou de licença livre, '
            'guardadas no Wikimedia Commons. Abaixo, o autor e a licença de cada uma.</p>'
            '<ul class="credl">%s</ul></details>' % "".join(linhas)) + TEXTO_FONTE


def desmontado(chave, desenho):
    """O celular e a casa: troca o desenho simples do conteudo.py pelo grande, e
    cada item da lista vira um botao que acende a sua parte no desenho."""
    h = re.sub(r'<svg .*?</svg>', lambda _: desenho, bloco(chave), count=1, flags=re.S)
    n = iter(range(99))
    h = re.sub(r'<div class="dv"><b>(.*?)</b><span>(.*?)</span></div>',
               lambda m: '<button class="dv" data-liga="%d" aria-pressed="false"><b>%s</b>'
                         '<span>%s</span></button>' % (next(n), m[1], m[2]), h, flags=re.S)
    return h.replace('class="dev"', 'class="dev desm"')


def quartzos():
    """Na aba do quartzo, a foto de cada pedra no lugar da bolinha de cor."""
    return re.sub(r'<div class="f7"><span class="sw"[^>]*></span>(.*?)</div>',
                  lambda m: '<button class="pf">%s<span>%s</span></button>' % (img(m[1]), m[1]),
                  bloco("mesma"))


ABAS = [("ciclo", "O ciclo", cenas.ciclo()),
        ("mag", "Magmática", bloco("mag")),
        ("sed", "Sedimentar", bloco("sed")),
        ("met", "Metamórfica", bloco("met")),
        ("mesma", "Quartzo", quartzos()),
        ("cel", "No celular", desmontado("cel", cenas.CELULAR)),
        ("casa", "Na casa", desmontado("casa", cenas.CASA)),
        ("solo", "O solo", bloco("solo"))]

GRUPO_ABA = {"mag": G["RMG"], "sed": G["RSD"], "met": G["RMT"]}


def intro_com_fotos():
    """No site, os quadrinhos de Mineral e Rocha mostram foto, nao desenho."""
    h = bloco("intro")
    escolhas = ["Calcita laranja", "Gnaisse"]
    for nome in escolhas:
        d = next((d for d in DADOS if d["nome"] == nome), None)
        if not d or not d["foto"]:
            continue
        i = h.find('<svg viewBox="0 0 120 92" class="mini"')
        if i < 0:
            break
        f = h.index("</svg>", i) + 6
        h = h[:i] + img(nome, "mini") + h[f:]
    return h


def foto_de(nome):
    """A foto real daquela pedra, para a guia do Minecraft."""
    d = next((d for d in DADOS if d["nome"] == nome), None)
    if d and d["foto"]:
        return img(nome)
    return d["svg"] if d else ""


def tira(nomes, titulo):
    """Uma tira de fotos clicaveis."""
    botoes = "".join('<button class="pf">%s<span>%s</span></button>' % (img(n), n) for n in nomes)
    return ('<div class="pfbox"><p class="pfti">%s</p><div class="pfrow">%s</div></div>'
            % (titulo, botoes))


EXTRA = {k: tira([d["nome"] for d in DADOS if d["grupo"] == grupo], "As suas pedras desta família")
         for k, grupo in GRUPO_ABA.items()}
EXTRA["casa"] = tira(["Granito", "Mármore", "Ardósia", "Quartzito", "Calcário", "Hematita",
                      "Selenita", "Microclínio", "Talco"], "Pedras do seu quadro que estão nesta casa")
ABAS = [(k, t, h + EXTRA.get(k, "")) for k, t, h in ABAS]

def botoes_aba(chaves):
    return "".join('<button class="sb" data-ab="%s">%s</button>' % (k, t)
                   for k, t, _ in ABAS if k in chaves)


subnav = ('<div class="sgrupo"><span class="srot">As rochas</span>%s</div>'
          '<div class="sgrupo"><span class="srot">No dia a dia</span>%s</div>'
          % (botoes_aba(("ciclo", "mag", "sed", "met")), botoes_aba(("mesma", "cel", "casa", "solo"))))
painel = "".join('<div class="pane" id="ab-%s">%s</div>' % (k, h) for k, _, h in ABAS)

PLURAL = {"Mineral": "minerais", "Rocha magmática": "magmáticas",
          "Rocha sedimentar": "sedimentares", "Rocha metamórfica": "metamórficas"}
CONTAS = {k: 0 for k in PLURAL}
for p in PEDRAS:
    CONTAS[p[1]] += 1

# as formas de cada familia vivem no conteudo.py, num lugar so
marca = G["marca"]
FORMAS_JS = {g: G["FORMAS"][g.replace("Rocha ", "").capitalize()
                            if g.startswith("Rocha ") else g] for g in CORES}

FRASES = {"Mineral": "Ingredientes puros da Terra.", "Rocha magmática": "Nascem do fogo.",
          "Rocha sedimentar": "Nascem de camadas.", "Rocha metamórfica": "Nascem de um aperto."}
CAPA_FAMILIA = {"Mineral": "Ametista", "Rocha magmática": "Obsidiana",
                "Rocha sedimentar": "Calcário", "Rocha metamórfica": "Gnaisse"}

atalhos = "".join(
    '<button class="fam" data-g="%s" style="--c:%s">%s<span class="famt"><b>%d %s</b>'
    '<span>%s</span></span>%s</button>'
    % (g, CORES[g], marca(g, "#fff"), n, PLURAL[g], FRASES[g],
       img(CAPA_FAMILIA[g]).replace(' alt="Foto de %s"' % CAPA_FAMILIA[g], ' alt=""'))
    for g, n in CONTAS.items())


def outros_ids(svg, fim):
    """O mesmo desenho duas vezes na pagina: a copia ganha ids proprios, senao
    ela usa as cores do original, que somem quando a aba dele esta fechada."""
    return re.sub(r'(id="|url\(#)([\w-]+)', lambda m: m[1] + m[2] + fim, svg)


CAMINHOS = "".join(
    '<button class="cam" data-go="%s"><span class="camd">%s</span><b>%s</b><span>%s</span></button>'
    % x for x in (
        ("nascem", outros_ids(G["I_MAGMA"], "2"), "Como nascem",
         "Siga uma pedra do vulcão até o fundo do mar."),
        ("dureza", img("Quartzo incolor").replace("Foto de Quartzo incolor", ""), "Quem risca quem?",
         "Ponha duas pedras para disputar."),
        ("mine", '<span data-bloco="0"></span>', "No Minecraft",
         "O que o jogo acertou e o que inventou."),
        ("jogo", outros_ids(G["LOGO_CAPA"], "2"), "Jogos",
         "Quatro jogos, sem tempo e sem pressa.")))

_fim = bloco("fim")
_i = _fim.index('<p class="end">')
FIM_LISTA = _fim[:_i].rstrip() + "</div>"
_j = _fim.index('<p class="fonte">') if '<p class="fonte">' in _fim else _fim.index('</div>', _i)
FIM_FRASE = _fim[_i:_j].strip()

CSS = io.open(caminho("site", "site.css"), encoding="utf-8").read()
JS = io.open(caminho("site", "site.js"), encoding="utf-8").read()
TPL = io.open(caminho("site", "site.tpl.html"), encoding="utf-8").read()

MINE, MCQ = minecraft.dados_js()

# o desenhinho que aparece na aba do navegador: a mesma pedra do topo
ICONE = "data:image/svg+xml," + quote(
    G["LOGO_TOPO"].replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1))

OUT = (TPL.replace("/*@FONTES@*/", FONTES)
          .replace("/*@CSS@*/", CSS)
          .replace("/*@MINE@*/", json.dumps(MINE, ensure_ascii=False))
          .replace("/*@MCQ@*/", json.dumps(MCQ, ensure_ascii=False))
          .replace("/*@ICONE@*/", ICONE)
          .replace("<!--@MINECRAFT@-->", minecraft.secao(foto_de))
          .replace("<!--@LOGO@-->", G["LOGO_TOPO"])
          .replace("<!--@HEROART@-->",
                   G["LOGO_CAPA"].replace('class="cv-art"', 'class="hero-art" aria-hidden="true"'))
          .replace("<!--@SUBNAV@-->", subnav)
          .replace("<!--@PAINEL@-->", painel)
          .replace("<!--@ATALHOS@-->", atalhos)
          .replace("<!--@INTRO@-->", intro_com_fotos())
          .replace("<!--@FIM@-->", FIM_LISTA)
          .replace("<!--@FRASE@-->", FIM_FRASE)
          .replace("<!--@CREDITOS@-->", creditos())
          .replace("<!--@CAMINHOS@-->", CAMINHOS)
          .replace("/*@PASSOS@*/", json.dumps(cenas.PASSOS, ensure_ascii=False))
          .replace("/*@FOTOFRASE@*/", FOTOS.get("@frase", {}).get("uri", ""))
          .replace("<!--@LEGENDA@-->", "Na foto: %s, uma das pedras do seu quadro"
                   % FOTOS.get("@frase", {}).get("pedra", "").lower())
          .replace("/*@DADOS@*/", json.dumps(DADOS, ensure_ascii=False))
          .replace("/*@JS@*/", JS)
          # depois do JS entrar, porque o marcador das formas vive dentro dele
          .replace("/*@FORMAS@*/", json.dumps(FORMAS_JS, ensure_ascii=False)))

sobrou = re.findall(r"(?:/\*|<!--)@[A-Z]+@", OUT)
if sobrou:
    raise SystemExit("sobrou marcador por preencher (%s): o site sairia quebrado."
                     % ", ".join(sorted(set(sobrou))))

io.open(caminho("docs", "index.html"), "w", encoding="utf-8").write(OUT)
print("site gerado:", len(OUT), "bytes,", len(DADOS), "pedras")
