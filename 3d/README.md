# Vídeo 3D de curiosidade feito com IA, do roteiro ao vídeo pronto

É assim que eu faço os vídeos da série "Coisas que ninguém te conta". O **Claude Code** escreve a história, monta a cena 3D em código dentro do **Blender**, faz os objetos com o **Sculta** e junta voz, legenda e som no fim. Eu não abro o Blender pra mexer à mão: só olho as prévias e peço ajuste.

## O que precisa
- **Claude Code:** no app do Claude ([claude.ai/download](https://claude.ai/download)), aba **Code**. É a única parte paga (precisa de um plano do Claude).
- **Blender**, grátis: [blender.org/download](https://www.blender.org/download/). Instala e pronto; o Claude usa ele por baixo, sem abrir a janela.
- **Sculta**, grátis e de código aberto: faz objetos 3D a partir de texto. Precisa do Node.js ([nodejs.org](https://nodejs.org), botão LTS).
- **ffmpeg**, grátis: junta os quadros, a voz e os sons. Se não tiver, pede: `instala o ffmpeg pra mim`.
- **Whisper**, grátis e roda no teu computador: descobre em que segundo cada frase começa. Pede: `instala o whisper.cpp com o modelo small em português`.
- **Voz:** a tua, gravada no celular num cômodo quieto (grátis), ou o ElevenLabs (tem plano grátis).
- **Sons:** [openverse.org](https://openverse.org), filtrando pela licença **CC0** (pode usar sem dar crédito).

Não precisa de placa de vídeo especial. Num notebook comum, um vídeo de 1 minuto leva de 30 minutos a 1 hora de render.

## Passo 1: a história, tirada de um vídeo que já viralizou
1. Acha um vídeo de curiosidade que fez muito mais view que o normal daquele perfil. Não é pra copiar a história, é pra copiar o **jeito de contar**.
2. Assiste devagar e anota o esqueleto: o que aparece nos 3 primeiros segundos, onde nasce o mistério, quando vem a virada e como termina.
3. Manda o esqueleto pro Claude com o **pedido 1** (lá embaixo) e pede uma história nova no mesmo molde.
4. Confere o fato. Pede a fonte de cada número e abre o link. Curiosidade errada vira chuva de comentário corrigindo.

O que funciona: a primeira frase deixa uma pergunta no ar em 2 ou 3 segundos; cada frase vira um plano diferente; o vídeo fica entre 40 e 65 segundos.

## Passo 2: a cena 3D em código, no Blender
Em vez de clicar no Blender, o Claude escreve um arquivo Python que o Blender roda sozinho. Cada coisa da cena é uma função: o cenário, o personagem, a câmera.

Três regras que eu sigo:
- **Personagem de formas simples.** Corpo de cilindro, cabeça de esfera, olhos de bolinha. Fica fofo, sai rápido e o Claude não erra a anatomia.
- **Um plano por frase.** Cada frase da narração ganha um enquadramento (perto, de cima, de longe) e a câmera nunca fica parada: sempre anda um pouco.
- **Prévia antes do render.** Peço 1 quadro pequeno de cada plano, olho, peço ajuste ("a câmera entrou na parede", "o boneco saiu do quadro") e só depois mando o vídeo inteiro.

**Exemplo pra testar:** na pasta [exemplo](exemplo) tem o [cena.py](exemplo/cena.py) e a mesa já pronta (`mesa.glb`), uma cena pequena com uma mesa, um boneco e a câmera chegando perto. Baixa a pasta, abre ela no Claude Code e pede: `roda o cena.py no Blender com --previa e me mostra a imagem`. O resultado é este:

![Prévia do exemplo](exemplo/previa.png)

Sem o `--previa`, ele gera os 4 segundos inteiros, quadro a quadro, na pasta `quadros`.

## Passo 3: os objetos com o Sculta
Mesa, carro, placa, engrenagem, máquina: em vez de o Claude montar peça por peça no Blender, ele escreve 3 ou 4 linhas no Sculta e a peça sai em menos de 1 segundo, num arquivo `.glb` que o Blender abre.

**Instalar** (pede pro Claude Code fazer):
```
Instala o sculta-3d pelo npm (npm install -g sculta-3d) e adiciona o MCP dele no Claude Code
com "claude mcp add sculta -s user -- sculta-mcp". Depois me confirma que está funcionando.
```
Abre uma conversa nova depois de instalar, pra o Claude enxergar as ferramentas do Sculta.

**Exemplo:** a mesa da cena acima é o [mesa.sculta](exemplo/mesa.sculta):
```
_tampo = box(1.2, 0.8, 0.05, z0=0.75) | bevel(all, 0.01)
_pernas = [cyl(0.04, 0.75, z0=0, at=(x, y, 0)) for (x, y) in [(0.5, 0.3), (-0.5, 0.3), (0.5, -0.3), (-0.5, -0.3)]]
mesa = _tampo | add(union(_pernas)) | mat("madeira", color=(0.55, 0.35, 0.2), roughness=0.7)
```
O Claude gera a peça e uma foto de 4 lados pra conferir. No Blender, uma linha traz a peça pra cena (está no `cena.py`).

Personagem e coisa orgânica (gente, bicho, planta) continuam no Blender. O Sculta é bom de objeto.

## Passo 4: voz, legenda e montagem
1. **Voz frase por frase.** Grava ou gera cada frase separada. Fica mais natural e dá pra trocar uma frase sem refazer tudo.
2. **Tempo de cada plano.** O Whisper diz quanto dura cada frase, e esse tempo vira a duração de cada plano da cena.
3. **Render e junção.** O Blender faz os quadros e o ffmpeg junta com a voz.
4. **Legenda** de 2 a 4 palavras por vez, branca com contorno preto, no meio da tela (longe dos botões do Instagram e do TikTok).
5. **Som.** Barulho de cada ação (passo, porta, motor, moeda caindo) no momento exato e uma música bem baixa por baixo da voz. Volume final em -14 LUFS, que é o que o Instagram e o TikTok usam.
6. **Cópia leve.** Uma versão em 720p pra assistir no celular antes de postar. É lá que a gente vê o que está errado.

## 4 pedidos prontos
**1. A história**
```
Esse é o esqueleto de um vídeo de curiosidade que viralizou: [cola aqui o que tu anotou].
Escreve uma história nova, com outro fato real, no mesmo molde: primeira frase que deixa uma pergunta
no ar em até 3 segundos, mistério, virada e final. Entre 40 e 65 segundos falados, frases curtas,
uma frase por linha. Para cada número ou fato, me dá a fonte com link.
```

**2. A cena 3D**
```
Quero um vídeo vertical 1080x1920 em 3D, feito no Blender por script Python, sem eu abrir o Blender.
A história está em falas.txt, uma frase por linha. Cada frase vira um plano, com a câmera sempre se mexendo um pouco.
Personagens de formas simples (cilindro, esfera, olhos de bolinha). Uma função por cenário e por personagem.
Usa o cena.py desta pasta como ponto de partida. Antes do vídeo inteiro, renderiza 1 quadro pequeno de cada plano pra eu conferir.
```

**3. Os objetos**
```
Faz no Sculta os objetos da cena: [lista, por exemplo: uma máquina de fliperama, uma moeda e um balcão].
Salva cada um em .glb, me mostra a foto de 4 lados de cada um e depois coloca eles na cena do Blender.
```

**4. Voz, legenda e montagem**
```
A narração está em narracao.mp3. Usa o Whisper local pra achar o tempo de cada frase e ajusta cada plano para durar o tempo da sua frase.
Junta os quadros com a voz no ffmpeg, põe legenda branca com contorno preto (2 a 4 palavras por vez, no meio da tela),
sons de cada ação com licença CC0 do Openverse e uma música baixa por baixo. Deixa em -14 LUFS e gera também uma cópia em 720p pra eu ver no celular.
```

## Erros que eu já cometi (pra tu não cometer)
- **Cena parada.** Câmera fixa e personagem parado parecem slide. Tudo tem que se mexer um pouco o tempo todo.
- **Personagem fugindo do quadro.** Sempre confere a prévia de cada plano.
- **Render inteiro antes da prévia.** Perde uma hora pra descobrir que a câmera estava dentro da parede.
- **Número sem fonte.** Se não acha a fonte, tira do vídeo.
