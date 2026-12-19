# -*- coding: utf-8 -*-
"""Gera o livreto A5 'Cacador de Pedras' em HTML, pronto para virar PDF."""
import random, html, os
from pedras import PEDRAS, MIN, RMG, RSD, RMT

TINTA = "#241F1A"
ST = ' stroke="%s" stroke-width="3" stroke-linejoin="round" ' % TINTA
ST2 = ' stroke="%s" stroke-width="2" ' % TINTA
BLOB = "M26,96 L18,56 L44,22 L96,14 L150,26 L168,66 L158,112 L120,132 L58,128 Z"


# ------------------------------------------------------------ desenhos das pedras
def art(kind, c1, c2, seed=1):
    cs = c2.split("|")
    o = '<svg viewBox="0 0 186 146" class="art" xmlns="http://www.w3.org/2000/svg">'
    cp = 'cp%d' % seed

    if kind == "cristal":                     # prisma de seis lados com ponta
        o += ('<polygon points="93,6 122,26 122,36 64,36 64,26" fill="%s"%s/>'
              '<polygon points="64,36 122,36 122,134 64,134" fill="%s"%s/>'
              '<polygon points="122,36 146,54 146,126 122,134" fill="%s"%s/>'
              '<polygon points="93,6 122,26 122,36 93,36" fill="%s" opacity=".45"/>'
              '<polygon points="122,36 146,54 146,126 122,134" fill="%s" opacity=".35"/>'
              '<path d="M93,6 L93,36" fill="none"%s opacity=".6"/>'
              % (c1, ST, c1, ST, cs[0], ST, cs[0], TINTA, ST2))

    elif kind == "drusa":                     # muitos cristais em pe sobre uma base
        o += '<polygon points="16,118 170,110 162,138 24,140" fill="%s"%s/>' % (cs[0], ST)
        for x, h, w in ((28, 62, 16), (52, 36, 14), (74, 74, 18), (100, 48, 16),
                        (124, 84, 17), (148, 54, 15)):
            t = 120 - h
            o += ('<polygon points="%d,%d %d,%d %d,%d %d,120 %d,120" fill="%s"%s/>'
                  % (x + w // 2, t, x + w, t + 14, x + w, 120, x, x, c1, ST2))
            o += ('<path d="M%d,%d L%d,%d" fill="none"%s opacity=".5"/>'
                  % (x + w // 2, t, x + w // 2, 120, ST2))
        o += '<polygon points="16,118 170,110 162,138 24,140" fill="none"%s/>' % ST

    elif kind == "romboedro":                 # cubo torto, do jeito que a calcita quebra
        o += ('<polygon points="60,14 146,30 126,60 40,44" fill="%s"%s/>'
              '<polygon points="40,44 126,60 126,124 40,108" fill="%s"%s/>'
              '<polygon points="126,60 146,30 146,94 126,124" fill="%s"%s/>'
              % (cs[0], ST, c1, ST, cs[0], ST))

    elif kind == "bloco":                     # bloco com degraus
        o += ('<polygon points="38,44 62,20 154,20 130,44" fill="%s"%s/>'
              '<polygon points="38,44 130,44 130,126 38,126" fill="%s"%s/>'
              '<polygon points="130,44 154,20 154,102 130,126" fill="%s"%s/>'
              '<path d="M38,88 L130,88 M84,44 L84,126" fill="none"%s opacity=".35"/>'
              % (cs[0], ST, c1, ST, cs[0], ST, ST2))

    elif kind == "lamina":                    # lamina comprida e chata
        o += ('<polygon points="66,10 104,18 118,130 82,136" fill="%s"%s/>'
              '<polygon points="104,18 122,26 136,134 118,130" fill="%s"%s/>'
              '<path d="M80,20 L96,132 M90,16 L106,130" fill="none"%s opacity=".4"/>'
              % (c1, ST, cs[0], ST, ST2))

    elif kind == "lasca":                     # lasca de vidro vulcanico
        o += ('<path d="M28,92 L60,18 L140,30 L164,86 L116,134 L50,126 Z" fill="%s"%s/>'
              '<g fill="none" stroke="%s" stroke-width="2" opacity=".55">'
              '<path d="M60,34 C92,46 108,72 102,112"/>'
              '<path d="M78,26 C116,42 132,74 124,120"/>'
              '<path d="M44,56 C70,64 82,84 80,118"/></g>'
              % (c1, ST, cs[0]))

    elif kind == "folhas":                    # folhas finas empilhadas
        o += '<g%s>' % ST
        for i, y in enumerate((100, 84, 68, 52, 36)):
            o += ('<polygon points="22,%d 96,%d 164,%d 88,%d" fill="%s"/>'
                  % (y + 18, y, y + 10, y + 28, c1 if i % 2 == 0 else cs[0]))
        o += '</g>'

    elif kind == "agulhas":                   # cristais compridos lado a lado
        o += '<g%s>' % ST2
        for x, t in ((30, 26), (58, 12), (90, 20), (122, 32), (150, 48)):
            o += ('<polygon points="%d,134 %d,%d %d,%d %d,134" fill="%s"/>'
                  % (x, x + 5, t, x + 16, t + 8, x + 21, c1))
            o += ('<path d="M%d,%d L%d,134" fill="none" stroke="%s" stroke-width="1.6" '
                  'opacity=".45"/>' % (x + 10, t + 4, x + 10, cs[0]))
        o += '</g>'

    elif kind == "massa":
        o += '<path d="%s" fill="%s"%s/>' % (BLOB, c1, ST)
        o += ('<path d="M44,22 L72,70 L158,112 M72,70 L18,56" fill="none" stroke="%s" '
              'stroke-width="2" opacity=".45"/>' % cs[0])

    elif kind == "graos":                     # rocha com graos visiveis
        o += '<path d="%s" fill="%s"%s/>' % (BLOB, c1, ST)
        rnd = random.Random(seed)
        o += '<clipPath id="%s"><path d="%s"/></clipPath><g clip-path="url(#%s)">' % (cp, BLOB, cp)
        for _ in range(46):
            x, y = rnd.uniform(18, 170), rnd.uniform(16, 130)
            w = rnd.uniform(8, 15)
            o += ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s" '
                  'transform="rotate(%.0f %.1f %.1f)" stroke="%s" stroke-width="1.1"/>'
                  % (x, y, w, w * .62, w * .25, rnd.choice(cs), rnd.uniform(0, 180), x, y, TINTA))
        o += '</g><path d="%s" fill="none"%s/>' % (BLOB, ST)

    elif kind == "bandas":                    # faixas tortas atravessando a pedra
        o += '<clipPath id="%s"><path d="%s"/></clipPath>' % (cp, BLOB)
        o += '<path d="%s" fill="%s"/>' % (BLOB, c1)
        o += '<g clip-path="url(#%s)">' % cp
        for i, y in enumerate(range(2, 142, 15)):
            o += ('<path d="M8,%d C58,%d 124,%d 182,%d L182,%d C124,%d 58,%d 8,%d Z" fill="%s"/>'
                  % (y, y - 10, y + 12, y - 4, y + 9, y + 3, y + 23, y + 8, cs[i % len(cs)]))
        o += '</g><path d="%s" fill="none"%s/>' % (BLOB, ST)

    elif kind == "aneis":                     # aneis um dentro do outro, como a agata
        o += '<clipPath id="%s"><path d="%s"/></clipPath>' % (cp, BLOB)
        o += '<path d="%s" fill="%s"/>' % (BLOB, c1)
        o += '<g clip-path="url(#%s)" stroke="%s" stroke-width="1.5">' % (cp, TINTA)
        for i, k in enumerate(range(9, 0, -1)):
            o += ('<ellipse cx="96" cy="72" rx="%.1f" ry="%.1f" fill="%s"/>'
                  % (k * 10.5, k * 7.6, cs[i % len(cs)]))
        o += '</g><path d="%s" fill="none"%s/>' % (BLOB, ST)

    elif kind == "camadas":                   # camadas retas empilhadas
        o += '<clipPath id="%s"><path d="%s"/></clipPath>' % (cp, BLOB)
        o += '<path d="%s" fill="%s"/>' % (BLOB, c1)
        o += '<g clip-path="url(#%s)" stroke="%s" stroke-width="1.4">' % (cp, TINTA)
        for i, y in enumerate(range(8, 142, 15)):
            o += '<rect x="6" y="%d" width="180" height="15" fill="%s"/>' % (y, cs[i % len(cs)])
        o += '</g><path d="%s" fill="none"%s/>' % (BLOB, ST)

    elif kind == "placas":                    # placas lisas, uma sobre a outra
        o += '<g%s>' % ST
        for i, y in enumerate((112, 88, 64, 40)):
            o += ('<polygon points="16,%d 150,%d 170,%d 36,%d" fill="%s"/>'
                  % (y, y - 16, y, y + 18, c1 if i % 2 else cs[0]))
        o += '</g>'

    elif kind == "veios":                     # veios atravessando a pedra
        o += '<path d="%s" fill="%s"%s/>' % (BLOB, c1, ST)
        o += ('<g fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".9">'
              '<path d="M24,70 C60,54 78,94 112,74 C134,62 148,82 162,74"/>'
              '<path d="M34,106 C62,98 84,116 118,106"/>'
              '<path d="M52,32 C78,44 96,28 124,40"/></g>' % cs[0])
    o += '</svg>'
    return o


# ------------------------------------------------------------ icones dos passos
def ico(inner):
    return ('<svg viewBox="0 0 92 92" class="stv" xmlns="http://www.w3.org/2000/svg">'
            '<circle cx="46" cy="46" r="41" fill="#F8F4EA" stroke="%s" stroke-width="3.5"/>'
            '%s</svg>' % (TINTA, inner))


T = TINTA

# magma quente: cone vulcanico com brilho, lava escorrendo e fumaca
I_MAGMA = ico(
    '<defs>'
    '<radialGradient id="gMgG"><stop offset="0" stop-color="#FFE08A" stop-opacity=".95"/>'
    '<stop offset="1" stop-color="#FF9A2E" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="gMgC" x1="0" y1="0" x2="1" y2="0">'
    '<stop offset="0" stop-color="#6B5340"/><stop offset=".42" stop-color="#8A6B50"/>'
    '<stop offset="1" stop-color="#3F3027"/></linearGradient>'
    '<linearGradient id="gMgL" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#FFF3B0"/><stop offset=".4" stop-color="#FFA52B"/>'
    '<stop offset="1" stop-color="#C62F0B"/></linearGradient></defs>'
    '<g opacity=".5" fill="#9A9288"><ellipse cx="41" cy="19" rx="7" ry="5.5"/>'
    '<ellipse cx="52" cy="14" rx="5.5" ry="4.4"/><ellipse cx="44" cy="9" rx="4" ry="3.2"/></g>'
    '<circle cx="46" cy="33" r="22" fill="url(#gMgG)"/>'
    '<path d="M13,74 L35,31 L57,31 L79,74 Z" fill="url(#gMgC)" stroke="{T}" stroke-width="3" '
    'stroke-linejoin="round"/>'
    '<path d="M38,33 C36,43 43,48 39,58 C37,65 41,69 40,74" fill="none" stroke="url(#gMgL)" '
    'stroke-width="5.5" stroke-linecap="round"/>'
    '<path d="M54,33 C57,41 52,47 56,55 C59,62 56,69 57,74" fill="none" stroke="url(#gMgL)" '
    'stroke-width="4" stroke-linecap="round"/>'
    '<ellipse cx="46" cy="31" rx="11.5" ry="4.2" fill="url(#gMgL)" stroke="{T}" stroke-width="2.4"/>'
    '<path d="M24,62 L33,47 M63,51 L71,64" fill="none" stroke="{T}" stroke-width="1.6" '
    'opacity=".3"/>'.replace("{T}", TINTA))

# esfria: a casca escura vai se formando por cima e a lava fica nas frestas
I_ESFRIA = ico(
    '<defs>'
    '<linearGradient id="gEsL" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#FFE48C"/><stop offset=".45" stop-color="#FF9A26"/>'
    '<stop offset="1" stop-color="#D23A0C"/></linearGradient>'
    '<linearGradient id="gEsC" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#5E524A"/><stop offset="1" stop-color="#2F2823"/></linearGradient>'
    '<clipPath id="cEs"><path d="M18,57 C14,43 25,31 42,30 C60,29 77,37 78,51 C79,63 64,71 45,71 '
    'C30,71 21,67 18,57 Z"/></clipPath></defs>'
    '<g fill="none" stroke="#C7A98F" stroke-width="2.6" stroke-linecap="round" opacity=".8">'
    '<path d="M28,24 C32,19 24,16 28,11"/><path d="M45,21 C49,16 41,13 45,8"/>'
    '<path d="M62,24 C66,19 58,16 62,11"/></g>'
    '<path d="M18,57 C14,43 25,31 42,30 C60,29 77,37 78,51 C79,63 64,71 45,71 C30,71 21,67 18,57 Z" '
    'fill="url(#gEsL)"/>'
    '<g clip-path="url(#cEs)" fill="url(#gEsC)">'
    '<polygon points="13,55 30,31 48,33 46,52 27,61"/>'
    '<polygon points="33,28 55,27 60,43 47,53"/>'
    '<polygon points="61,30 81,40 77,54 60,47"/>'
    '<polygon points="29,63 47,54 56,60 51,75 32,74"/>'
    '<polygon points="59,51 78,52 82,60 66,74 55,68"/></g>'
    '<path d="M18,57 C14,43 25,31 42,30 C60,29 77,37 78,51 C79,63 64,71 45,71 C30,71 21,67 18,57 Z" '
    'fill="none" stroke="{T}" stroke-width="3"/>'.replace("{T}", TINTA))

# vira cristais: grupo de cristais de quartzo com pontas e faces
I_CRISTAIS = ico(
    '<defs>'
    '<linearGradient id="gCrA" x1="0" y1="0" x2="1" y2="0">'
    '<stop offset="0" stop-color="#F4F8FB"/><stop offset="1" stop-color="#C9D8E4"/></linearGradient>'
    '<linearGradient id="gCrB" x1="0" y1="0" x2="1" y2="0">'
    '<stop offset="0" stop-color="#A6BBCE"/><stop offset="1" stop-color="#7C94AB"/></linearGradient>'
    '<linearGradient id="gCrC" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#EAF1F6"/><stop offset="1" stop-color="#B4C6D5"/></linearGradient>'
    '</defs>'
    '<path d="M13,74 C22,66 34,71 46,69 C58,67 70,70 79,74 Z" fill="#B0A594" stroke="{T}" '
    'stroke-width="2.6" stroke-linejoin="round"/>'
    '<g stroke="{T}" stroke-width="2.3" stroke-linejoin="round">'
    '<polygon points="19,47 26,43 26,72 19,70" fill="url(#gCrA)"/>'
    '<polygon points="26,43 33,47 33,70 26,72" fill="url(#gCrB)"/>'
    '<polygon points="26,33 19,47 26,43" fill="url(#gCrC)"/>'
    '<polygon points="26,33 33,47 26,43" fill="url(#gCrB)"/>'
    '<polygon points="57,46 65,41 65,71 57,68" fill="url(#gCrA)"/>'
    '<polygon points="65,41 73,46 73,68 65,71" fill="url(#gCrB)"/>'
    '<polygon points="65,30 57,46 65,41" fill="url(#gCrC)"/>'
    '<polygon points="65,30 73,46 65,41" fill="url(#gCrB)"/>'
    '<polygon points="34,36 45,30 45,76 34,72" fill="url(#gCrA)"/>'
    '<polygon points="45,30 56,36 56,72 45,76" fill="url(#gCrB)"/>'
    '<polygon points="45,17 34,36 45,30" fill="url(#gCrC)"/>'
    '<polygon points="45,17 56,36 45,30" fill="url(#gCrB)"/></g>'
    '<path d="M38,40 L38,69" stroke="#FFFFFF" stroke-width="2.2" opacity=".6" '
    'stroke-linecap="round"/>'.replace("{T}", TINTA))

# pedacos soltos: lascas com face de cima clara e sombra no chao
I_PEDACOS = ico(
    '<defs>'
    '<linearGradient id="gPdA" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#E2CFA4"/><stop offset="1" stop-color="#AE8C56"/></linearGradient>'
    '<linearGradient id="gPdB" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#CDB68A"/><stop offset="1" stop-color="#937446"/></linearGradient>'
    '</defs>'
    '<ellipse cx="46" cy="74" rx="29" ry="4.5" fill="#241F1A" opacity=".12"/>'
    '<g stroke="{T}" stroke-width="2.4" stroke-linejoin="round">'
    '<polygon points="18,36 32,27 43,37 36,49 22,46" fill="url(#gPdA)"/>'
    '<polygon points="50,25 68,29 73,43 59,49 47,38" fill="url(#gPdB)"/>'
    '<polygon points="23,53 40,50 47,64 32,71 21,62" fill="url(#gPdB)"/>'
    '<polygon points="55,54 71,56 73,68 59,71 50,63" fill="url(#gPdA)"/></g>'
    '<g fill="#FFFFFF" opacity=".34">'
    '<polygon points="18,36 32,27 35,33 22,40"/><polygon points="50,25 68,29 66,36 52,33"/>'
    '<polygon points="23,53 40,50 40,57 26,59"/><polygon points="55,54 71,56 69,62 57,61"/></g>'
    .replace("{T}", TINTA))

# empilham: graos caindo na agua e formando camadas no fundo
I_EMPILHAM = ico(
    '<defs><linearGradient id="gEmW" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#BBD7E8" stop-opacity=".95"/>'
    '<stop offset="1" stop-color="#8FB8D0" stop-opacity=".2"/></linearGradient></defs>'
    '<path d="M9,27 C18,21 27,33 36,27 C45,21 54,33 63,27 C71,22 78,27 84,25 L84,50 L9,50 Z" '
    'fill="url(#gEmW)"/>'
    '<path d="M9,27 C18,21 27,33 36,27 C45,21 54,33 63,27 C71,22 78,27 84,25" fill="none" '
    'stroke="#5E87A8" stroke-width="2.6" stroke-linecap="round"/>'
    '<g fill="#8A6B43"><circle cx="30" cy="37" r="2.4"/><circle cx="45" cy="32" r="2"/>'
    '<circle cx="57" cy="39" r="2.6"/><circle cx="38" cy="45" r="1.8"/>'
    '<circle cx="65" cy="33" r="1.8"/></g>'
    '<g stroke="{T}" stroke-width="2.4" stroke-linejoin="round">'
    '<path d="M11,66 C28,62 62,70 81,64 L81,80 L11,80 Z" fill="#7E6038"/>'
    '<path d="M11,58 C28,54 62,62 81,56 L81,64 C62,70 28,62 11,66 Z" fill="#DCC79C"/>'
    '<path d="M11,50 C28,46 62,54 81,48 L81,56 C62,62 28,54 11,58 Z" fill="#A8864F"/></g>'
    '<g fill="#241F1A" opacity=".2"><circle cx="24" cy="72" r="1.5"/><circle cx="40" cy="74" r="1.3"/>'
    '<circle cx="60" cy="71" r="1.5"/></g>'.replace("{T}", TINTA))

# o peso cola: um bloco pesado prensando as camadas
I_PESO = ico(
    '<defs><linearGradient id="gPsB" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#746757"/><stop offset="1" stop-color="#3E372F"/></linearGradient>'
    '</defs>'
    '<path d="M15,11 L77,11 L70,31 L22,31 Z" fill="url(#gPsB)" stroke="{T}" stroke-width="3" '
    'stroke-linejoin="round"/>'
    '<path d="M15,11 L77,11 L75,16 L17,16 Z" fill="#FFFFFF" opacity=".18"/>'
    '<g stroke="{T}" stroke-width="2.4" stroke-linejoin="round">'
    '<rect x="16" y="46" width="60" height="9" fill="#DCC79C"/>'
    '<rect x="16" y="55" width="60" height="7" fill="#A8864F"/>'
    '<rect x="16" y="62" width="60" height="6" fill="#DCC79C"/>'
    '<rect x="16" y="68" width="60" height="5" fill="#7E6038"/></g>'
    '<g stroke="#C94A14" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none">'
    '<path d="M32,33 L32,41"/><path d="M26,36 L32,43 L38,36"/>'
    '<path d="M60,33 L60,41"/><path d="M54,36 L60,43 L66,36"/></g>'.replace("{T}", TINTA))

# rocha antiga: um bloco de pedra com faces e sombra
I_ROCHA = ico(
    '<defs><linearGradient id="gRk" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#D3CABA"/><stop offset="1" stop-color="#998E7D"/></linearGradient>'
    '</defs>'
    '<ellipse cx="46" cy="74" rx="27" ry="4.5" fill="#241F1A" opacity=".12"/>'
    '<path d="M20,62 L15,40 L32,22 L58,18 L76,34 L72,62 L50,72 L28,70 Z" fill="url(#gRk)" '
    'stroke="{T}" stroke-width="3" stroke-linejoin="round"/>'
    '<polygon points="32,22 58,18 46,42 24,38" fill="#FFFFFF" opacity=".3"/>'
    '<polygon points="46,42 76,34 72,62 50,72" fill="#241F1A" opacity=".16"/>'
    '<path d="M32,22 L46,42 L50,72 M46,42 L15,40 M46,42 L76,34" fill="none" stroke="{T}" '
    'stroke-width="1.8" opacity=".4"/>'
    '<g fill="#6E6457" opacity=".45"><circle cx="34" cy="52" r="2"/><circle cx="42" cy="61" r="1.6"/>'
    '<circle cx="60" cy="50" r="1.8"/><circle cx="27" cy="47" r="1.4"/></g>'.replace("{T}", TINTA))

# calor + pressao: a rocha espremida entre duas placas, no calor
I_APERTO = ico(
    '<defs>'
    '<radialGradient id="gApH"><stop offset="0" stop-color="#FF9A2E" stop-opacity=".5"/>'
    '<stop offset="1" stop-color="#FF9A2E" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="gApR" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0" stop-color="#CCC2B1"/><stop offset="1" stop-color="#8A8071"/></linearGradient>'
    '</defs>'
    '<circle cx="46" cy="46" r="31" fill="url(#gApH)"/>'
    '<g fill="#4A4036" stroke="{T}" stroke-width="2.6" stroke-linejoin="round">'
    '<path d="M7,28 L25,34 L25,58 L7,64 Z"/><path d="M85,28 L67,34 L67,58 L85,64 Z"/></g>'
    '<path d="M29,57 L27,40 L41,31 L59,34 L65,50 L55,61 L39,61 Z" fill="url(#gApR)" stroke="{T}" '
    'stroke-width="3" stroke-linejoin="round"/>'
    '<polygon points="41,31 59,34 48,46 32,44" fill="#FFFFFF" opacity=".26"/>'
    '<g stroke="#C94A14" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" '
    'fill="none"><path d="M13,46 L24,46"/><path d="M19,41 L24,46 L19,51"/>'
    '<path d="M79,46 L68,46"/><path d="M73,41 L68,46 L73,51"/></g>'
    '<g fill="none" stroke="#E8762F" stroke-width="2.4" stroke-linecap="round" opacity=".8">'
    '<path d="M36,20 C40,15 44,23 48,18"/><path d="M52,20 C56,15 60,23 64,18"/>'
    '<path d="M36,74 C40,69 44,77 48,72"/><path d="M52,74 C56,69 60,77 64,72"/></g>'
    .replace("{T}", TINTA))

# ganha listras: a rocha sai com faixas claras e escuras dobradas
I_LISTRAS = ico(
    '<defs><clipPath id="cLs"><path d="M20,60 L16,38 L32,22 L58,18 L76,34 L72,60 L50,72 '
    'L28,70 Z"/></clipPath></defs>'
    '<ellipse cx="46" cy="75" rx="26" ry="4.5" fill="#241F1A" opacity=".12"/>'
    '<path d="M20,60 L16,38 L32,22 L58,18 L76,34 L72,60 L50,72 L28,70 Z" fill="#E8E2D6"/>'
    '<g clip-path="url(#cLs)">'
    '<path d="M4,22 C26,33 52,11 90,21 L90,32 C52,22 26,44 4,33 Z" fill="#2E3F86"/>'
    '<path d="M4,38 C26,49 52,27 90,37 L90,45 C52,35 26,57 4,46 Z" fill="#96A3D2"/>'
    '<path d="M4,52 C26,63 52,41 90,51 L90,61 C52,51 26,73 4,62 Z" fill="#2E3F86"/>'
    '<path d="M4,67 C26,78 52,56 90,66 L90,82 L4,82 Z" fill="#C6CCE4"/>'
    '<rect x="47" y="0" width="45" height="92" fill="#241F1A" opacity=".15"/></g>'
    '<path d="M20,60 L16,38 L32,22 L58,18 L76,34 L72,60 L50,72 L28,70 Z" fill="none" '
    'stroke="{T}" stroke-width="3" stroke-linejoin="round"/>'.replace("{T}", TINTA))


# ------------------------------------------------------------ logo: a pedra
# Silhueta arredondada com tres faces, no espirito do icone "stone" do Lucide.
PEDRA_D = ("M11.264 2.205A4 4 0 0 0 6.42 4.211l-4 8a4 4 0 0 0 1.359 5.117l6 4a4 4 0 0 0 "
           "4.438 0l6-4a4 4 0 0 0 1.576-4.592l-2-6a4 4 0 0 0-2.53-2.53z")
PEDRA_FACES = "M11.99 22 14 12l7.822 3.184M14 12 8.47 2.302"


def pedra(uid, x, y, esc, claro, meio, escuro, giro=0, linha=3.4, espelho=False):
    """Uma pedra do logo. x,y e o canto de cima; esc multiplica o desenho de 24x24."""
    lw = linha / esc
    vira = " translate(24,0) scale(-1,1)" if espelho else ""
    return (
        '<g transform="translate(%g,%g) scale(%g) rotate(%g 12 12)%s">'
        '<defs><clipPath id="pc%s"><path d="%s"/></clipPath></defs>'
        '<path d="%s" fill="%s"/>'
        '<g clip-path="url(#pc%s)">'
        '<polygon points="14,12 8.47,2.302 0,-14 -16,-14 -16,36 12,36 11.99,22" fill="%s"/>'
        '<polygon points="14,12 11.99,22 12,36 38,36 38,15 21.822,15.184" fill="%s"/></g>'
        '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>'
        '<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linecap="round" '
        'stroke-linejoin="round"/></g>'
        % (x, y, esc, giro, vira, uid, PEDRA_D, PEDRA_D, claro, uid, escuro, meio,
           PEDRA_D, TINTA, lw, PEDRA_FACES, TINTA, lw))


# as tres pedras da capa: a grande no meio, uma laranja e uma azul atras
LOGO_CAPA = (
    '<svg viewBox="0 0 240 200" class="cv-art" xmlns="http://www.w3.org/2000/svg">'
    + pedra("cl", 4, 100, 3.6, "#E05A1E", "#C94A14", "#9E3A0F", giro=-14, espelho=True)
    + pedra("cz", 148, 96, 3.9, "#4A60B8", "#3C50A0", "#2B3B7D", giro=13)
    + pedra("cm", 49, 10, 5.9, "#F3EADA", "#DCCCAE", "#C2AE89")
    + '</svg>')

LOGO_TOPO = ('<svg viewBox="0 0 24 24" class="logo" aria-hidden="true">'
             + pedra("tp", 0, 0, 1, "#F3EADA", "#DCCCAE", "#C2AE89", linha=1.7)
             + '</svg>')


# ------------------------------------------------------------ paginas
P = []
NUM = {}


def page(cls, inner, numerar=True):
    P.append((cls, inner, numerar))
    return len(P)


def bullets(items, cor):
    o = '<ul class="curio">'
    for t in items:
        o += ('<li><svg viewBox="0 0 16 16" class="bu"><polygon points="8,1 15,8 8,15 1,8" '
              'fill="%s" stroke="%s" stroke-width="2"/></svg><span>%s</span></li>'
              % (cor, TINTA, html.escape(t)))
    return o + '</ul>'


CORES = {MIN: "#1F7A5E", RMG: "#C94A14", RSD: "#A8761A", RMT: "#3C50A0"}

# --- 1 capa
page("cover", """
<div class="cv-top">MANUAL DA COLEÇÃO</div>
<h1 class="cv-t">Caçador<br>de Pedras</h1>
""" + LOGO_CAPA + """
<p class="cv-sub">30 pedras, uma por página</p>
""", numerar=False)

SUM = page("plain", "@@SUMARIO@@", numerar=False)

# --- introducao
NUM["intro"] = page("plain", """
<h2 class="ph">Antes de começar</h2>
<div class="col">
  <p class="lead">Cada pedra do seu quadro é um pedaço do planeta. Algumas nasceram no fogo de um vulcão, outras se formaram no fundo do mar, e todas elas são muito mais velhas que qualquer pessoa que já viveu.</p>
  <div class="dual">
    <div class="box">
      <svg viewBox="0 0 120 92" class="mini" xmlns="http://www.w3.org/2000/svg">
        <polygon points="60,6 82,20 82,26 38,26 38,20" fill="#9FC7D9" stroke="#241F1A" stroke-width="3"/>
        <polygon points="38,26 82,26 82,84 38,84" fill="#BBDAE6" stroke="#241F1A" stroke-width="3"/>
        <polygon points="82,26 98,38 98,76 82,84" fill="#7FAFC4" stroke="#241F1A" stroke-width="3"/>
      </svg>
      <h3>Mineral</h3>
      <p>É um ingrediente puro: tem sempre a mesma receita e cresce sempre com a mesma forma.</p>
      <p class="eg">calcita · talco · mica</p>
    </div>
    <div class="box">
      <svg viewBox="0 0 120 92" class="mini" xmlns="http://www.w3.org/2000/svg">
        <path d="M16,64 L12,38 L30,18 L66,12 L100,22 L110,46 L104,76 L80,88 L38,86 Z" fill="#E3D9CB" stroke="#241F1A" stroke-width="3"/>
        <g stroke="#241F1A" stroke-width="1.5">
          <rect x="30" y="32" width="16" height="10" rx="2" fill="#8A8276" transform="rotate(20 38 37)"/>
          <rect x="58" y="26" width="18" height="11" rx="2" fill="#D9A8A0" transform="rotate(-14 67 32)"/>
          <rect x="44" y="56" width="20" height="12" rx="2" fill="#2F2C2A" transform="rotate(8 54 62)"/>
          <rect x="76" y="52" width="15" height="10" rx="2" fill="#8A8276" transform="rotate(-25 83 57)"/>
        </g>
      </svg>
      <h3>Rocha</h3>
      <p>É um bolo feito de vários minerais grudados. Olhando de perto, dá para distinguir os grãos de cada um.</p>
      <p class="eg">granito · basalto · gnaisse</p>
    </div>
  </div>
  <p class="note">No seu quadro há 18 minerais e 12 rochas, e as rochas aparecem separadas em três grupos, de acordo com o jeito como nasceram. É disso que tratam as próximas páginas.</p>
</div>
""")

# --- ciclo
NUM["ciclo"] = page("plain", """
<h2 class="ph">O ciclo das rochas</h2>
<p class="sub">Nenhuma rocha é para sempre. Ela sempre vira outra.</p>
<svg viewBox="0 0 460 390" class="wide" xmlns="http://www.w3.org/2000/svg">
  <defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#241F1A"/></marker></defs>
  <g stroke="#241F1A" stroke-width="3.5" fill="none" stroke-linecap="round">
    <path d="M176,66 H256" marker-end="url(#ar)"/>
    <path d="M372,112 V204" marker-end="url(#ar)"/>
    <path d="M264,258 H208" marker-end="url(#ar)"/>
    <path d="M112,204 V112" marker-end="url(#ar)"/>
  </g>
  <rect x="20" y="24" width="150" height="82" rx="14" fill="#C94A14" stroke="#241F1A" stroke-width="3.5"/>
  <text x="95" y="60" text-anchor="middle" class="nd">MAGMA</text>
  <text x="95" y="84" text-anchor="middle" class="ns" fill="#fff">pedra derretida</text>

  <rect x="268" y="24" width="172" height="82" rx="14" fill="#F8F4EA" stroke="#241F1A" stroke-width="3.5"/>
  <text x="354" y="60" text-anchor="middle" class="nd" style="fill:#241F1A">MAGMÁTICA</text>
  <text x="354" y="84" text-anchor="middle" class="ns" fill="#4A4238">esfriou e endureceu</text>

  <rect x="268" y="210" width="172" height="90" rx="14" fill="#A8761A" stroke="#241F1A" stroke-width="3.5"/>
  <text x="354" y="248" text-anchor="middle" class="nd">SEDIMENTAR</text>
  <text x="354" y="272" text-anchor="middle" class="ns" fill="#fff">virou pedacinhos</text>

  <rect x="20" y="210" width="184" height="90" rx="14" fill="#3C50A0" stroke="#241F1A" stroke-width="3.5"/>
  <text x="112" y="248" text-anchor="middle" class="nd">METAMÓRFICA</text>
  <text x="112" y="272" text-anchor="middle" class="ns" fill="#fff">foi apertada e cozida</text>

  <text x="216" y="50" text-anchor="middle" class="nl">esfria</text>
  <text x="358" y="140" text-anchor="end" class="nl">chuva,</text>
  <text x="358" y="160" text-anchor="end" class="nl">vento,</text>
  <text x="358" y="180" text-anchor="end" class="nl">tempo</text>
  <text x="236" y="238" text-anchor="middle" class="nl">afunda</text>
  <text x="236" y="286" text-anchor="middle" class="nl">esquenta</text>
  <text x="126" y="166" text-anchor="start" class="nl">derrete</text>
  <text x="230" y="356" text-anchor="middle" class="nf">A pedra na sua mão já foi outra coisa.</text>
  <text x="230" y="378" text-anchor="middle" class="nf">E um dia vai ser de novo.</text>
</svg>
""")


FORMAS = {
    "Mineral": '<circle cx="8" cy="8" r="6.4"/>',
    "Magmática": '<polygon points="8,1.4 14.9,13.9 1.1,13.9"/>',
    "Sedimentar": '<rect x="1.7" y="1.7" width="12.6" height="12.6" rx="1.8"/>',
    "Metamórfica": '<polygon points="8,1 15,8 8,15 1,8"/>',
}


def marca(chave, cor):
    """Forma propria de cada familia, para nao depender so da cor."""
    k = chave.replace("Rocha ", "").capitalize() if chave.startswith("Rocha ") else chave
    for nome, path in FORMAS.items():
        if nome.lower() == k.lower():
            return ('<svg viewBox="0 0 16 16" class="mk" aria-hidden="true" '
                    'style="--c:%s">%s</svg>' % (cor, path))
    return ""


def familia(nome, cor, frase, passos, linhas, exemplos):
    sv = ''
    for i, (ic, lb) in enumerate(passos):
        if i:
            sv += '<span class="ar">&rsaquo;</span>'
        sv += '<div class="st">%s<span>%s</span></div>' % (ic, lb)
    ex = "".join('<span class="tag">%s</span>' % e for e in exemplos)
    li = "".join('<div class="li"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in linhas)
    return page("plain", """
<div class="fambar" style="background:%s"><h2>%s%s</h2></div>
<p class="fphrase">%s</p>
<div class="stline">%s</div>
<div class="list">%s</div>
<div class="exrow"><span class="exlab">NO SEU QUADRO</span><div class="tags">%s</div></div>
""" % (cor, marca(nome, "#fff"), nome, frase, sv, li, ex))


NUM["mag"] = familia("Magmática", "#C94A14", "Nasce do fogo.", [
    (I_MAGMA, "magma quente"), (I_ESFRIA, "esfria"), (I_CRISTAIS, "vira cristais")], [
    ("No fundo da Terra:", "o magma esfria devagar, e os cristais têm tempo de crescer grandes. É por isso que você enxerga cada grão do granito."),
    ("Na superfície:", "a lava esfria de uma vez só, e os cristais ficam tão pequenos que a pedra parece lisa. É o caso do basalto."),
    ("Como reconhecer:", "os grãos ficam espalhados sem ordem nenhuma, sem formar listra nem camada."),
], ["obsidiana", "basalto", "granito"])

NUM["sed"] = familia("Sedimentar", "#A8761A", "Nasce de camadas.", [
    (I_PEDACOS, "pedaços soltos"), (I_EMPILHAM, "empilham"), (I_PESO, "o peso cola")], [
    ("Primeiro viaja:", "a chuva e os rios quebram as rochas e carregam os pedaços até o fundo de um lago ou do mar."),
    ("Depois empilha:", "cada enchente traz mais material e deixa uma camada nova por cima da anterior."),
    ("E por fim cola:", "o peso de tudo que se acumula em cima vai apertando o monte até ele endurecer e virar pedra."),
    ("Como reconhecer:", "a pedra tem camadas visíveis, uma linha em cima da outra."),
], ["calcário", "dolomito"])

NUM["met"] = familia("Metamórfica", "#3C50A0", "Nasce de um aperto.", [
    (I_ROCHA, "rocha antiga"), (I_APERTO, "calor + pressão"), (I_LISTRAS, "ganha listras")], [
    ("Nunca derrete:", "ela chega bem perto disso, mas para antes. Se derretesse, viraria magma de novo e a história recomeçaria."),
    ("O que vira o quê:", "calcário apertado se transforma em mármore, e arenito apertado se transforma em quartzito."),
    ("Como reconhecer:", "a pedra ganha listras, descasca em folhas ou fica com um brilho parecido com o da seda."),
], ["ardósia", "gnaisse", "mármore", "serpentinito", "quartzito", "esteatito"])

# --- mesma pedra, outro nome
NUM["mesma"] = page("plain", """
<h2 class="ph">A mesma pedra<br>com outro nome</h2>
<p class="sub">Sete pedras do seu quadro são o mesmo mineral: quartzo.</p>
<div class="fam7">
  <div class="f7"><span class="sw" style="background:#EDEFF2"></span>Quartzo incolor</div>
  <div class="f7"><span class="sw" style="background:#A98BC9"></span>Ametista</div>
  <div class="f7"><span class="sw" style="background:#EFD2D4"></span>Quartzo rosa</div>
  <div class="f7"><span class="sw" style="background:#9ED6B0"></span>Prásio</div>
  <div class="f7"><span class="sw" style="background:#B5651F"></span>Ágata</div>
  <div class="f7"><span class="sw" style="background:#C9961E"></span>Jaspe amarelo</div>
  <div class="f7"><span class="sw" style="background:#D8CFC0"></span>Jaspe zebra</div>
</div>
<p class="lead2">Todas elas têm a mesma receita, <b>SiO₂</b>, e a mesma dureza, <b>7</b>. O que muda de uma para a outra é o tamanho dos cristais e a sujeirinha que entrou junto enquanto a pedra crescia.</p>
<div class="list">
  <div class="li"><b>Cristal grande e limpo:</b><span>a pedra fica transparente, como o quartzo incolor.</span></div>
  <div class="li"><b>Cristal grande e sujo:</b><span>a pedra fica colorida e ainda deixa passar um pouco de luz, como a ametista.</span></div>
  <div class="li"><b>Cristal microscópico:</b><span>a pedra fica opaca, como a ágata e os dois jaspes.</span></div>
</div>
<p class="note">A mesma coisa acontece em outras pedras do quadro: a <b>calcita mel</b> e a <b>calcita laranja</b> são a mesma calcita, só que uma tem mais ferro. E o <b>talco</b> e o <b>esteatito</b> são o mesmo mineral, um em pedaço solto e o outro em bloco maciço.</p>
""")

# --- celular
NUM["cel"] = page("plain", """
<h2 class="ph">Dentro de um celular</h2>
<p class="sub">Mais de trinta minas diferentes para fazer um aparelho só.</p>
<div class="dev">
<svg viewBox="0 0 200 330" class="dsvg" xmlns="http://www.w3.org/2000/svg">
  <rect x="20" y="8" width="160" height="314" rx="24" fill="#F8F4EA" stroke="#241F1A" stroke-width="4"/>
  <rect x="34" y="36" width="132" height="226" rx="8" fill="#9FC7D9" stroke="#241F1A" stroke-width="3"/>
  <circle cx="100" cy="292" r="16" fill="#E9DCC3" stroke="#241F1A" stroke-width="3"/>
  <rect x="80" y="18" width="40" height="7" rx="3.5" fill="#241F1A"/>
  <g stroke="#241F1A" stroke-width="2.5">
    <rect x="48" y="50" width="104" height="58" rx="5" fill="#CFE3EC"/>
    <rect x="48" y="120" width="48" height="54" rx="5" fill="#E9DCC3"/>
    <rect x="104" y="120" width="48" height="54" rx="5" fill="#E9DCC3"/>
    <rect x="48" y="186" width="104" height="58" rx="5" fill="#CFE3EC"/>
  </g>
</svg>
<div class="devlist">
  <div class="dv"><b>Tela</b><span>índio e estanho fazem o toque funcionar. Alumínio, silício e potássio viram o vidro. Ítrio, európio e térbio dão as cores.</span></div>
  <div class="dv"><b>Bateria</b><span>lítio, cobalto, alumínio e carbono.</span></div>
  <div class="dv"><b>Fios e chips</b><span>cobre, prata, ouro, tântalo, silício e gálio.</span></div>
  <div class="dv"><b>Vibração</b><span>níquel, neodímio, disprósio e praseodímio.</span></div>
  <div class="dv"><b>Carcaça</b><span>carbono, magnésio, bromo e níquel.</span></div>
</div>
</div>
<p class="note">O silício dos chips vem do quartzo, o mesmo mineral de sete pedras do seu quadro.</p>
""")

# --- casa
NUM["casa"] = page("plain", """
<h2 class="ph">Dentro de uma casa</h2>
<p class="sub">Mais de vinte minas para construir uma casa.</p>
<div class="dev">
<svg viewBox="0 0 220 300" class="dsvg" xmlns="http://www.w3.org/2000/svg">
  <polygon points="110,14 206,86 14,86" fill="#B4543A" stroke="#241F1A" stroke-width="4"/>
  <rect x="28" y="86" width="164" height="150" fill="#F8F4EA" stroke="#241F1A" stroke-width="4"/>
  <rect x="28" y="236" width="164" height="22" fill="#CFC7B6" stroke="#241F1A" stroke-width="4"/>
  <rect x="48" y="112" width="52" height="46" fill="#9FC7D9" stroke="#241F1A" stroke-width="3"/>
  <path d="M74,112v46M48,135h52" stroke="#241F1A" stroke-width="2.5"/>
  <rect x="128" y="112" width="52" height="46" fill="#9FC7D9" stroke="#241F1A" stroke-width="3"/>
  <path d="M154,112v46M128,135h52" stroke="#241F1A" stroke-width="2.5"/>
  <rect x="88" y="178" width="46" height="58" fill="#A8761A" stroke="#241F1A" stroke-width="3"/>
  <circle cx="125" cy="208" r="4" fill="#241F1A"/>
  <path d="M46,258v30M174,258v30" stroke="#241F1A" stroke-width="4"/>
</svg>
<div class="devlist">
  <div class="dv"><b>Telhado</b><span>argila, calcário, areia e hematita.</span></div>
  <div class="dv"><b>Paredes e laje</b><span>areia, brita, calcário, argila e gipsita, que misturados viram o cimento e o concreto.</span></div>
  <div class="dv"><b>Piso e acabamento</b><span>granito, mármore, ardósia e quartzito, e as quatro estão no seu quadro.</span></div>
  <div class="dv"><b>Canos e fiação</b><span>a hematita vira ferro, a calcopirita vira cobre e a bauxita vira alumínio.</span></div>
  <div class="dv"><b>Pia e vaso</b><span>caulim, feldspato e argila, cozidos no forno.</span></div>
  <div class="dv"><b>Tinta</b><span>calcita, talco e rutilo, que é o branco de tudo.</span></div>
</div>
</div>
""")

# --- solo
NUM["solo"] = page("plain", """
<h2 class="ph">Quatrocentos anos</h2>
<p class="sub">É o tempo que a Terra leva para fazer 1 cm de solo.</p>
<div class="dev">
<svg viewBox="4 6 264 286" class="dsvg soilsvg" xmlns="http://www.w3.org/2000/svg">
  <g stroke="#241F1A" stroke-width="3.5">
    <rect x="14" y="20" width="132" height="40" fill="#4F4337"/>
    <rect x="14" y="60" width="132" height="54" fill="#7A6247"/>
    <rect x="14" y="114" width="132" height="70" fill="#A4652F"/>
    <rect x="14" y="184" width="132" height="94" fill="#8C8577"/>
  </g>
  <g class="hz">
    <text x="28" y="48">O</text><text x="28" y="95">A</text><text x="28" y="157">B</text><text x="28" y="240">C</text>
  </g>
  <g class="hl">
    <text x="156" y="46">folhas caídas</text>
    <text x="156" y="93">terra viva</text>
    <text x="156" y="155">argila e ferro</text>
    <text x="156" y="236">a rocha</text>
    <text x="156" y="256">quebrando</text>
  </g>
  <g fill="#6F6657" stroke="#241F1A" stroke-width="2.5">
    <polygon points="38,214 60,208 66,232 40,236"/>
    <polygon points="82,242 110,236 114,260 86,266"/>
    <polygon points="110,198 134,204 130,226 108,220"/>
  </g>
  <path d="M58,20c0-12 12-16 18-10 6-8 18-4 16,10z" fill="#3F8F4F" stroke="#241F1A" stroke-width="2.5"/>
</svg>
<div class="devlist">
  <div class="dv"><b>Quem faz</b><span>a chuva, o gelo, o vento e o sol vão rachando a rocha um tiquinho por vez.</span></div>
  <div class="dv"><b>Quem ajuda</b><span>raízes, fungos, bactérias, minhocas, formigas e cupins terminam o serviço, quebrando os pedaços e misturando tudo.</span></div>
  <div class="dv"><b>A conta</b><span>cada centímetro leva por volta de 400 anos, então os 20 cm onde a gente planta levaram uns 8 mil anos para ficar prontos.</span></div>
  <div class="dv"><b>Por isso</b><span>uma única enxurrada pode levar embora, numa tarde, o que a Terra levou séculos para juntar.</span></div>
</div>
</div>
""")


def divisoria(titulo, texto, cor):
    return page("divider", '<div class="dvb" style="background:%s"></div>'
                           '<h2 class="dvt">%s</h2><p class="dvs">%s</p>' % (cor, titulo, texto),
                numerar=False)


def escala(lo, hi, cor):
    cells = ''
    for i in range(1, 11):
        if lo <= i <= hi:
            cells += '<i class="cel on" style="background:%s;border-color:%s"></i>' % (cor, TINTA)
        elif i < lo:
            cells += '<i class="cel mid" style="background:%s"></i>' % cor
        else:
            cells += '<i class="cel"></i>'
    return cells


def ficha(p):
    nome, grupo, (dlab, lo, hi), kind, c1, c2, cur = p
    cor = CORES[grupo]
    return page("card", """
<div class="badge" style="background:%s">%s%s</div>
<h2 class="cn">%s</h2>
<div class="artbox">%s</div>
<div class="hard">
  <div class="hrow"><span class="hlab">DUREZA</span><span class="hval" style="color:%s">%s</span></div>
  <div class="scale">%s</div>
  <div class="ends"><span>1 &middot; mole como talco</span><span>10 &middot; duro como diamante</span></div>
</div>
%s
""" % (cor, marca(grupo, "#fff"), grupo.upper(), nome, art(kind, c1, c2, seed=abs(hash(nome)) % 9999),
       cor, dlab, escala(lo, hi, cor), bullets(cur, cor)))


NUM["minerais"] = divisoria("Os minerais", "Dezoito ingredientes puros da Terra.<br>Um por página.", "#1F7A5E")
for p in PEDRAS:
    if p[1] == MIN:
        n = ficha(p)
        NUM.setdefault("p_" + p[0], n)

NUM["rochas"] = divisoria("As rochas", "Doze bolos de minerais,<br>cada um com a sua história de nascimento.", "#C94A14")
for p in PEDRAS:
    if p[1] != MIN:
        n = ficha(p)
        NUM.setdefault("p_" + p[0], n)

# --- fim
NUM["fim"] = page("plain", """
<h2 class="ph">Cuidando da coleção</h2>
<div class="col">
  <div class="list big">
    <div class="li"><b>1.</b><span>Guarde cada pedra no seu quadradinho, porque soltas e misturadas as duras acabam arranhando as moles.</span></div>
    <div class="li"><b>2.</b><span>O talco, o esteatito, a selenita e a mica são os mais frágeis do quadro, então pegue sempre por baixo, com a mão aberta.</span></div>
    <div class="li"><b>3.</b><span>Deixe o quadro longe do sol forte, porque a ametista e o quartzo rosa vão desbotando com o tempo.</span></div>
    <div class="li"><b>4.</b><span>A poeira sai com um pincel seco. Se for usar água, use só nas pedras duras, e nunca na selenita.</span></div>
    <div class="li"><b>5.</b><span>Depois de mexer nas pedras, lave as mãos.</span></div>
  </div>
  <p class="end">Toda pedra deste quadro é mais velha que todas as pessoas que já existiram.<br>
  A mais nova tem milhares de anos, e a mais velha tem bilhões.<br><br>
  <b>Você está segurando o tempo.</b></p>
  <p class="fonte">O texto deste livreto foi escrito a partir do livreto que veio com o kit,
  <i>Estudando e Conhecendo os Minerais e as Rochas</i>, de onde vem a lista das trinta pedras
  do quadro, e do conteúdo comum de mineralogia e geologia: o ciclo das rochas, a escala de
  dureza de Mohs e a composição de cada mineral. Nada foi copiado palavra por palavra.
  Para conferir ou ir mais fundo: mindat.org e sgb.gov.br.</p>
</div>
""")

# --- sumario
def linha(t, n):
    return '<div class="sm"><span class="smt">%s</span><span class="smd"></span><span class="smn">%d</span></div>' % (t, n)


sumario = """
<h2 class="ph">O que tem aqui</h2>
<div class="sumlist">
%s
<div class="smgap"></div>
</div>
<div class="sumgrid">%s</div>
""" % (
    "".join(linha(t, NUM[k]) for t, k in [
        ("Antes de começar", "intro"),
        ("O ciclo das rochas", "ciclo"),
        ("Rochas magmáticas", "mag"),
        ("Rochas sedimentares", "sed"),
        ("Rochas metamórficas", "met"),
        ("A mesma pedra com outro nome", "mesma"),
        ("Dentro de um celular", "cel"),
        ("Dentro de uma casa", "casa"),
        ("Quatrocentos anos", "solo"),
        ("Cuidando da coleção", "fim"),
    ]),
    "".join(linha(p[0], NUM["p_" + p[0]]) for p in PEDRAS),
)
P[SUM - 1] = (P[SUM - 1][0], sumario, False)

# ------------------------------------------------------------ css
CSS = """
@page { size: 148mm 210mm; margin: 0; }
* { box-sizing: border-box; }
html, body { margin:0; padding:0; background:#fff; }
body { font-family:"Atkinson Hyperlegible", Verdana, sans-serif; color:#241F1A;
       -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.page { width:148mm; height:210mm; padding:14mm 11mm 13mm 16mm; position:relative;
        page-break-after:always; break-after:page; overflow:hidden;
        display:flex; flex-direction:column; }
.page:last-child { page-break-after:auto; }
h1,h2,h3,.nd,.nl,.hz,.badge,.tag,.hval,.hlab,.exlab,.dvt,.smn,.cv-top,.f7 { font-family:"Baloo 2", Verdana, sans-serif; font-weight:800; }
p { margin:0; }
.pg { position:absolute; bottom:7mm; right:11mm; font-size:9pt; color:#7A7066; }

/* capa */
.cover { background:#1F7A5E; color:#fff; align-items:center; justify-content:center; gap:5mm; text-align:center; padding:16mm; }
.cv-top { font-weight:600; letter-spacing:2.5px; font-size:10pt; opacity:.9; }
.cv-t { font-size:40pt; line-height:.98; margin:0; }
.cv-art { width:78mm; height:auto; }
.cv-sub { font-size:13pt; opacity:.95; }

/* titulos */
.ph { font-size:21pt; line-height:1.08; margin:0 0 2mm; }
.sub { font-size:11pt; color:#4A4238; margin-bottom:5mm; line-height:1.4; }
.note { font-size:10pt; color:#3A332C; margin-top:auto; border-top:1.5pt solid #CFC6B8;
        padding-top:3mm; line-height:1.45; }
.col { display:flex; flex-direction:column; gap:5mm; flex:1; }
.lead { font-size:12.5pt; line-height:1.5; }
.lead2 { font-size:11.5pt; line-height:1.5; margin-bottom:1mm; }

/* mineral x rocha */
.dual { display:flex; gap:5mm; }
.box { flex:1; border:2.5pt solid #241F1A; border-radius:5mm; padding:4mm 3.5mm;
       display:flex; flex-direction:column; gap:2mm; align-items:center; text-align:center; }
.box h3 { font-size:15pt; margin:0; }
.box p { font-size:10pt; line-height:1.4; }
.box .eg { font-size:9.5pt; color:#4A4238; font-style:italic; }
.mini { width:29mm; height:auto; }

/* ciclo */
.wide { width:100%; height:auto; margin-top:1mm; }
.nd { font-size:15.5px; fill:#fff; }
.ns { font-size:12.5px; font-family:"Atkinson Hyperlegible",sans-serif; font-weight:400; }
.nl { font-size:13px; fill:#3A332C; font-weight:600; }
.nf { font-size:13.5px; fill:#3A332C; font-family:"Atkinson Hyperlegible",sans-serif; }

/* familias */
.fambar { border-radius:4mm; padding:3mm 5mm; margin-bottom:4mm; }
.fambar h2 { color:#fff; font-size:22pt; margin:0; display:flex; align-items:center; gap:3mm; }
.mk { width:5mm; height:5mm; flex:0 0 auto; }
.mk > * { fill:var(--c); stroke:#241F1A; stroke-width:2; stroke-linejoin:round; }
.fphrase { font-family:"Baloo 2",sans-serif; font-weight:800; font-size:14.5pt; margin-bottom:5mm; }
.stline { display:flex; align-items:flex-start; justify-content:center; gap:2mm; margin-bottom:6mm; }
.st { display:flex; flex-direction:column; align-items:center; gap:2mm; width:33mm; }
.st span { font-size:9.5pt; text-align:center; line-height:1.25; color:#3A332C; }
.stv { width:23mm; height:23mm; }
.ar { font-family:"Baloo 2",sans-serif; font-weight:800; font-size:19pt; color:#9C9284; margin-top:9mm; }
.list { display:flex; flex-direction:column; gap:3mm; }
.li { display:flex; gap:2.5mm; font-size:10.5pt; line-height:1.42; align-items:flex-start; }
.li b { font-family:"Baloo 2",sans-serif; font-weight:800; white-space:nowrap; }
.list.big .li { font-size:11pt; }
.exrow { margin-top:auto; display:flex; align-items:baseline; gap:3mm;
         border-top:1.5pt solid #CFC6B8; padding-top:3.5mm; }
.exlab { font-size:8.5pt; color:#4A4238; letter-spacing:1px; flex:0 0 auto; }
.tags { display:flex; gap:2mm; flex-wrap:wrap; }
.tag { font-size:10pt; border:2pt solid #241F1A; border-radius:99px; padding:.4mm 3mm; }

/* quartzo */
.fam7 { display:flex; flex-wrap:wrap; gap:2.5mm; margin-bottom:5mm; }
.f7 { display:flex; align-items:center; gap:2mm; border:2pt solid #241F1A; border-radius:99px;
      padding:1mm 3.5mm 1mm 1.5mm; font-size:10pt; font-weight:600; }
.sw { width:5mm; height:5mm; border-radius:99px; border:1.5pt solid #241F1A; display:block; }

/* celular / casa / solo */
.dev { display:flex; gap:6mm; flex:1; align-items:flex-start; }
.dsvg { width:42mm; height:auto; flex:0 0 auto; }
.soilsvg { width:60mm; }
.devlist { display:flex; flex-direction:column; gap:3.5mm; flex:1; min-width:0; }
.dv b { font-family:"Baloo 2",sans-serif; font-weight:800; font-size:11.5pt; display:block; }
.dv span { font-size:10pt; line-height:1.42; color:#2E2822; }
.hz { font-family:"Baloo 2",sans-serif; font-weight:800; font-size:19px; fill:#fff; }
.hl { font-size:13.5px; fill:#241F1A; font-family:"Atkinson Hyperlegible",sans-serif; }

/* sumario */
.sumlist { display:flex; flex-direction:column; gap:1.2mm; }
.sumgrid { display:grid; grid-template-columns:1fr 1fr; column-gap:7mm; row-gap:1.2mm; }
.sm { display:flex; align-items:baseline; gap:2mm; font-size:9.5pt; }
.smt { flex:0 0 auto; }
.smd { flex:1; border-bottom:1pt dotted #B5AC9E; transform:translateY(-1mm); }
.smn { flex:0 0 auto; font-size:9.5pt; color:#3A332C; }
.smgap { height:3mm; border-top:1.5pt solid #CFC6B8; margin-top:1.5mm; }

/* divisorias */
.divider { justify-content:center; align-items:center; text-align:center; gap:4mm; }
.dvb { width:28mm; height:5mm; border-radius:99px; }
.dvt { font-size:28pt; margin:0; }
.dvs { font-size:12pt; color:#3A332C; line-height:1.5; }

/* fichas */
.badge { align-self:flex-start; color:#fff; font-size:8.5pt; letter-spacing:1.2px; display:flex; align-items:center; gap:2.2mm;
         border-radius:99px; padding:1mm 4mm; }
.cn { font-size:28pt; line-height:1.04; margin:2.5mm 0 0; }
.artbox { display:flex; justify-content:center; align-items:center; height:58mm; }
.art { width:72mm; height:auto; max-height:58mm; }
.hard { border-top:1.5pt solid #CFC6B8; border-bottom:1.5pt solid #CFC6B8;
        padding:2.5mm 0 3mm; margin:1mm 0 6mm; display:flex; flex-direction:column; gap:2mm; }
.hrow { display:flex; align-items:baseline; gap:2.5mm; }
.hlab { font-size:9pt; letter-spacing:1.2px; color:#4A4238; }
.hval { font-size:15pt; line-height:1; }
.scale { display:flex; gap:1.2mm; }
.cel { display:block; flex:1; height:3.6mm; border-radius:1mm; background:#EDE8DE;
       border:1.2pt solid #CFC6B8; }
.cel.mid { opacity:.3; border-color:#CFC6B8; }
.cel.on { border-width:1.6pt; }
.ends { display:flex; justify-content:space-between; font-size:8.5pt; color:#4A4238; }
.curio { list-style:none; margin:0; padding:0; display:flex; flex-direction:column; gap:4.5mm; }
.curio li { display:flex; gap:3mm; align-items:flex-start; font-size:11pt; line-height:1.46; }
.bu { width:3.8mm; height:3.8mm; flex:0 0 auto; margin-top:1.1mm; }

.end { font-size:12pt; line-height:1.6; text-align:center; margin-top:auto; }
.fonte { font-size:8pt; line-height:1.45; color:#6B6358; text-align:center;
         border-top:1pt solid #CFC6B8; padding-top:6pt; margin-top:14pt; }
.fonte i { font-style:italic; }
"""

# As fontes ficam embutidas em base64 no proprio projeto (fonts_inline.css),
# para o site e o livro funcionarem offline e sem depender de pasta temporaria.
# Se o arquivo sumir, para aqui: um site sem fonte sai parecido, mas errado.
FONTES = open("fonts_inline.css", encoding="utf-8").read()
if FONTES.count("@font-face") < 2 or "base64" not in FONTES:
    raise SystemExit("fonts_inline.css esta incompleto: as fontes nao seriam embutidas.")

corpo = []
for i, (cls, inner, numerar) in enumerate(P, start=1):
    pg = '<span class="pg">%d</span>' % i if numerar else ''
    corpo.append('<section class="page %s">%s%s</section>' % (cls, inner, pg))

HTML = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Caçador de Pedras</title>
<style>%s</style>
<style>%s</style></head><body>%s</body></html>""" % (FONTES, CSS, "\n".join(corpo))

with open("livro.html", "w", encoding="utf-8") as f:
    f.write(HTML)
print("paginas:", len(P))

# ------------------------------------------------------------ versao A4 deitada, 2 paginas por folha
CSS_A4 = """
@page { size: 297mm 210mm; margin: 0; }
.sheet { width:297mm; height:210mm; display:flex; overflow:hidden;
         page-break-after:always; break-after:page; page-break-inside:avoid; }
.sheet:last-child { page-break-after:auto; break-after:auto; }
.sheet > .page { page-break-after:auto !important; break-after:auto !important; }
.sheet > .page:first-child  { padding:14mm 11mm 13mm 18mm; }
.sheet > .page:last-child   { padding:14mm 14mm 13mm 13mm; }
.sheet > .page.cover { padding:16mm; }
"""

if len(corpo) % 2:
    corpo.append('<section class="page"></section>')

folhas = ['<div class="sheet">%s%s</div>' % (corpo[i], corpo[i + 1])
          for i in range(0, len(corpo), 2)]

HTML_A4 = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>Caçador de Pedras</title>
<style>%s</style>
<style>%s</style>
<style>%s</style></head><body>%s</body></html>""" % (
    FONTES, CSS, CSS_A4, "\n".join(folhas))

with open("livro_a4.html", "w", encoding="utf-8") as f:
    f.write(HTML_A4)
print("folhas A4:", len(folhas))
