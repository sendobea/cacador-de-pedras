# Caçador de Pedras

Um guia visual sobre as 30 pedras de um kit de coleção de minerais e rochas.
Em português, feito para um adolescente aprender sem precisar ler muito texto.

**Site:** https://sendobea.github.io/cacador-de-pedras/

## O que tem dentro

- O quadro com as 30 fotos logo na primeira tela. Tocar numa pedra abre a ficha
  dela: o quanto é dura, quatro curiosidades e quais têm o mesmo mineral. O site
  marca as que você já viu.
- Como as rochas nascem: uma paisagem em seis passos, do vulcão ao fundo do mar, e
  o que são as magmáticas, as sedimentares e as metamórficas.
- Quem risca quem: escolha duas pedras e veja qual é a mais dura. Embaixo, uma
  régua com as 30 pedras em ordem de dureza.
- O que tem dentro de um celular e de uma casa, com desenhos que acendem a parte
  que você escolher, e por que a
  Terra leva 400 anos para fazer 1 cm de solo.
- Uma parte ligando as pedras de verdade aos blocos do Minecraft.
- Quatro jogos, sorteados de novo a cada partida: três de dez perguntas e o
  Detetive, em que quanto menos pistas você pede, mais pontos ganha. No fim, o jogo
  mostra quais pedras vale rever e guarda o seu melhor resultado no aparelho.
- Cada pedra tem o seu endereço, então dá para mandar o link de uma só:
  https://sendobea.github.io/cacador-de-pedras/#ficha/ametista

## Pensado para ser fácil de enxergar

- Dá para aumentar e diminuir a letra (A− / A+), e o site lembra do tamanho
  que você escolheu.
- Cada família de rocha tem uma forma, não só uma cor: círculo, triângulo,
  quadrado e losango. Assim dá para diferenciar sem depender das cores.
- Dá para ouvir as fichas e as explicações, com a voz do próprio aparelho. Se ele
  não conseguir falar, o site avisa e diz o que fazer.
- Dá para usar o site inteiro só com o teclado.
- O site inteiro é um arquivo só, com as fotos e os tipos de letra guardados
  dentro dele. Funciona sem internet e sem instalar nada.

## Os arquivos

O projeto tem três pastas, e cada uma guarda um tipo de coisa.

```
gerador/   os arquivos que montam o site
site/      as peças da página
docs/      o site pronto, que fica no ar
```

### `gerador/` — quem monta

| arquivo | para que serve |
|---|---|
| `pedras.py` | as informações das 30 pedras: família, dureza e curiosidades |
| `conteudo.py` | o que o site diz: os textos, os desenhos e as cores. Sozinho ele não faz nada |
| `cenas.py` | os desenhos grandes: a paisagem do ciclo, o celular desmontado e a casa |
| `minecraft.py` | os textos e as perguntas da parte do Minecraft |
| `texturas/` | as texturas dos blocos do Minecraft, em PNG de 16×16 |
| `fotos.json` | as 30 fotos, com o autor e a licença de cada uma |
| `gerar_site.py` | o único que escreve: junta tudo e salva no `docs/index.html` |

### `site/` — as peças da página

| arquivo | para que serve |
|---|---|
| `site.tpl.html` | a estrutura da página: onde cada pedaço fica |
| `site.css` | as cores, os tamanhos e o visual |
| `site.js` | o que se mexe: o menu, as fichas das pedras, a disputa de dureza e os quatro jogos |
| `fonts_inline.css` | os dois tipos de letra, para funcionar sem internet |

### `docs/` — o resultado

| arquivo | para que serve |
|---|---|
| `index.html` | o site pronto: é este arquivo que fica no ar |
| `capa.jpg` | a imagem que aparece quando alguém manda o link numa conversa |

Nada em `gerador/` e `site/` vai para o ar. Só o `docs/` vai.

## Para gerar tudo de novo

```
python gerador/gerar_site.py
```

Isso reescreve o `docs/index.html`, que é o site inteiro num arquivo só.
Pode rodar de qualquer pasta: ele acha os arquivos sozinho. Se faltar uma foto
ou uma pergunta estiver sem resposta certa, ele para e diz o que consertar.

## Créditos

As fotos das pedras vêm do Wikimedia Commons. O autor e a licença de cada uma
aparecem no rodapé do site.

As texturas dos blocos são da Mojang e vieram da
[Minecraft Wiki](https://minecraft.wiki/w/Block). Este site não é um produto
oficial do Minecraft.

O texto foi escrito a partir do livreto que veio com o kit e de conteúdo comum
de mineralogia e geologia; nada foi copiado palavra por palavra.

Feito com o apoio do Claude, da Anthropic.
