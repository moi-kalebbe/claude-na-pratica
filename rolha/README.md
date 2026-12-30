# ROLHA: como fazer um vídeo 3D em código com o Claude

A garrafa, a rolha e as bolhas do vídeo são código. O Claude escreveu, o navegador desenhou quadro por quadro e um programa grátis juntou tudo em vídeo.

## O que tu precisa
- O **Claude Code**, no aplicativo do computador.
- Uma pasta vazia pro projeto.
- **three.js** (desenha o 3D), **Playwright** (abre o navegador sozinho) e **ffmpeg** (monta o vídeo). Os três são grátis e o Claude instala, é só pedir.
- Uma voz: a tua, gravada no celular, já serve.

## 1. Começa pelos fatos
> Quero um vídeo vertical de 60 segundos explicando por que [ASSUNTO]. Pesquisa em fontes confiáveis, abre cada página e me traz os fatos com o link. O que não tiver fonte fica fora.

## 2. Escreve o texto falado
> Escreve o texto como conversa, frases curtas. A primeira frase é o fato mais surpreendente e tem que ser entendida sozinha. Depois: de onde veio, como funciona por dentro, um caso real e o que fazer. No máximo 170 palavras.

Lê em voz alta. A frase que travar na tua boca, troca.

## 3. Grava a voz e pega o tempo de cada palavra
> Transcreve este áudio no meu computador com o whisper e salva o segundo em que cada palavra começa.

É isso que faz a imagem bater com a fala.

## 4. Pede as peças antes das cenas
> Em three.js, modela uma garrafa verde sem marca, uma rolha de espumante e o arame. A garrafa precisa abrir ao meio pra mostrar o vinho e as bolhas. Me mostra uma foto de cada peça.

Corrige as peças aqui. É bem mais rápido do que corrigir com o vídeo pronto.

## 5. Monta as cenas presas às palavras
> Cria uma função que recebe o segundo e desenha aquele quadro, sempre igual. Cada cena começa quando a palavra dela é falada. A câmera nunca para. A imagem mais forte aparece no primeiro segundo.

## 6. Olha uma folha de quadros
> Gera um quadro por segundo e junta tudo numa imagem só. Me diz o que está cortado, escondido atrás do texto ou confuso.

Repete até a história se entender sem som.

## 7. Som e vídeo final
> Coloca um som em cada ação, no tempo exato, e a música bem abaixo da voz. Depois gera o vídeo em 1080x1920, 30 quadros por segundo.

## Pra usar no teu negócio
Troca a garrafa pelo teu produto e responde uma pergunta que cliente sempre te faz: como funciona por dentro, por que estraga, como usar direito.
