# -*- coding: utf-8 -*-
"""Gera o site a partir do mesmo conteudo do livro."""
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

# o ciclo vira clicavel
ciclo = bloco("ciclo")
for alvo, marca in (("mag", '<rect x="268" y="24"'),
                    ("sed", '<rect x="268" y="210"'),
                    ("met", '<rect x="20" y="210"')):
    ciclo = ciclo.replace(marca, marca.replace("<rect", '<rect class="hot" data-ir="%s"' % alvo))

ABAS = [("ciclo", "O ciclo", ciclo),
        ("mag", "Magmática", bloco("mag")),
        ("sed", "Sedimentar", bloco("sed")),
        ("met", "Metamórfica", bloco("met")),
        ("mesma", "Quartzo", bloco("mesma")),
        ("cel", "No celular", bloco("cel")),
        ("casa", "Na casa", bloco("casa")),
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


def exemplos(chave):
    """Tira de fotos reais das pedras daquela familia, clicaveis."""
    grupo = GRUPO_ABA[chave]
    itens = [d for d in DADOS if d["grupo"] == grupo and d["foto"]][:6]
    if not itens:
        return ""
    botoes = "".join(
        '<button class="pf">%s<span>%s</span></button>'
        % (img(d["nome"]), d["nome"]) for d in itens)
    return ('<div class="pfbox"><p class="pfti">As suas pedras desta família '
            '&mdash; clique para ver cada uma</p><div class="pfrow">%s</div></div>' % botoes)


ABAS = [(k, t, h + exemplos(k) if k in GRUPO_ABA else h) for k, t, h in ABAS]

subnav = "".join('<button class="sb" data-ab="%s">%s</button>' % (k, t) for k, t, _ in ABAS)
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

atalhos = "".join(
    '<button class="fam" data-g="%s" style="--c:%s"><b>%d</b>'
    '<span>%s%s</span></button>'
    % (g, CORES[g], n, marca(g, CORES[g]), PLURAL[g])
    for g, n in CONTAS.items())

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
                   G["LOGO_CAPA"].replace('class="cv-art"', 'class="hero-art"'))
          .replace("<!--@SUBNAV@-->", subnav)
          .replace("<!--@PAINEL@-->", painel)
          .replace("<!--@ATALHOS@-->", atalhos)
          .replace("<!--@INTRO@-->", intro_com_fotos())
          .replace("<!--@FIM@-->", FIM_LISTA)
          .replace("<!--@FRASE@-->", FIM_FRASE)
          .replace("<!--@CREDITOS@-->", creditos())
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
