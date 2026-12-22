# -*- coding: utf-8 -*-
"""Os desenhos grandes do site: a paisagem do ciclo das rochas, o celular
desmontado e a casa cortada ao meio. Quem monta a pagina e o gerar_site.py."""

T = "#241F1A"

# ---------------------------------------------------------------- a paisagem
# Os seis passos do ciclo. x e y dizem onde fica o numero em cima do desenho,
# em porcentagem. "ir" e a aba da familia que nasce naquele passo.
PASSOS = [
    dict(x=22, y=79, ir="", t="Tudo começa derretido",
         d="Lá no fundo faz tanto calor que a pedra derrete. Pedra derretida se chama magma."),
    dict(x=31, y=30, ir="mag", t="O magma sobe e esfria",
         d="Se sai pelo vulcão, esfria depressa e vira basalto ou obsidiana. Se fica preso "
           "embaixo da terra, esfria devagar e vira granito. São as rochas magmáticas."),
    dict(x=54, y=33, ir="", t="A chuva quebra a pedra",
         d="A chuva, o vento e o gelo vão quebrando a montanha em pedacinhos. O rio leva tudo "
           "embora, até o mar."),
    dict(x=87, y=67, ir="sed", t="Os pedacinhos viram camada",
         d="No fundo da água eles se empilham. O peso de cima aperta os de baixo até colar. São "
           "as rochas sedimentares."),
    dict(x=71, y=83, ir="met", t="A camada afunda e cozinha",
         d="Mais fundo, o calor e o aperto mudam a rocha por dentro, sem derreter. Aparecem as "
           "listras. São as rochas metamórficas."),
    dict(x=47, y=92, ir="", t="E derrete de novo",
         d="Se afundar mais ainda, ela vira magma outra vez, e a volta recomeça. A pedra na sua "
           "mão já foi outra coisa, e um dia vai ser de novo."),
]


def _pontos(lista, cor, r):
    return '<g fill="%s">%s</g>' % (
        cor, "".join('<circle cx="%d" cy="%d" r="%g"/>' % (x, y, r) for x, y in lista))


SOLO = ("M0,312 C40,304 70,304 96,296 L196,122 L266,122 L352,286 C372,292 384,276 398,250 "
        "L440,196 L468,222 L536,138 L604,238 L640,276 C680,304 716,318 760,352 "
        "C830,380 920,386 1000,390")

def _camadas():
    """As camadas do fundo do mar: finas na praia, grossas no fundo."""
    def linha(k):
        return "C%d,%d %d,%d 1000,%d" % (720 - 14 * k, 318 + 10 * k, 800, 362 + 21 * k, 384 + 24 * k)
    def volta(k):
        return "C%d,%d %d,%d 640,274" % (800, 362 + 21 * k, 720 - 14 * k, 318 + 10 * k)
    return "".join(
        '<path d="M640,274 %s L1000,%d %s Z" fill="%s"/>' % (linha(k), 384 + 24 * (k + 1), volta(k + 1), cor)
        for k, cor in enumerate(("#F0DDA6", "#D3A650", "#EBCF8C", "#B0803A")))


PAISAGEM = (
    '<svg viewBox="0 0 1000 600" class="cena" role="img" aria-label="Corte da Terra: um vulcão, '
    'uma montanha com chuva, o mar e as camadas de rocha embaixo do chão">'
    '<defs>'
    '<linearGradient id="ceCeu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8CCBD6"/>'
    '<stop offset="1" stop-color="#F6E7BF"/></linearGradient>'
    '<linearGradient id="ceMar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3E9DB5"/>'
    '<stop offset="1" stop-color="#1F6480"/></linearGradient>'
    '<linearGradient id="ceFundo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8E3414"/>'
    '<stop offset="1" stop-color="#F08A24"/></linearGradient>'
    '<radialGradient id="ceMag"><stop offset="0" stop-color="#FFD25A"/>'
    '<stop offset=".6" stop-color="#F58A1F"/><stop offset="1" stop-color="#DB4F14"/></radialGradient>'
    '<clipPath id="ceSolo"><path d="' + SOLO + ' L1000,600 L0,600 Z"/></clipPath>'
    '</defs>'
    # ceu, sol e montanhas longe
    '<rect width="1000" height="400" fill="url(#ceCeu)"/>'
    '<circle cx="862" cy="92" r="66" fill="#FFF3C9" opacity=".6"/>'
    '<circle cx="862" cy="92" r="42" fill="#FFD867"/>'
    '<path d="M0,250 L70,196 L130,244 L330,176 L420,236 L640,186 L720,244 L800,206 L900,262 L1000,222 '
    'L1000,400 L0,400 Z" fill="#A9CBBF"/>'
    '<path d="M0,292 L110,246 L350,262 L660,232 L780,284 L1000,264 L1000,400 L0,400 Z" fill="#84B3A2"/>'
    # fumaca
    '<g fill="#6B625A"><circle cx="236" cy="88" r="25"/><circle cx="262" cy="60" r="31"/>'
    '<circle cx="302" cy="38" r="35"/><circle cx="350" cy="26" r="27"/></g>'
    '<g fill="#8B8177"><circle cx="229" cy="82" r="16"/><circle cx="255" cy="51" r="20"/>'
    '<circle cx="295" cy="28" r="22"/></g>'
    # mar
    '<path d="M684,304 Q706,297 728,304 T772,304 T816,304 T860,304 T904,304 T948,304 T1000,304 '
    'L1000,400 L700,400 Z" fill="url(#ceMar)"/>'
    '<path d="M684,304 Q706,297 728,304 T772,304 T816,304 T860,304 T904,304 T948,304 T1000,304" '
    'fill="none" stroke="#E9F7F6" stroke-width="5"/>'
    '<g fill="#F2B632"><path d="M846,344 q15,-13 30,0 q-15,13 -30,0 M848,344 l-12,-8 v16 z"/>'
    '<path d="M918,360 q11,-10 22,0 q-11,10 -22,0 M920,360 l-9,-6 v12 z"/></g>'
    # chao, em corte
    '<g clip-path="url(#ceSolo)">'
    '<rect width="1000" height="600" fill="#A9784A"/>'
    '<path d="M0,420 C200,396 380,442 560,412 S860,470 1000,462 L1000,600 L0,600 Z" fill="#83583A"/>'
    '<path d="M0,508 C180,486 340,524 520,508 S840,552 1000,548 L1000,600 L0,600 Z" fill="#5E3B2C"/>'
    # camadas do fundo do mar
    + _camadas() +
    '<g fill="none" stroke="#8A5F0E" stroke-width="3" stroke-linecap="round">'
    '<path d="M800,411 a8,8 0 1 1 8,8 a5,5 0 1 1 3,-8"/><path d="M944,446 a8,8 0 1 1 8,8 a5,5 0 1 1 3,-8"/></g>'
    # metamorficas: as mesmas camadas, dobradas
    '<g fill="none" stroke-width="15" stroke-linecap="round">'
    '<path d="M592,482 C640,452 662,524 712,494 S790,474 832,508 S930,506 1010,500" stroke="#3C50A0"/>'
    '<path d="M592,497 C640,467 662,539 712,509 S790,489 832,523 S930,521 1010,515" stroke="#DCE1F2"/>'
    '<path d="M592,512 C640,482 662,554 712,524 S790,504 832,538 S930,536 1010,530" stroke="#7F8FCB"/>'
    '<path d="M592,527 C640,497 662,569 712,539 S790,519 832,553 S930,551 1010,545" stroke="#2B3B7D"/></g>'
    # o calor do fundo
    '<path d="M0,556 C160,540 300,566 480,552 S820,580 1000,572 L1000,600 L0,600 Z" fill="url(#ceFundo)"/>'
    # granito: magma que ficou preso e esfriou
    '<path d="M352,396 C376,356 446,352 476,384 C506,418 492,462 444,470 C392,478 334,448 352,396 Z" '
    'fill="#E3B7A6" stroke="' + T + '" stroke-width="4"/>'
    + _pontos([(376, 398), (410, 380), (446, 388), (470, 412), (396, 432), (432, 444), (464, 440)], "#4A403A", 5)
    + _pontos([(392, 410), (428, 402), (452, 424), (414, 456), (376, 424), (424, 372)], "#FBF3E8", 6)
    + _pontos([(406, 418), (440, 412), (386, 384), (456, 456), (412, 398)], "#B4695A", 5) +
    # magma
    '<path d="M222,120 L240,120 C246,220 238,320 262,416 C330,424 356,470 322,508 C280,548 156,550 '
    '112,506 C78,466 116,420 198,414 C224,320 216,220 222,120 Z" fill="url(#ceMag)" stroke="' + T + '" '
    'stroke-width="4" stroke-linejoin="round"/>'
    '<path d="M136,474 C170,446 250,446 298,472" fill="none" stroke="#FFF0B8" stroke-width="7" '
    'stroke-linecap="round" opacity=".75"/>'
    # sombra e luz das montanhas
    '<path d="M196,122 L96,296 L160,300 L214,122 Z" fill="#fff" opacity=".17"/>'
    '<path d="M536,138 L604,238 L640,276 L560,290 L548,214 Z" fill="' + T + '" opacity=".22"/>'
    '<path d="M440,196 L398,250 L420,262 L446,222 Z" fill="#fff" opacity=".2"/>'
    '</g>'
    # neve, grama e lava
    '<path d="M536,138 L506,174 L522,186 L536,172 L550,190 L564,178 Z" fill="#fff" stroke="' + T + '" '
    'stroke-width="3.5" stroke-linejoin="round"/>'
    '<path d="M196,122 L266,122 L302,192 C292,204 284,188 276,170 C268,154 260,176 252,158 C244,140 '
    '232,168 222,150 C214,138 204,152 196,122 Z" fill="#F58A1F" stroke="' + T + '" stroke-width="3.5" '
    'stroke-linejoin="round"/>'
    '<path d="M0,312 C40,304 70,304 96,296 L108,276" fill="none" stroke="#4F8A3E" stroke-width="12"/>'
    '<path d="M556,204 C574,226 566,248 592,262 S640,282 690,306" fill="none" stroke="#3E9DB5" '
    'stroke-width="11" stroke-linecap="round"/>'
    '<path d="' + SOLO + '" fill="none" stroke="' + T + '" stroke-width="5" stroke-linejoin="round"/>'
    # arvores
    '<g stroke="' + T + '" stroke-width="3" stroke-linejoin="round" fill="#3F7F46">'
    '<path d="M30,304 l14,-40 l14,38 z"/><path d="M58,303 l11,-32 l12,29 z"/>'
    '<path d="M356,288 l11,-34 l12,28 z"/></g>'
    # nuvem e chuva
    '<g stroke="#2F7C98" stroke-width="5" stroke-linecap="round">'
    '<path d="M448,122 l-9,26 M482,126 l-9,26 M590,122 l-9,26 M622,118 l-9,26 M604,164 l-9,26 M462,164 l-7,20"/></g>'
    '<path d="M430,104 C398,102 402,62 436,64 C442,32 494,26 508,54 C528,34 572,42 574,68 C604,50 '
    '648,72 634,100 C628,112 610,108 596,108 L444,106 Z" fill="#F7F9F8" stroke="' + T + '" stroke-width="4"/>'
    '</svg>')


def ciclo():
    pinos = "".join(
        '<button class="pino" data-passo="%d" style="left:%g%%;top:%g%%" aria-label="Passo %d: %s">%d</button>'
        % (i, p["x"], p["y"], i + 1, p["t"], i + 1) for i, p in enumerate(PASSOS))
    return (
        '<h2 class="ph">O ciclo das rochas</h2>'
        '<p class="sub">Nenhuma rocha é para sempre. Ela sempre vira outra.</p>'
        '<div class="passo" id="passo" role="status"></div>'
        '<div class="cenabox">%s%s</div>' % (PAISAGEM, pinos))


# ---------------------------------------------------------------- o celular
# Cada camada e um retangulo deitado em perspectiva. O data-parte e a ordem
# do item na lista do conteudo.py: tela, bateria, fios, vibracao, carcaca.
def _placa(parte, y, cor, borda, dentro="", w=150, h=250, x0=0, y0=0):
    m = "matrix(.8,.4,-.8,.4,200,%d)" % y
    r = 'x="%d" y="%d" width="%d" height="%d" rx="20"' % (x0, y0, w, h)
    return ('<g data-parte="%d"><g transform="%s"><rect %s fill="%s" stroke="%s" stroke-width="4"/></g>'
            '<g transform="%s"><rect %s fill="%s" stroke="%s" stroke-width="4"/>%s</g></g>'
            % (parte, m.replace(",%d)" % y, ",%d)" % (y + 11)), r, borda, T, m, r, cor, T, dentro))


def _r(x, y, w, h, cor, rx=4, linha=2.5):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="%g"/>' % (
        x, y, w, h, rx, cor, T, linha)


CELULAR = (
    '<svg viewBox="0 0 370 470" class="dsvg" aria-hidden="true">'
    + _placa(4, 292, "#D8CDBB", "#A3937C",
             _r(14, 14, 122, 222, "#C6B79F", 12) + '<circle cx="38" cy="40" r="13" fill="#4A4238" stroke="%s" stroke-width="3"/>' % T)
    + _placa(1, 214, "#3E4650", "#23282E",
             _r(14, 12, 92, 128, "#59636F", 6, 2) + '<path d="M66,34 L44,80 H60 L52,120 L82,68 H64 Z" fill="#F2B632"/>',
             w=120, h=152, x0=15, y0=14)
    + _placa(3, 214, "#C7CCD2", "#8D959E",
             '<circle cx="75" cy="211" r="19" fill="#E9ECEF" stroke="%s" stroke-width="3"/>'
             '<circle cx="75" cy="211" r="6" fill="#C94A14"/>' % T,
             w=120, h=60, x0=15, y0=181)
    + _placa(2, 122, "#1F7A5E", "#12503D",
             '<path d="M20,70 H60 V120 M130,60 H100 V120 M30,220 V170 H52 M120,220 V180 H98 M75,170 V225" '
             'fill="none" stroke="#F2C14E" stroke-width="4"/>'
             + _r(48, 116, 54, 54, "#2B2A2E") + _r(24, 26, 40, 34, "#C7CCD2") + _r(84, 22, 44, 30, "#2B2A2E")
             + _r(104, 196, 26, 30, "#C94A14"))
    + _placa(0, 16, "#A9D8E4", "#5E9FB2",
             _r(12, 26, 126, 200, "#D9F0F3", 8)
             + "".join(_r(24 + 38 * c, 44 + 42 * l, 26, 26, k, 7, 2) for (c, l, k) in (
                 (0, 0, "#C94A14"), (1, 0, "#1F7A5E"), (2, 0, "#3C50A0"),
                 (0, 1, "#F2B632"), (1, 1, "#A98BC9"), (2, 1, "#1F7A5E")))
             + '<path d="M22,206 L128,140 M22,180 L90,138" stroke="#fff" stroke-width="7" opacity=".75"/>')
    + '</svg>')


# ---------------------------------------------------------------- a casa
# partes: telhado, paredes, piso, canos e fiacao, pia e vaso, tinta
def _casa():
    telhas = "".join(
        '<path d="M%d,%d q9,13 18,0" />' % (x, y)
        for y, ini, fim in ((62, 182, 244), (82, 150, 276), (102, 116, 308), (122, 82, 340))
        for x in range(ini, fim, 18))
    tijolos = "".join(
        '<path d="M%d,%d h20 v10 h-20 z"/>' % (x, y)
        for y in (150, 182, 214, 246, 278) for x in (42, 366)) + "".join(
        '<path d="M%d,%d h20 v10 h-20 z"/>' % (x, y)
        for y in (166, 198, 230, 262) for x in (42, 366))
    s = 'stroke="%s" stroke-width="3.5" stroke-linejoin="round"' % T
    return (
        '<svg viewBox="0 0 430 360" class="dsvg dcasa" aria-hidden="true">'
        '<rect x="0" y="318" width="430" height="42" fill="#8A6B43"/><rect x="0" y="312" width="430" height="10" fill="#4F8A3E"/>'
        # paredes de tijolo e laje
        '<g data-parte="1"><rect x="38" y="136" width="354" height="176" fill="#D98A62" ' + s + '/>'
        '<g fill="#C06F48" stroke="#8F4C2C" stroke-width="1.5">' + tijolos + '</g>'
        '<rect x="30" y="130" width="370" height="16" fill="#BDB4A4" ' + s + '/></g>'
        # tinta: as paredes de dentro
        '<g data-parte="5"><rect x="64" y="146" width="150" height="142" fill="#F2C95F" ' + s + '/>'
        '<rect x="224" y="146" width="142" height="142" fill="#BFE0DD" ' + s + '/>'
        '<rect x="84" y="176" width="56" height="50" fill="#9FD0E2" ' + s + '/>'
        '<path d="M112,176 v50 M84,201 h56" stroke="' + T + '" stroke-width="3"/>'
        '<path d="M150,288 v-62 h44 v62" fill="#8A5F0E" ' + s + '/><circle cx="185" cy="258" r="4" fill="' + T + '"/></g>'
        # telhado
        '<g data-parte="0"><path d="M215,26 L418,136 L12,136 Z" fill="#B4482A" ' + s + '/>'
        '<path d="M215,26 L418,136 L300,136 Z" fill="' + T + '" opacity=".17"/>'
        '<g fill="none" stroke="#7E2C15" stroke-width="3" stroke-linecap="round">' + telhas + '</g></g>'
        # piso
        '<g data-parte="2"><rect x="38" y="288" width="354" height="24" fill="#E9E3D6" ' + s + '/>'
        '<path d="M82,288 v24 M126,288 v24 M170,288 v24 M214,288 v24 M258,288 v24 M302,288 v24 M346,288 v24" stroke="' + T + '" stroke-width="2.5"/>'
        '<path d="M82,290 h44 v20 h-44 z M170,290 h44 v20 h-44 z M258,290 h44 v20 h-44 z M346,290 h44 v20 h-44 z" fill="#8E99A3"/></g>'
        # canos e fios
        '<g data-parte="3" fill="none" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M356,146 V262 H344 M356,212 H296" stroke="' + T + '" stroke-width="13"/>'
        '<path d="M356,146 V262 H344 M356,212 H296" stroke="#D08A4E" stroke-width="7"/>'
        '<path d="M172,146 V172" stroke="' + T + '" stroke-width="4"/>'
        '<circle cx="172" cy="184" r="13" fill="#FFF3B0" stroke="' + T + '" stroke-width="3.5"/></g>'
        # pia e vaso
        '<g data-parte="4" fill="#fff" ' + s + '>'
        '<path d="M242,222 h58 q-3,24 -22,24 h-14 q-19,0 -22,-24 z"/><path d="M264,246 h14 l4,42 h-22 z"/>'
        '<path d="M270,222 v-14 h16" fill="none" stroke-width="6"/>'
        '<rect x="334" y="226" width="22" height="34" rx="4"/><path d="M308,254 h44 q0,20 -16,22 l4,12 h-24 l3,-12 q-11,-6 -11,-22 z"/></g>'
        '</svg>')


CASA = _casa()
