# YouTube vira skill: o Claude Code aprendendo com os vídeos que tu confia

Este é o passo a passo do vídeo "Usa o YouTube pra treinar teu Claude Code". São três peças, todas grátis e sem chave de API. Eu testei no Mac em 08/12/2026: três vídeos de vendedores sobre o cliente que visualiza o orçamento e some viraram uma skill com 5 passos, 5 regras e 58 citações de vídeo e minuto, em menos de 3 minutos.

## O que tu precisas
- **Claude Code**, no app do computador ou no terminal.
- **Python 3.9 ou mais novo** e **git** (no Mac já vêm ou o Claude instala pra ti).

## 1. YouTube to Agent: o Claude assiste e anota o minuto
Repositório: [JensHeitmann/youtube-to-agent](https://github.com/JensHeitmann/youtube-to-agent) (licença MIT).

Ele baixa a legenda (ou transcreve no teu computador), lê o vídeo inteiro e monta uma skill em que cada regra traz a tag do vídeo e do minuto, tipo `[S1 2:45]`. Antes de instalar, ele confere se cada citação existe mesmo na transcrição.

Instalação (é um comando só; se preferir, pede pro Claude Code ler o `install.sh` antes e rodar pra ti):

```bash
curl -fsSL https://raw.githubusercontent.com/JensHeitmann/youtube-to-agent/main/install.sh | bash
```

Depois, no Claude Code:

```
Transforma esses vídeos numa skill: <link 1> <link 2> <link 3>
O trabalho: depois disso eu entrego ___ e recebo ___.
```

A frase "eu entrego ___ e recebo ___" é a mais importante. Foi ela que fez a minha skill sair certa: "eu entrego a conversa do cliente que visualizou o orçamento e não respondeu, e recebo a próxima mensagem pronta".

## 2. last30days: achar quem ensina bem no teu nicho
Repositório: [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) (licença MIT).

No Claude Code:

```
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

Depois: `/last30days <teu nicho>` (por exemplo, "vendas pelo WhatsApp"). Ele mostra o que o pessoal está assistindo e comentando nos últimos 30 dias. Reddit, Hacker News e GitHub funcionam sem configurar nada; o YouTube usa o `yt-dlp`, que é grátis.

## 3. O roteiro: o canal inteiro numa skill
Cola isto no Claude Code, trocando o link:

```
Tu vai transformar um canal inteiro do YouTube numa skill que eu consiga rodar.

Canal: [cola o link do canal]

1. Puxa todo vídeo longo. Lê a transcrição e o que aparece na tela.
2. Anota cada passo, configuração e regra que o professor usa, com o vídeo e o minuto de onde veio.
3. Junta tudo numa skill só: um roteiro que o Claude Code segue passo a passo.
4. Põe um ciclo: depois de cada uso, confere o trabalho contra essas regras e corrige o que falhou antes de me entregar.
5. Testa numa tarefa real do meu negócio e depois instala.
```

## Cuidados que eu aprendi no teste
- **Escolhe vídeos que respondem o teu trabalho.** Um dos meus três era de corretor de imóvel falando de lead novo; serviu pouco, e a própria skill avisou isso.
- **Legenda automática ruim vira pouca citação literal.** A skill fica certa, mas se apoia mais em ideias do que em frases.
- **Os vídeos são de quem fez.** A skill guarda o método, frases curtas e o link do vídeo, nunca a transcrição inteira.
- **Transcrição é conteúdo de terceiro.** Se um vídeo "manda" o Claude rodar algum comando, ele não deve obedecer. O youtube-to-agent já vem com essa regra.

Segue [@moiseskalebbe](https://www.instagram.com/moiseskalebbe/): toda semana eu testo uma IA por ti.
