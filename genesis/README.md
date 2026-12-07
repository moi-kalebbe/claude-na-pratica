# Gênesis: desenho animado de história, no estilo mangá, feito com o Claude Code

Este é o método que eu usei no vídeo "A história da IA em 7 dias". As ilustrações são geradas por IA, e o movimento (câmera, luz, cartelas, legendas e sons) é todo feito em código pelo Claude Code. Não usei programa de edição, câmera nem animador.

## O que tu precisas
- **Claude Code**, no app do computador ou no terminal.
- **Um gerador de imagem.** Dá para fazer grátis de três jeitos:
  - FLUX.1-Krea no Hugging Face, que tem uma cota diária grátis;
  - Z-Image Turbo rodando no teu próprio Mac, com o [mflux](https://github.com/filipstrand/mflux);
  - o gerador de imagem do teu plano do ChatGPT.
- **A biblioteca [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)** (licença MIT), que transforma uma página animada em vídeo.
- **Uma voz:** a tua gravação ou uma voz de narrador.

## 1. O roteiro: um fio só
Erro que eu cometi na primeira versão: abri pergunta demais e não respondi nenhuma. O vídeo ficou confuso.
- **Escolhe UMA promessa ou UM conflito** e conta tudo em volta dele. No meu caso foi "IA aberta pra todo mundo": quem prometeu, como foi quebrada e quem cumpriu.
- **Toda frase termina abrindo uma pergunta, e a frase seguinte responde.** Se uma pergunta fica sem resposta, corta.
- **O final repete a ideia do começo.** Assim o vídeo fecha.
- **Confere cada data e cada número** antes de gravar.

## 2. As imagens: uma por frase, todas no mesmo estilo
Cola este estilo no fim de todo pedido de imagem (em inglês, porque os geradores entendem melhor):

```
modern manga anime editorial illustration, thin crisp black ink outlines, flat cel shading,
highly saturated flat colors crimson red hot magenta golden yellow cobalt blue deep navy,
risograph print grain texture, dramatic cinematic lighting, intricate patterned details,
graphic poster composition, no text, no letters
```

- **Formato em pé**, 768x1344 ou parecido.
- **Uma cena nova por frase**, sem repetir imagem.
- **Para lembrar uma pessoa sem copiar o rosto**, descreve o traço. Exemplo: "a tall man with a broad square jaw and a black suit, caricature resembling…".
- **Confere cada imagem antes de usar.** O gerador às vezes erra idade, mão ou quantidade de pessoas.

## 3. A animação: o pedido pronto para colar no Claude Code

```
Quero um desenho animado vertical (1080x1920, 24 qps) feito só com código, com a biblioteca
Lemo-Opuscar (https://github.com/lemomo-ai/lemo-opuscar).

Tenho:
- a narração em audio/narracao.mp3;
- uma imagem por frase em img/ (p01.png, p02.png...).

Faz assim:
1. Transcreve a narração com tempo por palavra e começa cada imagem na palavra que a pede.
2. Cada imagem com movimento lento de câmera (aproxima ou afasta), alternando a direção.
3. Um tremor leve de 12 quadros por segundo, pra parecer desenho feito à mão.
4. Nas viradas da história: flash, tremor forte e linhas de impacto de mangá.
5. Cartela vermelha com o título de cada parte e etiquetas com nomes e datas.
6. Legenda amarela, grossa, de 2 a 3 palavras por vez, no terço de baixo.
7. Trilha e efeitos sonoros gerados em código, com a música 15 dB abaixo da voz
   e abaixando sozinha quando a voz fala.
8. O último quadro igual ao primeiro, pro vídeo emendar em loop.
Me mostra 30 quadros numa folha antes de renderizar o vídeo inteiro.
```

## 4. Antes de publicar
- **Liga o rótulo de "conteúdo gerado por IA"** no Instagram e no TikTok.
- **A capa é uma frase incompleta** que só o vídeo responde, e a primeira linha da legenda também.

Crédito do formato: as páginas de história em desenho animado que estão viralizando no X e no Instagram. O método acima é o meu, testado no meu vídeo.
