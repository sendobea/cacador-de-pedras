# -*- coding: utf-8 -*-
"""A guia do Minecraft: cada bloco do jogo ao lado da pedra de verdade."""
import random

# ---------------------------------------------------------------- bloco pixel
# Cubo isometrico desenhado como tres faces, cada uma com 4x4 pixels.
# As matrizes abaixo mandam o quadrado unitario para cada face do cubo.
FACES = {
    "topo":    ("matrix(26,-14,26,14,6,20)",  1.00),
    "esq":     ("matrix(26,14,0,26,6,20)",    0.86),
    "dir":     ("matrix(26,-14,0,26,32,34)",  0.68),
}
CONTORNO = {
    "topo": "M6,20 L32,6 L58,20 L32,34 Z",
    "esq":  "M6,20 L32,34 L32,60 L6,46 Z",
    "dir":  "M32,34 L58,20 L58,46 L32,60 Z",
}

def _tom(cor, k):
    """Escurece a cor multiplicando cada canal por k."""
    r, g, b = (int(cor[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02X%02X%02X" % (min(255, int(r * k)), min(255, int(g * k)), min(255, int(b * k)))

def _celulas(rnd, cores, raras, p, n, padrao):
    """Devolve a cor de cada celula da face, no padrao pedido."""
    g = [[None] * n for _ in range(n)]
    if padrao == "listras":
        # colunas verticais, como o basalto e a ardosiabissal
        for i in range(n):
            base = rnd.choice(cores)
            for j in range(n):
                g[i][j] = base if rnd.random() < .72 else rnd.choice(cores)
    elif padrao == "manchas":
        # fundo quase liso com bolhas de outra cor, como o minerio
        for i in range(n):
            for j in range(n):
                g[i][j] = cores[0] if rnd.random() < .6 else rnd.choice(cores)
        for _ in range(3):
            ci, cj = rnd.randrange(n - 1), rnd.randrange(n - 1)
            for di in (0, 1):
                for dj in (0, 1):
                    if rnd.random() < .8:
                        g[ci + di][cj + dj] = rnd.choice(raras or cores)
    elif padrao == "liso":
        # variacao bem fraca, como a calcita e o quartzo
        for i in range(n):
            for j in range(n):
                g[i][j] = cores[0] if rnd.random() < .45 else rnd.choice(cores)
    else:
        for i in range(n):
            for j in range(n):
                paleta = raras if (raras and rnd.random() < p) else cores
                g[i][j] = rnd.choice(paleta)
    return g


def bloco(cores, raras=(), p=0.0, seed=1, n=8, padrao="ruido"):
    """Um bloco do jogo em 64x64, com a textura em pixels."""
    rnd = random.Random(seed)
    partes = []
    for face, (mtx, k) in FACES.items():
        g = _celulas(rnd, cores, raras, p, n, padrao)
        celulas = [
            '<rect x="%g" y="%g" width="%g" height="%g" fill="%s"/>'
            % (i / n, j / n, 1.0 / n + .004, 1.0 / n + .004, _tom(g[i][j], k))
            for i in range(n) for j in range(n)]
        partes.append('<g transform="%s">%s</g>' % (mtx, "".join(celulas)))
    contorno = "".join('<path d="%s" fill="none" stroke="#241F1A" stroke-width="2.4" '
                       'stroke-linejoin="round"/>' % d for d in CONTORNO.values())
    return ('<svg viewBox="0 0 64 66" class="mcbloco" aria-hidden="true">%s%s</svg>'
            % ("".join(partes), contorno))


# ---------------------------------------------------------------- os pares
# (bloco no jogo, pedra do quadro, paleta, raras, p, seed, padrao, texto)
PARES = [
    ("Geodo de ametista (amethyst geode)", "Ametista",
     ["#7A5BB5", "#64479E", "#8D6ACC", "#A678F1"], ("#C890F0",), .12, 3, "ruido",
     "No jogo, o geodo \u00e9 uma bola de pedra escondida no subsolo. Por fora ele tem uma casca de "
     "basalto liso, embaixo dela vem uma camada de calcita branca, e s\u00f3 no centro est\u00e3o os "
     "cristais roxos. Na vida real \u00e9 quase igual: a ametista cresce dentro de uma bolha vazia "
     "que ficou presa na lava quando ela endureceu, e os cristais v\u00e3o crescendo da parede para "
     "dentro. O jogo acertou at\u00e9 a ordem das camadas."),

    ("Calcita (calcite)", "Calcita mel",
     ["#D9DBD7", "#EDECE6", "#C9C9C4", "#F0F5F4"], ("#B3B3B3",), .1, 7, "liso",
     "A calcita do jogo \u00e9 aquele bloco branco que aparece em volta dos cristais, dentro do "
     "geodo. \u00c9 o mesmo mineral que voc\u00ea tem em dois peda\u00e7os no quadro, o mel e o laranja. A "
     "diferen\u00e7a \u00e9 s\u00f3 a cor: a calcita pura \u00e9 branca mesmo, e as outras cores v\u00eam de um "
     "pouquinho de ferro ou de outro metal que entrou junto enquanto ela se formava."),

    ("Basalto (basalt)", "Basalto",
     ["#4F4B4F", "#5C5C5C", "#3A3B48", "#32333D"], ("#1B2632",), .08, 11, "listras",
     "No jogo o basalto nasce nos deltas do Nether, onde a lava encontra gelo azul e areia das "
     "almas. No mundo real o caminho \u00e9 mais simples: \u00e9 a lava que chega na superf\u00edcie e esfria "
     "r\u00e1pido demais para formar cristais grandes. Mas a ideia \u00e9 a mesma, lava virando pedra "
     "escura, e o jogo at\u00e9 desenhou as colunas em p\u00e9 que o basalto faz de verdade quando racha "
     "ao esfriar."),

    ("Obsidiana (obsidian)", "Obsidiana",
     ["#100C1C", "#06030B", "#1A1430", "#271E3D"], ("#3B2754",), .14, 5, "ruido",
     "Para fazer obsidiana no jogo voc\u00ea joga \u00e1gua numa fonte de lava. Esse \u00e9 um dos acertos "
     "mais bonitos do Minecraft. A obsidiana de verdade \u00e9 lava que esfriou t\u00e3o depressa que "
     "n\u00e3o deu tempo de formar cristal nenhum, e por isso ela \u00e9 um vidro, n\u00e3o uma pedra comum. "
     "A \u00e1gua acelerando o resfriamento \u00e9 exatamente o que acontece quando a lava de um "
     "vulc\u00e3o cai no mar."),

    ("Granito (granite)", "Granito",
     ["#9F6B58", "#7F5646", "#A97764", "#926251"], ("#B49B91", "#5F4034"), .14, 2, "ruido",
     "O granito do jogo \u00e9 rosado e aparece em bols\u00f5es dentro da pedra comum. O de verdade "
     "tamb\u00e9m \u00e9 rosado ou acinzentado, e tamb\u00e9m aparece em bols\u00f5es, s\u00f3 que de quil\u00f4metros: "
     "s\u00e3o massas de magma que ficaram presas l\u00e1 no fundo e esfriaram bem devagar, sem nunca "
     "chegar na superf\u00edcie. \u00c9 essa pressa que faltou que deixa os gr\u00e3os grandes o bastante "
     "para voc\u00ea enxergar um por um."),

    ("Min\u00e9rio de quartzo do Nether (nether quartz ore)", "Quartzo incolor",
     ["#652828", "#723232", "#501B1B", "#572121"], ("#E8E2D4", "#B6A48E"), 0, 9, "manchas",
     "O quartzo que voc\u00ea garimpa no Nether \u00e9 um dos minerais mais comuns da crosta da Terra. "
     "No jogo ele vem em pedacinhos brancos presos na netherrack, que \u00e9 aquela pedra vermelha "
     "do Nether; na vida real ele est\u00e1 no granito, no quartzito, em cada gr\u00e3o de areia da "
     "praia e no seu quadro, ali em forma de cristal transparente."),

    ("Ardosiabissal (deepslate)", "Ard\u00f3sia",
     ["#515151", "#3D3D43", "#646464", "#2F2F37"], ("#797979",), .1, 13, "listras",
     "A ardosiabissal s\u00f3 come\u00e7a a aparecer abaixo do n\u00edvel zero, e quanto mais fundo voc\u00ea cava "
     "mais ela domina. Isso tem fundo de verdade: quanto mais fundo, mais antiga e mais "
     "apertada costuma ser a rocha, porque passou mais tempo embaixo do peso de tudo que veio "
     "por cima. E o nome n\u00e3o \u00e9 por acaso: a Mojang trocou o nome antigo do bloco justamente "
     "para deixar claro que ele \u00e9 um tipo de ard\u00f3sia, a mesma pedra do seu quadro."),

    ("Bloco de l\u00e1pis-laz\u00fali (block of lapis lazuli)", "Sodalita",
     ["#1E4285", "#204A8A", "#1C3890", "#1B3588"], ("#2659AB", "#20509C"), .16, 4, "ruido",
     "O l\u00e1pis-laz\u00fali do jogo \u00e9 azul com manchas mais escuras. A pedra de verdade \u00e9 uma "
     "mistura de v\u00e1rios minerais, e o que d\u00e1 o azul nela, a lazurita, \u00e9 prima direta da "
     "sodalita do seu quadro: as duas s\u00e3o da mesma fam\u00edlia e t\u00eam quase a mesma receita "
     "qu\u00edmica. \u00c9 por isso que s\u00e3o t\u00e3o parecidas de olhar."),

    ("Min\u00e9rio de ferro (iron ore)", "Hematita",
     ["#7F7F7F", "#8F8F8F", "#747474", "#686868"], ("#AF8E77", "#887455", "#D8AF93"), 0, 8, "manchas",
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
    ("Lava vira pedra", "Lava que esfria devagar vira pedra comum, lava que leva água vira "
     "obsidiana. É o começo do ciclo das rochas, só que acelerado."),
    ("Minério vem em veio", "No jogo o minério quase sempre aparece em grupinhos dentro da pedra. Na "
     "mineração de verdade é igual: ninguém acha um pedaço solto, acha um veio."),
]

INVENTOU = [
    ("Redstone", "Não existe. Nenhum mineral de verdade liga circuito nem guarda sinal. O "
     "vermelho mais parecido é o cinábrio, que é minério de mercúrio e é bem venenoso."),
    ("Diorito (diorite) não é mármore", "Muita gente acha que o bloco branco malhado é mármore. O diorito "
     "existe de verdade, mas é uma rocha magmática, prima do granito. Mármore é outra coisa: é "
     "calcário que foi apertado e esquentado lá no fundo."),
    ("A dureza do jogo não é a de Mohs", "No jogo a obsidiana é o bloco mais duro e exige "
     "picareta de diamante. Na escala de Mohs ela é 5, mais mole que o quartzo do seu quadro. O "
     "que o jogo chama de dureza é só o tempo de quebrar. A obsidiana de verdade lasca fácil, e "
     "a lasca sai afiada."),
    ("Pedregulho (cobblestone)", "O nome em inglês engana. Na vida real cobblestone não é "
     "um tipo de rocha: é o nome do paralelepípedo, a pedra cortada em bloco para calçar rua. "
     "Qualquer pedra dura pode virar um."),
]

def secao(foto_de):
    """Monta a guia. foto_de(nome) devolve a <img> da pedra, ou o desenho."""
    linhas = []
    for nome_mc, pedra, cores, raras, p, seed, pad, texto in PARES:
        linhas.append(
            '<button class="mcrow" data-pedra="%s">'
            '<span class="mcmidia">%s<span class="mcx">&rarr;</span><span class="mcfoto">%s</span></span>'
            '<span class="mctxt"><b class="mcti">%s <span class="mcar">&rarr;</span> %s</b>'
            '<span class="mcd">%s</span></span></button>'
            % (pedra, bloco(cores, raras, p, seed, padrao=pad), foto_de(pedra), nome_mc, pedra, texto))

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

    dict(t="No jogo a obsidiana é o bloco mais duro. Na escala de dureza de verdade, a de Mohs, "
           "ela é quanto?",
         o=[("5", True), ("7", False), ("10", False), ("2", False)],
         d="Cinco: mais mole que o quartzo do seu quadro. O que o jogo chama de dureza é só o "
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
        [{"mc": nome, "pedra": pedra, "bloco": bloco(c, r, p, s, padrao=pad), "txt": txt}
         for nome, pedra, c, r, p, s, pad, txt in PARES],
        [{"t": x["t"], "d": x["d"],
          "o": [{"rot": rot, "ok": ok} for rot, ok in x["o"]]} for x in QUIZ])
