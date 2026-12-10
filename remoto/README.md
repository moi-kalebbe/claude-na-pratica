# Teu computador trabalhando por ti, comandado pelo celular

Testei em 09/12/2026 no meu MacBook. Não precisa comprar nada: é o **Remote Control** do Claude Code, que já vem no app do Claude.

O trabalho roda no teu computador, com os teus arquivos. O celular só manda o pedido e acompanha.

## O que precisa
- Um plano pago do Claude: **Pro, Max, Team** (ou Ultra e Enterprise). Com chave de API não funciona.
- O app do Claude no computador e o app do Claude no celular (iPhone ou Android), na mesma conta.
- No Team e no Enterprise, o dono da conta precisa liberar o Remote Control nas configurações de administração.

## Passo 1: deixa o computador acordado
Se o computador dorme, a sessão some do celular até ele acordar.
- **MacBook:** Ajustes do Sistema > Bateria > Opções > liga **"Evitar repouso automático no adaptador de energia quando a tela estiver desligada"**. Deixa no carregador e com a **tampa aberta** (com a tampa fechada e sem monitor, ele dorme mesmo assim).
- **Mac mini ou iMac:** Ajustes do Sistema > Energia > liga **"Evitar repouso automático quando a tela estiver desligada"**.
- **Windows:** Configurações > Sistema > Energia: em "suspender", escolhe **Nunca** quando estiver ligado na tomada.
- O app do Claude precisa ficar **aberto**. Se tu fechar o app, a sessão fica offline.

## Passo 2: liga o Remote Control no app do computador
No app do Claude, abre **Configurações > Code** e liga **"Conectar novas sessões ao Remote Control"** (em inglês: *Connect new sessions to Remote Control*).

A partir daí, toda sessão nova na aba Code aparece no celular. Numa sessão que já está aberta, dá pra ligar só ela: digita `/remote-control` na caixa de mensagem.

## Passo 3: abre o Claude no celular
Abre o app do Claude no celular e toca em **Code**. A sessão do teu computador aparece na lista com um **ícone de computador** e uma bolinha verde quando está online. Toca nela e manda o pedido.

## 3 pedidos prontos pra mandar do celular
**1. Planilha**
```
Abre a planilha [nome do arquivo] na pasta [pasta]. Organiza por mês, soma as vendas e me diz qual mês ficou abaixo da meta. Salva uma cópia nova, não mexe no original.
```

**2. Contrato**
```
Lê o contrato [nome do arquivo] e me lista em tópicos: prazo, multa, reajuste e o que me obriga. Marca o que parecer arriscado. Não altera o arquivo.
```

**3. Relatório da semana**
```
Junta os arquivos da pasta [pasta] desta semana e monta um resumo de uma página em [Word ou PDF], com os números principais. Me avisa quando terminar.
```

## Cuidados
- **Pede pra salvar cópia** quando mexer em arquivo importante. O Claude trabalha nos arquivos de verdade do teu computador.
- Na primeira vez, ele pode pedir permissão pra mexer numa pasta ou rodar algo. **Lê antes de aprovar**, mesmo pelo celular.
- Só tu vês as sessões: elas aparecem apenas na tua conta do Claude.

## Fonte
Documentação oficial do Claude Code: https://code.claude.com/docs/en/remote-control
