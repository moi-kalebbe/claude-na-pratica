# A câmera que atravessa o carro: Claude + Blender + Google Flow (passo a passo)

Uma câmera de verdade não atravessa um vidro fechado. Então o Claude monta um **rascunho 3D** no Blender com o caminho exato da câmera, uma foto tua vira o motorista, e o Google Flow pinta tudo por cima, seguindo a câmera.

## 1. O rascunho no Blender
Baixa o Blender grátis em [blender.org](https://www.blender.org/download/). Quem mexe nele é o Claude. O script do vídeo está aqui: [`cena.py`](cena.py).
```
mkdir -p saida/q
blender -b -P cena.py -- saida
ffmpeg -framerate 24 -i saida/q/q%04d.jpg -c:v libx264 -crf 14 -pix_fmt yuv420p rascunho.mp4
```
Pedido da cena, se quiseres montar a tua:
```
Monta no Blender um rascunho de 15 segundos (1280x720, 24 fps), formas simples e cores lisas, para servir de referência de câmera.
CENÁRIO: estrada à beira-mar, mureta de proteção e mar à direita, morro à esquerda, dois picos arredondados lá atrás.
CARRO: cupê vermelho simples, oco por dentro, sem vidros, com bancos, volante e um boneco dirigindo.
CÂMERA, um plano só, sem cortes: 0 a 2 s atrás do carro, chegando perto; 2 a 3,5 s abre para o lado; 4 s atravessa a janela do passageiro; 4,7 a 8,5 s mostra o motorista quase parada; 9 s sai pelo para-brisa; 10 a 15 s de frente, se afastando.
Depois renderiza em MP4.
```

## 2. Tu no volante (imagem, 0 crédito quando eu fiz)
No [Google Flow](https://flow.google.com), envia uma foto tua de frente, uma de lado e um quadro do rascunho com o motorista. Abre o quadro, usa o **+** para incluir as tuas fotos e cola:
```
Turn this 3D blocking frame into a photorealistic film still, keeping the exact camera position, framing, driver pose, steering wheel position and window openings. Replace the mannequin driver with the exact man/woman from the reference photos: same face, hair and clothes. No cap. Looking ahead at the road, calm, mouth closed; both hands with five fingers on the steering wheel, seat belt on. Interior of a generic modern red sports coupe, black leather seats, no logos. Warm golden late-afternoon sunlight. No text.
```
Usa **só o teu rosto**, ou o de quem autorizou.

## 3. O vídeo
1. Envia o `rascunho.mp4`, confirma os direitos de uso e abre o vídeo.
2. No **+** da caixa "Descreva como editar este vídeo", inclui a tua imagem no volante e a tua foto de lado.
3. Escolhe **Omni 1.2 Flash** e cola:
```
Turn this Blender blocking animation into one photorealistic continuous cinematic shot. Keep the exact same camera path, timing, framing and object positions from the video, frame by frame, no cuts. The red box car is a generic modern red sports coupe, glossy paint, no brand, no logos, blank plate, with real tinted glass windows and windshield; the camera glides through the closed passenger window and later out through the windshield as if the glass were not there. The mannequin driver is the person in the reference images: same face, hair, clothes, seat belt; no cap. Calmly watches the road, both hands on the wheel, mouth closed, tiny natural movements only. Car interior as in the reference image: black leather. Dark asphalt coastal road with yellow dashed line, metal guardrail, deep blue ocean with small islands on the right, lush tropical green mountain on the left; when the camera looks back, two rounded granite peaks rise behind, like Rio de Janeiro. Warm golden late-afternoon sun, realistic reflections and motion blur. No text, no extra cars, no extra people, no music.
```

## Quanto custou
Blender: grátis. Imagens no Flow: 0 crédito. Vídeo de 15 s: 60 créditos, saiu de primeira. Baixar em 1080p: 5 créditos. Vídeo de 15 s pede um plano pago do Google AI (dezembro de 2026).

## O que a IA errou
A frente e a traseira do carro não são do mesmo modelo, e pela janela do motorista aparece o mar onde devia ter morro.
