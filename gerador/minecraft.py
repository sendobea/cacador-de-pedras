# -*- coding: utf-8 -*-
"""A guia do Minecraft: cada bloco do jogo ao lado da pedra de verdade."""
import base64, io, os

# ---------------------------------------------------------------- bloco pixel
# Cubo isometrico com as texturas do jogo (16x16) nas tres faces visiveis.
# A proporcao e a do inventario do jogo: visto de cima a 30 graus, o lado fica
# com 32 de altura para 26 de meia largura. Menos que isso, o cubo achata.
# As matrizes abaixo mandam o quadrado unitario para cada face do cubo, e o
# numero e o quanto a face escurece, para o cubo ter volume. O ultimo campo e
# a posicao da textura: ela passa um tiquinho por baixo da face vizinha, para
# nao aparecer um risco claro na emenda.
FACES = {
    "topo":    ("matrix(26,-13,26,13,6,17)",  0,   'x="-.02" width="1.02" height="1.02"'),
    "esq":     ("matrix(26,13,0,32,6,17)",    .14, 'width="1.02" height="1"'),
    "dir":     ("matrix(26,-13,0,32,32,30)",  .32, 'width="1" height="1"'),
}

# Os PNG de gerador/texturas/ sao da Mojang e vieram da Minecraft Wiki:
# https://minecraft.wiki/w/Block
# (arquivo daqui, nome do arquivo na wiki)
TEXTURAS = {
    "ametista":           "Block of Amethyst (texture) JE3 BE1.png",
    "calcita":            "Calcite (texture) JE2 BE1.png",
    "basalto_lado":       "Basalt (side texture) JE1 BE1.png",
    "basalto_topo":       "Basalt (top texture) JE1 BE1.png",
    "obsidiana":          "Obsidian (texture) JE3 BE2.png",
    "granito":            "Granite (texture) JE2 BE2.png",
    "quartzo_nether":     "Nether Quartz Ore (texture) JE3 BE2.png",
    "ardosiabissal_lado": "Deepslate (texture) JE3.png",
    "ardosiabissal_topo": "Deepslate (top texture) JE2.png",
    "lapis":              "Block of Lapis Lazuli (texture) JE3 BE3.png",
    "ferro":              "Iron Ore (texture) JE6 BE4.png",
}
PASTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "texturas")


def _uri(nome):
    """A textura guardada dentro da pagina, para o site funcionar sem internet."""
    with io.open(os.path.join(PASTA, nome + ".png"), "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


URIS = {nome: _uri(nome) for nome in TEXTURAS}


def bloco(lado, topo=None):
    """Um bloco do jogo em 64x64. Sem topo, a mesma textura vai nas tres faces."""
    partes = []
    for face, (mtx, sombra, pos) in FACES.items():
        tex = topo if (face == "topo" and topo) else lado
        partes.append(
            '<g transform="%s"><image href="%s" %s preserveAspectRatio="none" '
            'style="image-rendering:pixelated"/>%s</g>'
            % (mtx, URIS[tex], pos,
               '<rect %s opacity="%g"/>' % (pos, sombra) if sombra else ""))
    return ('<svg viewBox="0 0 64 66" aria-hidden="true">%s</svg>'
            % "".join(partes))


# ---------------------------------------------------------------- os pares
# (bloco no jogo, pedra do quadro, (textura do lado, textura do topo), texto)
PARES = [
    ("Geodo de ametista (amethyst geode)", "Ametista",
     ("ametista",),
     "No jogo, o geodo \u00e9 uma bola de pedra escondida no subsolo. Por fora ele tem uma casca de "
     "basalto liso, embaixo dela vem uma camada de calcita branca, e s\u00f3 no centro est\u00e3o os "
     "cristais roxos. Na vida real \u00e9 quase igual: a ametista cresce dentro de uma bolha vazia "
     "que ficou presa na lava quando ela endureceu, e os cristais v\u00e3o crescendo da parede para "
     "dentro. O jogo acertou at\u00e9 a ordem das camadas."),

    ("Calcita (calcite)", "Calcita mel",
     ("calcita",),
     "A calcita do jogo \u00e9 aquele bloco branco que aparece em volta dos cristais, dentro do "
     "geodo. \u00c9 o mesmo mineral que voc\u00ea tem em dois peda\u00e7os no quadro, o mel e o laranja. A "
     "diferen\u00e7a \u00e9 s\u00f3 a cor: a calcita pura \u00e9 branca mesmo, e as outras cores v\u00eam de um "
     "pouquinho de ferro ou de outro metal que entrou junto enquanto ela se formava."),

    ("Basalto (basalt)", "Basalto",
     ("basalto_lado", "basalto_topo"),
     "No jogo o basalto nasce quando a lava, em cima de terra das almas, encosta em gelo azul. E "
     "no Nether existe um lugar inteiro feito dele, os deltas de basalto. No mundo real o caminho é "
     "mais simples: é a lava que chega na superfície e esfria rápido demais para formar cristais "
     "grandes. Mas a ideia é a mesma, lava virando pedra escura, e o jogo até desenhou as colunas "
     "em pé que o basalto faz de verdade quando racha ao esfriar."),

    ("Obsidiana (obsidian)", "Obsidiana",
     ("obsidiana",),
     "Para fazer obsidiana no jogo voc\u00ea joga \u00e1gua numa fonte de lava. Esse \u00e9 um dos acertos "
     "mais bonitos do Minecraft. A obsidiana de verdade \u00e9 lava que esfriou t\u00e3o depressa que "
     "n\u00e3o deu tempo de formar cristal nenhum, e por isso ela \u00e9 um vidro, n\u00e3o uma pedra comum. "
     "A \u00e1gua acelerando o resfriamento \u00e9 exatamente o que acontece quando a lava de um "
     "vulc\u00e3o cai no mar."),

    ("Granito (granite)", "Granito",
     ("granito",),
     "O granito do jogo \u00e9 rosado e aparece em bols\u00f5es dentro da pedra comum. O de verdade "
     "tamb\u00e9m \u00e9 rosado ou acinzentado, e tamb\u00e9m aparece em bols\u00f5es, s\u00f3 que de quil\u00f4metros: "
     "s\u00e3o massas de magma que ficaram presas l\u00e1 no fundo e esfriaram bem devagar, sem nunca "
     "chegar na superf\u00edcie. \u00c9 essa pressa que faltou que deixa os gr\u00e3os grandes o bastante "
     "para voc\u00ea enxergar um por um."),

    ("Min\u00e9rio de quartzo do Nether (nether quartz ore)", "Quartzo incolor",
     ("quartzo_nether",),
     "O quartzo que voc\u00ea garimpa no Nether \u00e9 um dos minerais mais comuns da crosta da Terra. "
     "No jogo ele vem em pedacinhos brancos presos na netherrack, que \u00e9 aquela pedra vermelha "
     "do Nether; na vida real ele est\u00e1 no granito, no quartzito, em cada gr\u00e3o de areia da "
     "praia e no seu quadro, ali em forma de cristal transparente."),

    ("Ardosiabissal (deepslate)", "Ard\u00f3sia",
     ("ardosiabissal_lado", "ardosiabissal_topo"),
     "A ardosiabissal s\u00f3 come\u00e7a a aparecer abaixo do n\u00edvel zero, e quanto mais fundo voc\u00ea cava "
     "mais ela domina. Isso tem fundo de verdade: quanto mais fundo, mais antiga e mais "
     "apertada costuma ser a rocha, porque passou mais tempo embaixo do peso de tudo que veio "
     "por cima. E o nome n\u00e3o \u00e9 por acaso: a Mojang trocou o nome antigo do bloco justamente "
     "para deixar claro que ele \u00e9 um tipo de ard\u00f3sia, a mesma pedra do seu quadro."),

    ("Bloco de l\u00e1pis-laz\u00fali (block of lapis lazuli)", "Sodalita",
     ("lapis",),
     "O l\u00e1pis-laz\u00fali do jogo \u00e9 azul com manchas mais escuras. A pedra de verdade \u00e9 uma "
     "mistura de v\u00e1rios minerais, e o que d\u00e1 o azul nela, a lazurita, \u00e9 prima direta da "
     "sodalita do seu quadro: as duas s\u00e3o da mesma fam\u00edlia e t\u00eam quase a mesma receita "
     "qu\u00edmica. \u00c9 por isso que s\u00e3o t\u00e3o parecidas de olhar."),

    ("Min\u00e9rio de ferro (iron ore)", "Hematita",
     ("ferro",),
     "Aquele bloco de pedra com pingos cor de ferrugem que voc\u00ea quebra para fazer picareta: na "
     "vida real boa parte do ferro do mundo sai da hematita, que \u00e9 a pedra cinza e pesada do "
     "seu quadro. Ela parece s\u00f3 cinza por fora, mas se voc\u00ea riscar ela num prato \u00e1spero o p\u00f3 "
     "que sai \u00e9 vermelho sangue, e \u00e9 esse vermelho que entrega o ferro l\u00e1 dentro."),
]

ACERTA = [
    ("O geodo por dentro", "As camadas estão na ordem certa: casca de rocha, calcita e só então "
     "os cristais. É assim que um geodo de verdade é por dentro."),
    ("Quanto mais fundo, mais antigo", "A ardosiabissal só aparece lá embaixo. Na Terra também "
     "é assim: as camadas de baixo são as mais velhas, porque foram as primeiras a se formar."),
    ("Lava vira pedra", "Quando a água alcança uma fonte de lava nasce obsidiana, e quando "
     "encosta na lava que está escorrendo nasce pedregulho. Lava que esfria vira pedra: é o começo "
     "do ciclo das rochas, só que acelerado."),
    ("Minério vem em veio", "No jogo o minério quase sempre aparece em grupinhos dentro da pedra. Na "
     "mineração de verdade é igual: ninguém acha um pedaço solto, acha um veio."),
]

INVENTOU = [
    ("Redstone", "Não existe. Nenhum mineral de verdade liga circuito nem guarda sinal. O "
     "vermelho mais parecido é o cinábrio, que é minério de mercúrio e é bem venenoso."),
    ("Diorito (diorite) não é mármore", "Muita gente acha que o bloco branco malhado é mármore. O diorito "
     "existe de verdade, mas é uma rocha magmática, prima do granito. Mármore é outra coisa: é "
     "calcário que foi apertado e esquentado lá no fundo."),
    ("A dureza do jogo não é a de Mohs", "No jogo a obsidiana é um dos blocos mais duros e exige "
     "picareta de diamante. Na escala de Mohs ela é 5,5, mais mole que o quartzo do seu quadro. O "
     "que o jogo chama de dureza é só o tempo de quebrar. A obsidiana de verdade lasca fácil, e "
     "a lasca sai afiada."),
    ("Pedregulho (cobblestone)", "O nome em inglês engana. Na vida real cobblestone não é "
     "um tipo de rocha: é o nome do paralelepípedo, a pedra cortada em bloco para calçar rua. "
     "Qualquer pedra dura pode virar um."),
]

def secao(foto_de):
    """Monta a guia. foto_de(nome) devolve a <img> da pedra, ou o desenho.
    O desenho do bloco quem coloca e o site.js, a partir da lista MINE, para
    a textura nao ir duas vezes dentro da pagina."""
    linhas = []
    for i, (nome_mc, pedra, _, texto) in enumerate(PARES):
        linhas.append(
            '<button class="mcrow" data-pedra="%s">'
            '<span class="mcmidia"><span class="mcbloco" data-bloco="%d"></span><span class="mcx">&rarr;</span><span class="mcfoto">%s</span></span>'
            '<span class="mctxt"><b class="mcti">%s <span class="mcar">&rarr;</span> %s</b>'
            '<span class="mcd">%s</span></span></button>'
            % (pedra, i, foto_de(pedra), nome_mc, pedra, texto))

    def lista(itens):
        return "".join('<li><b>%s</b> %s</li>' % (t, d) for t, d in itens)

    return (
        '<div class="texto">'
        '<h2>As pedras do Minecraft existem</h2>'
        '<p class="lead">Quase tudo que você quebra com a picareta tem um nome de verdade, e '
        'várias dessas pedras estão no seu quadro. O jogo não copiou tudo certinho, mas acertou '
        'mais do que parece. Toque num par para abrir a pedra de verdade.</p></div>'
        '<div class="mclista">%s</div>'
        '<div class="card-plain mcnota"><h3>O que o jogo acertou</h3>'
        '<ul class="mclist">%s</ul></div>'
        '<div class="card-plain mcnota"><h3>O que o jogo inventou</h3>'
        '<ul class="mclist">%s</ul></div>'
        % ("".join(linhas), lista(ACERTA), lista(INVENTOU)))


# ---------------------------------------------------------------- jogo 3
# Perguntas de Minecraft que nao vem dos pares. o: (texto, se e a certa)
QUIZ = [
    dict(t="No jogo você faz obsidiana jogando água numa fonte de lava. Na vida real, "
           "o que a água faz com a lava?",
         o=[("Esfria tão rápido que não dá tempo de formar cristal", True),
            ("Deixa a lava mais quente ainda", False),
            ("Transforma a lava em areia", False),
            ("Nada: obsidiana não tem nada a ver com lava", False)],
         d="É por isso que a obsidiana é um vidro, e não uma pedra comum: faltou tempo para os "
           "cristais crescerem."),

    dict(t="No geodo do jogo, qual é a camada que fica entre a casca de fora e os cristais roxos?",
         o=[("Calcita", True), ("Terra", False), ("Areia", False), ("Carvão", False)],
         d="Casca de basalto, depois calcita, e só no centro a ametista. Um geodo de verdade é "
           "montado nessa mesma ordem."),

    dict(t="Qual destes blocos não existe de verdade?",
         o=[("Redstone", True), ("Calcita", False), ("Basalto", False), ("Lápis-lazúli", False)],
         d="Nenhum mineral de verdade liga circuito. O vermelho mais parecido é o cinábrio, que é "
           "minério de mercúrio e é bem venenoso."),

    dict(t="A ardosiabissal só aparece bem lá no fundo. Por que isso faz sentido na vida real?",
         o=[("Porque quanto mais fundo, mais antiga e mais apertada é a rocha", True),
            ("Porque lá embaixo é mais escuro", False),
            ("Porque o fundo é mais quente", False),
            ("Porque a água não chega lá", False)],
         d="As camadas de baixo são as primeiras que se formaram, e passaram mais tempo "
           "aguentando o peso de tudo que veio por cima."),

    dict(t="No jogo a obsidiana é um dos blocos mais duros. Na escala de dureza de verdade, a de Mohs, "
           "ela é quanto?",
         o=[("5,5", True), ("7", False), ("10", False), ("2", False)],
         d="Cinco e meio: mais mole que o quartzo do seu quadro. O que o jogo chama de dureza é só o "
           "tempo de quebrar. A obsidiana de verdade lasca fácil, e a lasca sai afiada."),

    dict(t="Muita gente acha que o diorito do jogo é mármore. O que ele é de verdade?",
         o=[("Uma rocha magmática, prima do granito", True),
            ("Um calcário apertado e esquentado", False),
            ("Um tipo de areia endurecida", False),
            ("Um mineral puro, como o quartzo", False)],
         d="Mármore é outra coisa: é calcário que foi apertado e esquentado lá no fundo. O "
           "diorito nasceu de magma, como o granito."),

    dict(t="Em português esse bloco se chama pedregulho; em inglês, cobblestone. Na vida real, cobblestone é o nome de quê?",
         o=[("Paralelepípedo, a pedra cortada para calçar rua", True),
            ("Um tipo de granito", False),
            ("Uma rocha do fundo do mar", False),
            ("Um minério de ferro", False)],
         d="Não é um tipo de rocha: é o formato. Qualquer pedra dura pode virar cobblestone."),

    dict(t="Em inglês, o bloco do fundo do mundo se chama deepslate: deep de fundo, mais "
           "slate. Que pedra é slate?",
         o=[("Ardósia", True), ("Basalto", False), ("Mármore", False), ("Calcita", False)],
         d="É a pedra escura do seu quadro que se abre em placas lisas, a mesma que já foi "
           "lousa de escola. O nome em português, ardosiabissal, diz a mesma coisa: a Mojang "
           "escolheu esse nome de propósito, para o bloco dizer que pedra ele é."),
]


def dados_js():
    """Os pares e as perguntas, prontos para o site."""
    return (
        [{"mc": nome, "pedra": pedra, "bloco": bloco(*tex), "txt": txt}
         for nome, pedra, tex, txt in PARES],
        [{"t": x["t"], "d": x["d"],
          "o": [{"rot": rot, "ok": ok} for rot, ok in x["o"]]} for x in QUIZ])
