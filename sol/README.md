# SOL: como fazer um vídeo 3D sobre um fato real com o Claude

Tu vai sair daqui com um vídeo vertical em 3D, feito em código, sem saber programar. Precisa do Claude Code (no aplicativo do computador) e de uma tarde livre.

## 1. Escolhe um fato que dá pra ver
Um número sozinho não prende. "112 contra 83" vira uma onda passando de uma marca. Pergunta pro Claude:

> Tenho este fato: [cola o fato e o link]. Me dá 5 jeitos de mostrar isso com um objeto se mexendo, sem gráfico. O número tem que ser contado de verdade na tela.

## 2. Confere antes de escrever
> Abre a fonte original de cada número. Me diz a data, o lugar e o que ele não prova. O que não der pra confirmar fica fora.

Foi assim que "recorde de afogamentos" saiu deste vídeo: em 1986 morreu mais gente.

## 3. Escreve a fala
> Escreve uma narração de 80 segundos, umas 200 palavras, como conversa. A primeira frase é o fato mais forte. Termina com algo que a pessoa possa usar.

Lê em voz alta. Onde tu tropeçar, corta.

## 4. Grava a voz
Pode ser a tua, no celular, num quarto fechado. Manda o áudio pro Claude e pede o tempo de cada palavra. As cenas vão ser presas nesses tempos.

## 5. Monta uma cena de cada vez
> Cria uma página com three.js, 1080 por 1920. Cena 1: [descreve o que aparece, de onde a câmera olha e o que acontece]. A cena depende só do tempo, com uma função quadro(t). Me mostra 4 imagens antes de seguir.

Pede imagens paradas primeiro. Consertar nelas leva segundos; no vídeo pronto, leva horas.

## 6. Corrige com pedido concreto
Em vez de "deixa mais bonito", diz: "a onda cobre o número, sobe a câmera" ou "a areia tá cinza, quero areia de praia ao meio-dia".

## 7. Som e vídeo final
> Põe som de mar baixo, um som em cada coisa que se mexe e a trilha bem abaixo da voz. Junta tudo num MP4.

## 8. Olha no celular
Sem som, nos 2 primeiros segundos: dá pra entender? Se não der, volta pra cena 1.

## Pedido pronto pra começar
> Quero um vídeo vertical de 80 segundos, em 3D feito em código, sobre [tema]. Antes de programar: confere os fatos na fonte, escreve a narração e me mostra 3 ideias de primeira cena. Depois monta cena por cena e me mostra imagens paradas pra eu aprovar.
