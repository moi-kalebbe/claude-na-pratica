# O Claude monta o teu mês de Reels (3 skills grátis)

Testei em 12/12/2026 com uma cafeteria inventada, só pra demonstração. O Claude lê o perfil da loja, aponta o que falta, pesquisa os Reels que passaram da média no teu nicho e devolve o calendário do mês, com dia, horário, gancho e legenda de cada post.

As três skills são do pacote aberto **instagram-agent-skill**, do Jake Schincariol (licença MIT, grátis): https://github.com/Jakeschincariol/instagram-agent-skill

- **ig-viral**: acha os Reels que estão funcionando no teu nicho e mede quantas vezes cada um passou da média do próprio perfil. Esse número diz mais que as views: perfil pequeno que fez 5× a média achou alguma coisa que dá pra copiar.
- **ig-plan**: monta a semana ou o mês. 4 a 5 posts por semana, pelo menos 3 Reels, sem repetir o mesmo tipo seguido (prova, ensina, opinião, história, oferta), cada um com a fórmula de gancho.
- **ig-caption**: escreve a legenda e confere antes de postar (o que aparece antes do "mais", um pedido só, até 5 hashtags).

Nada é postado sozinho. As skills escrevem; tu posta.

## O que precisa
- O **Claude** (no app, aba Code, num plano pago) ou o **Claude Code**.
- Instalar o pacote: cola no Claude o pedido 1 abaixo, ou no terminal:
  ```bash
  git clone https://github.com/Jakeschincariol/instagram-agent-skill.git
  cp -r instagram-agent-skill/skills/ig-* ~/.claude/skills/
  ```

## Passo a passo
1. **Instala** as skills (pedido 1).
2. **Conta da tua loja pro Claude:** o que tu vende, pra quem, os 3 ou 4 assuntos que tu quer que lembrem de ti, e o que aconteceu de verdade na semana (um cliente, um número, um erro). É disso que sai post bom.
3. **Pesquisa** (pedido 2): passa 6 a 12 perfis do teu nicho e do teu tamanho. O Claude lê os Reels contigo no navegador, sem senha e sem robô, e monta a lista do que funcionou.
4. **Plano do mês** (pedido 3): ele devolve o calendário com dia, horário, formato e gancho.
5. **Legenda:** pra cada post, pede "escreve a legenda do dia X". Revisa e posta.

Dica que vem da própria skill: a hora de postar importa bem menos que os 2 primeiros segundos do Reel. Arruma o gancho antes de ficar trocando horário.

## 3 pedidos prontos

**1. Instalar**
```
https://github.com/Jakeschincariol/instagram-agent-skill
Instala essas skills e confirma que o /ig-plan funciona.
```

**2. Pesquisar o nicho**
```
/ig-viral
Minha loja é <o que tu vende> em <cidade>. Perfis pra olhar: <6 a 12 @>.
Quero saber quais Reels passaram de 3× a média do próprio perfil e qual gancho cada um usou.
```

**3. Montar o mês**
```
/ig-plan
Com a pesquisa acima, monta o meu mês de <mês>: 3 Reels e 2 posts por semana,
com dia, horário, tipo e gancho de cada um. Em português, com "tu".
```

Segue o @moiseskalebbe que toda semana eu testo uma IA por ti.
