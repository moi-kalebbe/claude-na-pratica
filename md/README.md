# Checklist: o que tirar e o que deixar no teu CLAUDE.md

O CLAUDE.md é o arquivo de instruções que o Claude Code lê **toda vez** que começa uma sessão no teu projeto, antes do teu pedido. Regra velha nesse arquivo custa contexto e faz o Claude trabalhar do jeito antigo.

De onde veio a ideia: o Boris Cherny, que cuida do Claude Code na Anthropic, falou na [conversa da Y Combinator](https://www.youtube.com/watch?v=qyPCVqFUyDo). Aos 7 minutos ele diz para, a cada seis meses, apagar o CLAUDE.md, as skills e os hooks e ver o que o modelo faz sozinho. Ele também conta que cortaram mais de 80% do prompt do próprio Claude Code para o Opus 5.

## 1. Antes de tudo: guarda uma cópia
Não apaga nada. Copia o arquivo para `CLAUDE.antigo.md`, ou para uma pasta `arquivo/`. Se algo piorar, volta a linha que fazia falta.

## 2. Pede a auditoria ao próprio Claude Code
Dentro do projeto, roda:
```
/doctor prompt-audit
```
O Claude procura instrução escrita para modelo antigo, arquivo ou comando que não existe mais e regras que se contradizem. Ele te mostra um relatório e não muda nada sem tu pedires. Está na [documentação oficial](https://code.claude.com/docs/en/memory).

## 3. Tira
- [ ] Regra que nasceu de um erro antigo que não acontece mais ("sempre confere X antes de Y").
- [ ] Ordem genérica que qualquer modelo bom já segue ("escreve código limpo", "testa tudo").
- [ ] Regra repetida, ou duas regras que dizem o contrário uma da outra.
- [ ] Explicação longa de algo que o Claude descobre lendo o próprio código.
- [ ] Skills e hooks que tu nem lembras por que criaste.

## 4. Deixa
- [ ] O que a IA não tem como adivinhar: as ferramentas e a stack do projeto, os comandos certos ("roda `npm test` antes do commit").
- [ ] As regras do teu cliente ou da tua empresa (prazo, linguagem, o que nunca pode ir para produção).
- [ ] Onde ficam as coisas ("as rotas ficam em `src/api/`").
- [ ] Instrução concreta e que dá para conferir. "Usa 2 espaços" é melhor do que "formata direito".

A documentação recomenda menos de 200 linhas por CLAUDE.md.

## 5. Testa
Faz a mesma tarefa em duas sessões novas, uma com o arquivo antigo e outra com o enxuto, e compara o resultado. Se o enxuto errou alguma coisa, devolve só a linha que resolve.

## Pedido pronto para colar no Claude Code
```
Lê o CLAUDE.md deste projeto. Separa em três listas: (1) regras que parecem escritas para um modelo antigo ou para um erro que não acontece mais, (2) regras repetidas, vagas ou que se contradizem, (3) fatos do projeto que tu não terias como descobrir sozinho. Propõe uma versão enxuta com menos de 200 linhas. Não edita o arquivo: me mostra a proposta no chat.
```
