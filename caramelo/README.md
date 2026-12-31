# CARAMELO: os três pedidos pra fazer um cachorro em código com o Claude

Tu não escreve código. Tu cola estes três pedidos no Claude Code, um de cada vez, numa pasta vazia.

## Pedido 1: preparar o computador
> Prepara este computador pra fazer vídeo em C++. Vê se já tem um compilador de C++ e o ffmpeg. Se faltar alguma coisa, me diz o que é e me pergunta antes de instalar. Depois faz um vídeo de teste de 2 segundos, em pé (540×960), com uma bolinha quicando, e me mostra um quadro.

## Pedido 2: a cena
> Escreve um programa em C++, num arquivo só e sem biblioteca de fora, que desenha um vídeo em pé (540×960, 24 quadros por segundo, 4 segundos): um vira-lata caramelo sentado na calçada, à noite, com um muro colorido atrás, latindo duas vezes e abanando o rabo. Estilo massinha: formas arredondadas, marcas de dedo bem visíveis, luz suave e sombra no chão, sem parecer madeira. Ele pisca, inclina a cabeça, e a orelha balança depois do latido. Pode ser sem som. Usa no máximo 4 núcleos do processador e junta os quadros com o ffmpeg.

## Pedido 3: o que salva
> Antes de dar por pronto, tira 8 quadros do vídeo, incluindo os dois latidos, uma piscada e a cabeça inclinada. Abre um por um e olha de verdade. Lista o que está feio ou errado: olho, boca, pata que atravessa o chão, sombra solta, cor estourada, cachorro parado demais. Corrige, renderiza de novo e olha outra vez, até 3 rodadas. No fim, me mostra uma imagem só, com os mesmos quadros antes em cima e depois embaixo, e me diz o que ainda ficou feio.

## Pra trocar o estilo
Depois que a cena estiver boa, pede: "mesmo cachorro, mesma ação, agora de papel recortado". Funcionaram no vídeo: massinha, papel recortado, letreiro de neon, aquarela e bloquinhos. Pede pra guardar o cachorro num arquivo e cada estilo em outro. Assim ele muda a pintura sem mexer no bicho.

## O que saber antes
- **Não usa gerador de vídeo**, então não gasta crédito de gerador. Usa o limite do teu plano do Claude.
- **Leva tempo.** O cachorro do vídeo levou uma tarde inteira até o primeiro filme completo (das 13h às 20h), contando a espera pelo Mac, que estava dividido com outros trabalhos. Os acertos entraram pela noite. No teste simples aqui embaixo, foram uns 8 minutos de trabalho do Claude e quase 6 minutos só pra desenhar os 4 segundos finais, num Mac com 10 núcleos usando 4.
- **Por que C++:** o mesmo quadro (1080×1920) levou mais de 2 minutos em Python puro e uns 2 segundos em C++, no mesmo Mac, usando um núcleo só. Com bibliotecas prontas, o Python fica bem mais rápido do que isso.
- **O primeiro resultado sai feio.** O nosso latia com a pálpebra tapando o olho. O pedido 3 existe por isso.
- No vídeo, o cachorro, a rua e o muro são C++. Legendas, etiquetas, voz e sons entraram depois, com outras ferramentas.

## Teste destes pedidos
Os três foram rodados do zero em 30/12/2026, num agente do Claude que nunca tinha visto este projeto. Funcionou: saiu um caramelo de massinha latindo no muro, em 4 segundos de vídeo.

- **O pedido 3 fez diferença.** Ele achou que o corpo parecia madeira envernizada, que a boca fechada parecia dentadura e que o rabo sumia no muro. Precisou de duas rodadas pra acertar.
- **O que ainda ficou feio:** as marcas de dedo quase não aparecem, e a boca aberta parece colada. O resultado é mais simples que o do vídeo, que teve muito mais idas e vindas.
- **Sai sem som.** O latido do vídeo é gravação de verdade, colocada depois.
- Depois do teste, mudei algumas palavras dos pedidos 2 e 3 pra ficarem mais claros. Essa versão final não foi testada de novo.
