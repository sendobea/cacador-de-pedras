# Caçador de Pedras

Guia visual e interativo sobre as 30 pedras de um kit de coleção de minerais e
rochas, em português, feito para um adolescente estudar sem muito texto.

**Site:** https://sendobea.github.io/cacador-de-pedras/

## O que tem

- As 30 pedras, uma a uma: foto real, desenho, escala de dureza de Mohs e quatro
  curiosidades cada.
- Como nascem as rochas: o ciclo, e o que são as magmáticas, sedimentares e
  metamórficas.
- O que tem dentro de um celular, o que tem dentro de uma casa, e por que a Terra
  leva 400 anos para fazer 1 cm de solo.
- Uma aba ligando as pedras de verdade aos blocos do Minecraft.
- Três jogos de dez perguntas, com as perguntas sorteadas a cada partida.

## Acessibilidade

- Controle de tamanho da letra (A− / A+), guardado entre visitas.
- Cada família de rocha tem uma **forma** além da cor (círculo, triângulo,
  quadrado, losango), então o site funciona para quem não separa bem as cores.
- O site inteiro é um arquivo só, com as fotos e as fontes embutidas: funciona
  offline, sem internet e sem instalar nada.

## Os arquivos

| arquivo | o que é |
|---|---|
| `docs/index.html` | o site pronto (é o que o GitHub Pages publica) |
| `pedras.py` | os dados das 30 pedras: grupo, dureza e curiosidades |
| `gerar_livro.py` | monta o livreto para impressão (A5 e A4 duas por folha) |
| `gerar_site.py` | monta o site a partir dos mesmos dados |
| `minecraft.py` | a aba do Minecraft |
| `site.tpl.html`, `site.css`, `site.js` | a casca, o estilo e os jogos |
| `fotos.json` | as 30 fotos embutidas, com autor, licenca e link de cada uma |
| `fonts_inline.css` | as duas fontes embutidas, para funcionar offline |

## Para gerar de novo

```
python gerar_livro.py      # escreve livro.html e livro_a4.html
python gerar_site.py       # escreve docs/index.html
```

Os PDFs do livreto saem do `livro.html` (A5) e do `livro_a4.html` (duas
paginas por folha) imprimindo pelo navegador: Ctrl+P, destino "Salvar como
PDF", margens nenhuma, e marcar "Graficos de fundo". Eles nao ficam no
repositorio porque sao gerados, nao escritos.

## Créditos

As fotos das pedras vêm do Wikimedia Commons, cada uma com o autor e a licença
creditados no rodapé do site. O texto foi escrito a partir do livreto que veio
com o kit e de conteúdo comum de mineralogia e geologia; nada foi copiado
palavra por palavra.
