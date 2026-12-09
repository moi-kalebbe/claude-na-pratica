# 5 MCPs que destravam o Claude Code

Este é o material do vídeo "5 MCPs que destravam o Claude Code". Cada item traz o comando para instalar, o que ele faz e se é grátis. Os comandos foram conferidos na página oficial de cada um em 08/12/2026.

> **Como rodar:** abre o Terminal (ou o terminal do VS Code), cola o comando e aperta Enter. Depois, abre o Claude Code e digita `/mcp` para ver se aparece "conectado".

## 1. Context7: a documentação de hoje
O Claude aprendeu com dados até uma certa data. O Context7 entrega a ele a documentação **atual** da biblioteca que tu está usando (Next.js, React, Supabase…), em vez do que ele decorou no treino.

```bash
npx ctx7 setup --claude
```
O comando faz o login, gera a tua chave grátis e já configura o Claude Code.
**Custo:** grátis. A chave grátis em context7.com/dashboard aumenta o limite de uso.
**Como pedir:** "Monta essa página com Next.js 16. Usa o context7 para ler a documentação atual."

## 2. Playwright: um navegador de verdade
O Claude abre um navegador, clica, preenche formulário e tira print, como uma pessoa faria. Serve para testar o teu site, gravar um passo a passo de uma plataforma ou automatizar uma tarefa chata.

```bash
claude mcp add playwright npx @playwright/mcp@latest
```
**Custo:** grátis, código aberto (Microsoft). Precisa do Node.js 20 ou mais novo.
**Como pedir:** "Abre o meu site em localhost:3000, testa o formulário de cadastro e me diz o que quebrou."

## 3. Firecrawl: puxa o conteúdo de qualquer site
Tu aponta para uma página e ele traz o texto limpo, em Markdown, direto para o teu trabalho. Bom para pesquisa, comparar concorrentes e montar base de conhecimento.

```bash
claude mcp add --transport http firecrawl https://mcp.firecrawl.dev/v2/mcp
```
**Custo:** esse jeito funciona **sem chave**, com limite diário. Ler página (scrape), buscar e converter funcionam assim. Para rastrear um site inteiro (crawl), cria uma conta grátis em firecrawl.dev, que dá 1.000 créditos por mês sem cartão.
**Como pedir:** "Usa o firecrawl para ler essa página e salva o conteúdo num arquivo .md, organizado por títulos."

## 4. HyperFrames: animação estilo After Effects
O Claude cria vídeo e motion graphics escrevendo código (HTML + animação) e renderiza em MP4. É o que eu uso para as animações dos meus vídeos.

O HyperFrames entra no Claude Code como plugin (com as skills), não como um comando `mcp add`:
```bash
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```
Também dá para instalar só as skills, com `npx skills add heygen-com/hyperframes`.
**Custo:** grátis, código aberto (HeyGen). Precisa do Node.js 22 e do FFmpeg instalados.
**Como pedir:** "Faz uma abertura de 5 segundos com motion graphics escrito DIA DE LANÇAMENTO, fundo azul, e renderiza em MP4."

## 5. Chrome: o Claude nas tuas abas abertas
Com a extensão **Claude in Chrome**, o Claude trabalha no teu próprio navegador, nas abas que tu já tem abertas e logadas. Ele vê o que tu está vendo, navega entre as abas e testa as aplicações que tu criou.

1. Instala a extensão **Claude in Chrome** na Chrome Web Store.
2. No terminal, abre o Claude Code com:
```bash
claude --chrome
```
Para deixar sempre ligado, digita `/chrome` dentro do Claude Code e escolhe ligar por padrão.
**Custo:** a extensão é grátis, mas precisa de um plano pago da Anthropic (Pro ou Max) e do login com `/login`.
**Como pedir:** "Olha a aba do meu app, testa o botão Enviar e me diz por que o e-mail não salva."

## Cuidados
- **MCP demais pesa:** cada MCP ligado ocupa espaço na conversa. Deixa ligado só o que tu usa no projeto (`/mcp` mostra e desliga).
- **Navegador logado:** no Chrome, o Claude age com a tua conta. Revisa antes de deixar ele enviar, comprar ou apagar alguma coisa.
- **Dados de terceiros:** respeita os termos de uso do site antes de puxar conteúdo em volume com o Firecrawl.

---
Segue [@moiseskalebbe](https://www.instagram.com/moiseskalebbe/): todo dia eu trago dicas de IA.
