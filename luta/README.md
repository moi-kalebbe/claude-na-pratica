# Tu dentro de uma luta: Claude + Blender + Mixamo + Google Flow (passo a passo)

Se tu só escreves o que queres, a IA inventa o golpe. Aqui o Claude monta a cena no **Blender** com movimento gravado de gente de verdade, e o Google Flow só pinta por cima, com o teu rosto.

## 1. O movimento (grátis)
1. Cria uma conta Adobe grátis e entra em [mixamo.com](https://www.mixamo.com).
2. Baixa o boneco **Mannequin** em FBX (é o `Ch36_nonPBR.fbx`).
3. Baixa os golpes em FBX, 30 fps, opção **Without Skin**. O pacote **Capoeira Pack** tem dezenas.

Não posso mandar os arquivos do Mixamo prontos (a licença não deixa redistribuir), mas o download é grátis. Para rodar os meus scripts, põe assim na pasta `mixamo/`:
- direto nela: `Ch36_nonPBR`, `Bouncing Fight Idle`, `Cross Punch`, `Hit On Side Of Head`, `Flying Back Death`
- `mixamo/capoeira/`: o Capoeira Pack
- `mixamo/parkour/`: `Sprint`, `Running Jump`, `Falling To Roll`, `Run To Flip`

## 2. A cena no Blender
Baixa o Blender grátis em [blender.org](https://www.blender.org/download/). Scripts do vídeo: [`luta.py`](luta.py), [`parkour.py`](parkour.py), [`voo.py`](voo.py) e [`base.py`](base.py) (usado pelos dois últimos).
```
CLIPE=B blender -b -P luta.py -- saida
```
Na luta, `CLIPE` pode ser A, B, C ou D. No parkour, P, Q ou R. No voo, X, Y ou Z. Cada um gera os quadros de um plano; o Claude junta em MP4 com o ffmpeg.

Pedido para montar a tua:
```
Monta no Blender um plano de 4 segundos (24 fps) com o boneco e o movimento que estão na pasta mixamo.
Uma ação só: [o golpe]. Deixa meio segundo parado no começo e faz o impacto mais devagar.
Câmera de frente, a 1,5 a 2 metros do rosto, com o rosto virado para a câmera na hora do golpe.
Cores lisas, cenário simples: [o lugar]. Renderiza em MP4 e me mostra quadros do começo, meio e fim.
```

## 3. A imagem da cena (0 crédito quando eu fiz)
No [Google Flow](https://flow.google.com), envia um quadro do Blender e duas fotos tuas: uma de frente e uma de lado. Abre o quadro, inclui as fotos no **+** e cola:
```
Repaint the gray 3D render as a photorealistic cinematic film still. Keep exactly its composition, camera, body pose, every limb position, and the background layout. Replace the mannequin with the person from the photos: the exact real face (same eyes, nose, mouth, jaw, skin tone, hair). Clothes: [your clothes]. Background: [your place]. No text, no logos.
```

## 4. O vídeo
Envia o vídeo do Blender, abre ele e, no **+**, inclui a imagem da cena e as duas fotos. Escolhe **Omni 1.2 Flash**. O que faz a IA copiar é dizer o segundo de cada movimento:
```
Re-skin only: turn this 3D previz into photorealistic footage without changing any motion. Trace every body pose of both figures frame by frame, same timing, same camera, same framing. Beats: 0.0s the man is crouched very low on the ground in front of the standing robot; 0.5s he rises to a lunge; 0.75s he stands and lifts his bent knee; 1.0s his leg extends in one single high kick, torso leaning away; 1.0-1.6s slow motion, the sole of his foot on the side of the robot's head, sparks; 1.7s the robot's head snaps and it stumbles; 2.0s he pulls the knee back; 2.2-3.1s he settles in a low capoeira ginga stance, face visible. Only one kick, no extra actions. The mannequin is the person in the film still; the face is exactly the face in the photos. Two arms and two legs each, natural hands. No text.
```
Troca as batidas pelas do teu plano.

## As três regras
1. **Uma ação por plano**, de 3 a 5 segundos. Cinco golpes juntos, ela inventa.
2. **Devagar**: golpe rápido sai atrasado ou some.
3. **Câmera perto do rosto**: rosto pequeno vira rosto de outra pessoa.

## Quanto custou
Blender, Mixamo e imagens: grátis. O vídeo no Omni 1.2 Flash custou 3 créditos por segundo, no plano pago do Google AI (dezembro de 2026). Conta com erros: a minha primeira luta foi para o lixo.

## O que a IA errou
Inventou emblema na calça, mudou detalhes do robô entre planos e, no parkour, o rosto mudou um pouco. Amplia o rosto ao lado da foto antes de aceitar.

Usa **só o teu rosto**, ou o de quem autorizou.
