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
        # colunas verticais, como o basalto e a pedra profunda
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
    ("Geodo de ametista", "Ametista",
     ["#9268CE", "#A77EE0", "#7E4FB8", "#B98FEA"], (), 0, 3, "ruido",
     "No jogo, o geodo é uma bola de pedra escondida no subsolo. Por fora ele tem uma casca de "
     "basalto liso, embaixo dela vem uma camada de calcita branca, e só no centro estão os "
     "cristais roxos. Na vida real é quase igual: a ametista cresce dentro de uma bolha vazia "
     "que ficou presa na lava quando ela endureceu, e os cristais vão crescendo da parede para "
     "dentro. O jogo acertou até a ordem das camadas."),

    ("Calcita", "Calcita mel",
     ["#E7E4DB", "#D6D2C7", "#F4F2EC", "#DEDAD0"], ("#C6C1B4",), .1, 7, "liso",
     "A calcita do jogo é aquele bloco branco que aparece em volta dos cristais, dentro do "
     "geodo. É o mesmo mineral que você tem em dois pedaços no quadro, o mel e o laranja. A "
     "diferença é só a cor: a calcita pura é branca mesmo, e as outras cores vêm de um "
     "pouquinho de ferro ou de outro metal que entrou junto enquanto ela se formava."),

    ("Basalto", "Basalto",
     ["#4E4E57", "#43434B", "#595962", "#3A3A42"], (), 0, 11, "listras",
     "No jogo o basalto nasce nos deltas do Nether, onde a lava encontra gelo azul e areia das "
     "almas. No mundo real o caminho é mais simples: é a lava que chega na superfície e esfria "
     "rápido demais para formar cristais grandes. Mas a ideia é a mesma, lava virando pedra "
     "escura, e o jogo até desenhou as colunas em pé que o basalto faz de verdade quando racha "
     "ao esfriar."),

    ("Obsidiana", "Obsidiana",
     ["#140F1E", "#1B1429", "#241B38"], ("#3C2C5C",), .12, 5, "ruido",
     "Para fazer obsidiana no jogo você joga água numa fonte de lava. Esse é um dos acertos "
     "mais bonitos do Minecraft. A obsidiana de verdade é lava que esfriou tão depressa que não "
     "deu tempo de formar cristal nenhum, e por isso ela é um vidro, não uma pedra comum. A "
     "água acelerando o resfriamento é exatamente o que acontece quando a lava de um vulcão cai "
     "no mar."),

    ("Granito", "Granito",
     ["#A6765F", "#B5846D", "#95664F"], ("#D3A994", "#6E4A3A"), .3, 2, "ruido",
     "O granito do jogo é rosado e aparece em bolsões dentro da pedra comum. O de verdade "
     "também é rosado ou acinzentado, e também aparece em bolsões, só que de quilômetros: são "
     "massas de magma que ficaram presas lá no fundo e esfriaram bem devagar, sem nunca chegar "
     "na superfície. É essa pressa que faltou que deixa os grãos grandes o bastante para você "
     "enxergar um por um."),

    ("Quartzo", "Quartzo incolor",
     ["#ECE7DC", "#DDD6C8", "#F6F3EC", "#E4DED2"], ("#CEC6B6",), .1, 13, "liso",
     "O quartzo que você garimpa no Nether é um dos minerais mais comuns da crosta da Terra. No "
     "jogo ele vem em pedacinhos brancos presos na netherrack; na vida real ele está no "
     "granito, no quartzito, em cada grão de areia da praia e no seu quadro, ali em forma de "
     "cristal transparente."),

    ("Pedra profunda", "Ardósia",
     ["#4C4B50", "#423F45", "#56545A", "#38363C"], (), 0, 17, "listras",
     "A pedra profunda só começa a aparecer abaixo do nível zero, e quanto mais fundo você cava "
     "mais ela domina. Isso tem fundo de verdade: quanto mais fundo, mais antiga e mais "
     "apertada costuma ser a rocha, porque passou mais tempo embaixo do peso de tudo que veio "
     "por cima. O nome dela em inglês, deepslate, vem de slate, que é justamente a ardósia do "
     "seu quadro."),

    ("Lápis-lazúli", "Sodalita",
     ["#2A52AE", "#1E3E92", "#3C66C8"], ("#15306F",), .22, 23, "ruido",
     "O lápis-lazúli do jogo é azul com manchas mais escuras. A pedra de verdade é uma mistura "
     "de vários minerais, e o que dá o azul nela, a lazurita, é prima direta da sodalita do seu "
     "quadro: as duas são da mesma família e têm quase a mesma receita química. É por isso que "
     "são tão parecidas de olhar."),

    ("Minério de ferro", "Hematita",
     ["#8A8884", "#7E7C78", "#96938E"], ("#C9A286", "#B8906F", "#D8B79C"), .3, 29, "manchas",
     "Aquele bloco de pedra com pingos cor de ferrugem que você quebra para fazer picareta: na "
     "vida real boa parte do ferro do mundo sai da hematita, que é a pedra cinza e pesada do "
     "seu quadro. Ela parece só cinza por fora, mas se você riscar ela num prato áspero o pó "
     "que sai é vermelho sangue, e é esse vermelho que entrega o ferro lá dentro."),
]

ACERTA = [
    ("O geodo por dentro", "As camadas estão na ordem certa: casca de rocha, calcita e só então "
     "os cristais. É assim que um geodo de verdade é por dentro."),
    ("Quanto mais fundo, mais antigo", "A pedra profunda só aparece lá embaixo. Na Terra também "
     "é assim: as camadas de baixo são as mais velhas, porque foram as primeiras a se formar."),
    ("Lava vira pedra", "Lava que esfria devagar vira pedra comum, lava que leva água vira "
     "obsidiana. É o começo do ciclo das rochas, só que acelerado."),
    ("Minério vem em veio", "No jogo o minério quase sempre aparece em grupinhos dentro da pedra. Na "
     "mineração de verdade é igual: ninguém acha um pedaço solto, acha um veio."),
]

INVENTOU = [
    ("Redstone", "Não existe. Nenhum mineral de verdade liga circuito nem guarda sinal. O "
     "vermelho mais parecido é o cinábrio, que é minério de mercúrio e é bem venenoso."),
    ("Diorito não é mármore", "Muita gente acha que o bloco branco malhado é mármore. O diorito "
     "existe de verdade, mas é uma rocha magmática, prima do granito. Mármore é outra coisa: é "
     "calcário que foi apertado e esquentado lá no fundo."),
    ("A dureza do jogo não é a de Mohs", "No jogo a obsidiana é o bloco mais duro e exige "
     "picareta de diamante. Na escala de Mohs ela é 5, mais mole que o quartzo do seu quadro. O "
     "que o jogo chama de dureza é só o tempo de quebrar. A obsidiana de verdade lasca fácil, e "
     "a lasca sai afiada."),
    ("Cobblestone", "Na vida real cobblestone não é um tipo de rocha: é o nome do "
     "paralelepípedo, a pedra cortada em bloco para calçar rua."),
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

    dict(t="A pedra profunda só aparece bem lá no fundo. Por que isso faz sentido na vida real?",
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

    dict(t="Na vida real, cobblestone é o nome de quê?",
         o=[("Paralelepípedo, a pedra cortada para calçar rua", True),
            ("Um tipo de granito", False),
            ("Uma rocha do fundo do mar", False),
            ("Um minério de ferro", False)],
         d="Não é um tipo de rocha: é o formato. Qualquer pedra dura pode virar cobblestone."),

    dict(t="O nome deepslate vem de slate. O que é slate em português?",
         o=[("Ardósia", True), ("Basalto", False), ("Mármore", False), ("Calcita", False)],
         d="A ardósia do seu quadro. É aquela pedra escura que se abre em placas lisas, a mesma "
           "que já foi usada como lousa de escola."),
]


def dados_js():
    """Os pares e as perguntas, prontos para o site."""
    return (
        [{"mc": nome, "pedra": pedra, "bloco": bloco(c, r, p, s, padrao=pad), "txt": txt}
         for nome, pedra, c, r, p, s, pad, txt in PARES],
        [{"t": x["t"], "d": x["d"],
          "o": [{"rot": rot, "ok": ok} for rot, ok in x["o"]]} for x in QUIZ])
