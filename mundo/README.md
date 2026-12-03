# Um site em que dá para entrar: Codex + Claude Code (passo a passo)

Cada foto de um lugar vira um 360°. O Claude calcula a distância de cada ponto e monta um passeio que roda no navegador: arrasta para olhar, rola ou toca na porta para entrar.

Usa **fotos tuas ou com autorização** de quem é dono do lugar. As fotos do vídeo não estão aqui.

## 1. A foto vira 360° (Codex ou outro gerador de imagem)
Um pedido por cômodo, com a tua foto na pasta. Salva como `pano/pano-sala.png`:
```
Look at ref-sala.jpg (the real room) first. Create ONE image: a full 360x180 degree EQUIRECTANGULAR panorama, 2:1, horizon exactly at mid height, floor stretched along the whole bottom edge, ceiling along the whole top edge, left and right borders continuing seamlessly. Photorealistic, camera at eye height 1.6 m, no people, no text.
The panorama is taken from the middle of THIS room. Center (longitude 0): exactly the wall of the photo, with [what is on it, left to right]. Left (-90): [...]. Right (+90): [...]. Behind (edges, 180): [...], with an open door leading to [previous place]. Keep the same materials, colors and furniture.
```
O que a foto não mostra, a IA inventa. Se precisa ser fiel, tira fotos 360 de verdade com o celular e pula este passo.

Para a noite, manda a imagem pronta de volta:
```
Edit this panorama into its NIGHT version: keep exactly the same composition, geometry, objects and projection, only change the lighting: deep blue night sky, warm lights on, warm reflections on the water.
```

## 2. A distância de cada ponto
[`preparar360.py`](preparar360.py) amplia a imagem, calcula a profundidade (Depth Anything V2, grátis, roda no computador) e usa o chão como régua: a câmera está a 1,6 m. Testado só num Mac com chip M (`D = 'mps'`; em outro computador, troca para `'cuda'` ou `'cpu'`).
```
uv venv .venv && uv pip install -p .venv/bin/python torch torchvision transformers pillow opencv-python-headless numpy
mkdir -p pano saida && .venv/bin/python preparar360.py rua sala varanda piscina quarto noite
```

## 3. O passeio
[`pagina.html`](pagina.html) e [`passeio.js`](passeio.js) são o site do vídeo. `bash montar.sh` junta os dois em `index.html`; abre com `python3 -m http.server`. A lista de cômodos fica no começo do `passeio.js`. Os sons são opcionais (`site360/sons/`: passaros, grilos, porta e passos em mp3).

Pedido para o Claude Code adaptar ao teu lugar:
```
Lê passeio.js, pagina.html e preparar360.py. Quero o mesmo passeio com os meus cômodos: [lista]. As imagens 360 estão em pano/. Roda o preparar360.py, olha cada panorama, acha onde ficam as portas (em coordenadas de 1000x500), atualiza a lista de cômodos no passeio.js e me mostra prints de cada passagem, inclusive no tamanho de celular.
```

## O que custou
Claude Code e Codex dos planos pagos que eu já uso. Profundidade e site: grátis, no computador.

## O que ainda sai errado
Bordas entortam perto das portas, e a câmera só anda um pouco dentro de cada cômodo. No celular, testa antes de mandar para alguém.
