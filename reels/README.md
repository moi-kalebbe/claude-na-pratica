# Reels feitos em código com o Claude Code (sem crédito de vídeo)

Testei em 11/12/2026. O vídeo do Claude que "fez 50 Reels enquanto eu dormia" é uma brincadeira, mas o jeito é real: o **Claude Code** escreve cada Reel como uma página HTML com animação, e o **HyperFrames** (grátis, código aberto) transforma essa página em MP4. Não passa por nenhum gerador de vídeo pago, então não gasta crédito de vídeo. As telas que aparecem no monitor desse vídeo foram feitas assim.

## O que precisa
- **Claude Code** (no app do Claude, aba Code, num plano pago).
- **Node.js** instalado (o Claude instala se faltar).
- **HyperFrames**: não precisa instalar nada à mão. O Claude roda `npx hyperframes render` e ele baixa sozinho.
- **ffmpeg** grátis, pra juntar voz e trilha (o Claude instala se faltar).
- Opcional: uma voz (a tua gravação ou ElevenLabs) e trilha com licença livre (CC0).

## Como funciona, passo a passo
1. **Teu estilo primeiro.** Manda pro Claude 3 ou 4 Reels teus (prints ou o arquivo) e pede pra ele anotar cores, fonte, tamanho da legenda e o jeito do fecho. Isso vira um arquivo de estilo que ele usa em todos.
2. **Pautas.** Pede uma lista de temas (ou cola os teus). Cada tema vira um roteiro curto: gancho de 2 segundos, 3 a 5 telas e o fecho.
3. **Um HTML por Reel.** O Claude escreve cada vídeo como página 1080x1920 com animação (GSAP). Texto, cor, imagem, legenda: tudo é código.
4. **Render.** `npx hyperframes render <pasta> -o reel-01.mp4`. Cada Reel curto sai em poucos minutos no notebook.
5. **Tu confere.** Olha os primeiros, pede ajuste ("legenda maior", "gancho mais rápido") e só então manda fazer o lote.
6. **Postar.** Dá pra subir à mão ou como Reel de teste (o Instagram mostra primeiro pra quem não te segue). Agendar e responder comentário automático exige ligar a API do Instagram, que é um passo à parte.

## 3 pedidos prontos

**1. Guardar o teu estilo**
```
Vou te mandar 4 Reels meus. Anota num arquivo estilo.md: cores (em hex), fonte e peso, tamanho e posição da legenda,
quanto tempo dura cada tela, como é o gancho dos 2 primeiros segundos e como eu fecho o vídeo.
Esse arquivo vai ser a regra de todos os Reels que tu fizer pra mim.
```

**2. Fazer um Reel em código**
```
Usa o HyperFrames. Faz um Reel vertical 1080x1920 de 30 segundos sobre: <tema>.
Segue o estilo.md. Gancho nos 2 primeiros segundos, uma ideia por tela, legenda grande, fundo sempre em movimento.
Renderiza com "npx hyperframes render" e me mostra o MP4 e 3 quadros de prévia antes de seguir.
```

**3. O lote**
```
Deu certo. Agora faz os próximos 10 com estas pautas: <lista>.
Uma pasta por Reel, mesmo estilo, e no fim me dá uma planilha com título, legenda do post e 5 hashtags de cada um.
Não posta nada: só deixa pronto pra eu revisar.
```

## Dica
O ganho não é "apertar um botão e sair 50 vídeos": é que, depois do primeiro aprovado, o resto sai no mesmo padrão e tu só revisa. Começa com 3, não com 50.
