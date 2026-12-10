# O Claude escreve teu LinkedIn (skill grátis, testada)

Testei em 09/12/2026 a **linkedin-agent-skill**: 11 skills grátis (licença MIT) que rodam dentro do Claude Code.

Repositório: https://github.com/Jakeschincariol/linkedin-agent-skill

## Como instalar (sem terminal)
No app do Claude no computador, abre a aba **Code** e cola:

```
https://github.com/Jakeschincariol/linkedin-agent-skill

Instala essa skill e confirma que o /li-post funciona.
```

Ele instala as 11 skills: `/li-post`, `/li-profile`, `/li-plan`, `/li-human`, `/li-comment`, `/li-reply`, `/li-carousel`, `/li-repurpose`, `/li-dm`, `/li-inbox` e `/li-audit`.

**Antes do primeiro post**, pede pra ele montar a tua voz. Sem isso, o texto sai com a cara de todo mundo:

```
Lê estes 3 posts meus e escreve o meu voice.md em ~/.claude/linkedin/: [cola os 3 posts]
```

## 3 pedidos prontos em português

**1. O post**
```
/li-post Escreve em português do Brasil, no meu jeito de falar. A ideia: [o que aconteceu, com quem e qual foi o resultado, com número se tiver]. Me dá as 3 opções de primeira linha e o post inteiro.
```

**2. A nota do teu perfil**
```
/li-profile Responde em português. Aqui está meu perfil do LinkedIn: título, sobre e as duas últimas experiências. [cola o texto]. Dá a nota de 0 a 100 e reescreve primeiro o que perdeu mais ponto.
```

**3. A tua semana**
```
/li-plan Responde em português. Eu vendo [o que tu vende] para [quem compra]. Esta semana aconteceu: [2 ou 3 fatos reais]. Monta minha semana: o que postar, em que dia e hora, e com quem interagir.
```

## O que eu vi no teste
- **Ela não publica nada.** Li o código: as skills só escrevem o texto. Não entram no teu LinkedIn, não comentam sozinhas e não mandam mensagem. Quem copia e posta é tu.
- **Escreve bem em português** quando tu pede em português, e não inventa número: onde falta um dado, ela deixa `{{teu número}}` pra tu preencher.
- **O "tira a cara de IA" (/li-human) funciona pela metade em português.** Ele limpa travessão, aspas curvas e caracteres invisíveis. Mas a lista de palavras batidas e a nota de "voz" são em inglês, então um texto em português sempre fica com nota baixa lá. Não confia nessa nota, e não existe garantia de "passar em detector".
- O link no corpo do post derruba o alcance no LinkedIn. Coloca o link no primeiro comentário.

## Cuidados
- Lê tudo antes de postar. O texto é teu nome.
- Não usa as skills de comentário pra comentar em massa: o LinkedIn proíbe automação de conta.
