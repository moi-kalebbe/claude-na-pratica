# A abelha num plano só: Claude + Blender fazem o movimento, o Google Flow pinta (passo a passo)

Tudo do vídeo, na ordem. A ideia: vídeo de IA só com texto erra o movimento. Então o Claude monta um **rascunho 3D** no Blender com a câmera exata, e o Google Flow transforma esse rascunho em filme, seguindo a mesma câmera quadro a quadro.

## 1. Instala o Blender
Baixa grátis em [blender.org](https://www.blender.org/download/). Não precisa saber usar: quem mexe nele é o Claude.

## 2. O Claude monta a cena no Blender
Dois jeitos:

- **Claude Code (o que eu usei):** pede pra ele escrever um script do Blender e renderizar. O script do vídeo está aqui: [`cena.py`](cena.py). Para rodar:
  ```
  blender -b -P cena.py -- /pasta/dos/quadros --salvar abelha.blend
  ```
  Sai 15 s de quadros (1280x720, 24 fps). Junta em MP4 com o ffmpeg ou pede pro Claude juntar.
- **App do Claude com conector do Blender:** existe um conector aberto ([blender-mcp](https://github.com/ahujasid/blender-mcp)) que deixa o Claude mexer no Blender aberto. Instala, deixa o Blender aberto e conversa com o Claude.

Pedido da cena (cola no Claude):

```
Monta no Blender uma cena de 15 segundos como referência de movimento e câmera para um gerador de vídeo.
O PLANO: uma tomada contínua em primeira pessoa, logo atrás de uma abelha, sem cortes.
A ABELHA: uma cápsula amarela com listras pretas e asas batendo.
O CAMINHO: jardim com flores (câmera rente ao chão, rápida) → passa dentro de um arco de gotas de água (câmera lenta) → acelera até uma porta de madeira → atravessa o buraco da fechadura → abre numa sala com uma mesa comprida e uma fileira de 60 dominós no meio → desce até a altura da mesa, a abelha encosta no primeiro e a fileira cai; a câmera passa colada na fileira, cruzando de um lado pro outro.
Formas simples e cores lisas (sem textura). Lente larga (18 mm). Depois renderiza em MP4.
```

## 3. Leva pro Google Flow
1. Entra em [flow.google.com](https://flow.google.com) e cria um projeto.
2. No **+** de cima, **Enviar**, e escolhe o MP4 do Blender.
3. Abre o vídeo enviado. Na caixa **"Descreva como editar este vídeo"**, escolhe **Omni 1.2 Flash** e cola:

```
Turn this Blender greybox animation into a photorealistic macro nature film. Keep the exact same camera path, timing, framing and object positions from the reference, frame by frame. The yellow capsule with black stripes is a real honeybee with fuzzy amber body and translucent flapping wings. The green ground and sticks become a sunny cottage garden full of pink and white cosmos flowers; the white spheres are big glittering water droplets from a garden sprinkler, in slow motion, close to the lens. The brown rectangle is an old weathered wooden door with ivy, and the gold oval is an antique brass keyhole plate; the camera passes through the keyhole. Inside, a warm farmhouse dining room with a long oak table and a long line of white dominoes with black dots, huge next to the lens, that fall one by one. Soft natural sunlight, shallow depth of field, cinematic, no text.
```

4. Gera. Em uns 2 minutos sai o vídeo realista com a mesma câmera do Blender.

**Truque:** diz no pedido o que cada forma do rascunho vira ("a cápsula amarela é uma abelha", "o retângulo marrom é uma porta"). É isso que faz a IA respeitar o movimento.

## Quanto custa
- Blender: grátis.
- Google Flow: dá 50 créditos grátis por dia. A edição de vídeo com o Omni 1.2 Flash gasta 3 créditos por segundo em 720p, então no grátis dá pra fazer clipes de até 10 s (30 créditos). Vídeo de 15 s e download em 1080p pedem um plano do Google AI (o mais barato custava R$ 24,99/mês em dezembro de 2026).

## Pra criar a tua
Troca a abelha e o caminho no pedido da cena: um carro de brinquedo passando por baixo do sofá, um avião de papel atravessando a cidade, uma bolinha descendo uma escada. O Claude monta o rascunho, o Flow pinta.
