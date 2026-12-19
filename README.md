# Caçador de Pedras

Um guia visual sobre as 30 pedras de um kit de coleção de minerais e rochas.
Em português, feito para um adolescente aprender sem precisar ler muito texto.

**Site:** https://sendobea.github.io/cacador-de-pedras/

## O que tem dentro

- As 30 pedras, uma por uma: foto de verdade, desenho, o quanto cada uma é
  dura e quatro curiosidades.
- Como as rochas nascem: o ciclo delas, e o que são as magmáticas, as
  sedimentares e as metamórficas.
- O que tem dentro de um celular, o que tem dentro de uma casa, e por que a
  Terra leva 400 anos para fazer 1 cm de solo.
- Uma parte ligando as pedras de verdade aos blocos do Minecraft.
- Três jogos de dez perguntas, sorteadas de novo a cada partida.

## Pensado para ser fácil de enxergar

- Dá para aumentar e diminuir a letra (A− / A+), e o site lembra do tamanho
  que você escolheu.
- Cada família de rocha tem uma forma, não só uma cor: círculo, triângulo,
  quadrado e losango. Assim dá para diferenciar sem depender das cores.
- O site inteiro é um arquivo só, com as fotos e os tipos de letra guardados
  dentro dele. Funciona sem internet e sem instalar nada.

## Os arquivos

| arquivo | para que serve |
|---|---|
| `docs/index.html` | o site pronto: é este arquivo que fica no ar |
| `pedras.py` | as informações das 30 pedras: família, dureza e curiosidades |
| `minecraft.py` | os textos e as perguntas da parte do Minecraft |
| `conteudo.py` | o que o site diz: os textos, os desenhos e as cores. Sozinho ele não faz nada |
| `gerar_site.py` | o único que escreve: junta o conteúdo, as fotos, os jogos e o visual, e salva tudo no `docs/index.html` |
| `site.tpl.html` | a estrutura da página: onde cada pedaço fica |
| `site.css` | as cores, os tamanhos e o visual |
| `site.js` | os três jogos |
| `fotos.json` | as 30 fotos, com o autor e a licença de cada uma |
| `fonts_inline.css` | os dois tipos de letra, para funcionar sem internet |

## Para gerar tudo de novo

```
python gerar_site.py
```

Isso reescreve o `docs/index.html`, que é o site inteiro num arquivo só.

## Créditos

As fotos das pedras vêm do Wikimedia Commons. O autor e a licença de cada uma
aparecem no rodapé do site.

O texto foi escrito a partir do livreto que veio com o kit e de conteúdo comum
de mineralogia e geologia; nada foi copiado palavra por palavra.

Feito com o apoio do Claude, da Anthropic.
