# Servidor aberto: o checklist pra trancar o teu antes que os robôs achem

Este é o material do vídeo "E se tu deixasse um servidor aberto pra internet inteira?". Em uma pesquisa da Sophos, um servidor de teste em São Paulo foi atacado 52 segundos depois de entrar no ar. Não é exagero: robôs varrem a internet inteira o tempo todo.

Se tu subiu um site ou app com IA num servidor (VPS) com Ubuntu, segue os passos abaixo na ordem. No fim tem um pedido pronto pra colar no Claude Code, que faz a conferência contigo.

> **Antes de começar:** deixa uma janela do terminal conectada no servidor o tempo todo. Se algum passo der errado, tu ainda tem por onde entrar pra desfazer.

## 1. Vê o que está aberto

No servidor:

```bash
sudo ss -tlnp
```

Cada linha é uma porta escutando. O normal num site é só: **22** (SSH), **80** e **443** (o site). Se aparecer 2375, 3306, 5432, 6379, 8080, 27017 escutando em `0.0.0.0`, isso está aberto pro mundo inteiro.

## 2. Liga o firewall (UFW) sem te trancar fora

A ordem importa: libera o SSH **antes** de ligar.

```bash
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx Full'      # só se o teu site usa nginx (portas 80 e 443)
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw enable
sudo ufw status verbose
```

Com `default deny`, toda porta que tu não liberou fica muda: o robô não recebe nem a resposta de "porta fechada".

## 3. Entra com chave, não com senha

No **teu computador** (não no servidor):

```bash
ssh-keygen -t ed25519
ssh-copy-id usuario@IP-DO-SERVIDOR
```

Abre uma janela nova e testa `ssh usuario@IP-DO-SERVIDOR`. Só se entrar sem pedir senha, desliga a senha no servidor:

```bash
echo -e "PasswordAuthentication no\nPermitRootLogin prohibit-password" | sudo tee /etc/ssh/sshd_config.d/99-sem-senha.conf
sudo systemctl restart ssh
```

Os robôs ficam tentando `admin`, `root`, `ubuntu` com senhas óbvias. Sem senha, não tem o que adivinhar.

## 4. Tira o `.env` de onde o site mostra

O primeiro arquivo que os robôs pedem num site é o `.env`, onde ficam as senhas e chaves do app.

- O `.env` nunca fica dentro da pasta pública (ex.: `/var/www/html/`). Deixa numa pasta fora dela, como `/home/app/`.
- No nginx, bloqueia arquivo escondido (mantendo o `.well-known`, que o certificado usa), dentro do bloco `server`:

```nginx
location ~ /\.(?!well-known) {
    deny all;
}
```

Testa de fora: `curl -I https://teusite.com/.env` tem que responder 403 ou 404, nunca 200.

## 5. Cuidado com o Docker: ele passa por cima do UFW

Porta publicada com `docker run -p 8080:80` fica aberta pra internet **mesmo com o UFW bloqueando**. A própria documentação do Docker avisa isso.

- Publica só pra dentro do servidor e deixa o nginx na frente:

```bash
docker run -d -p 127.0.0.1:8080:80 meu-app
```

- No `docker-compose.yml`, o mesmo: `"127.0.0.1:8080:80"`.
- Nunca deixa a API do Docker (porta 2375) aberta. Quem acha ela liga um minerador de cripto no teu servidor.

## 6. Dois extras que valem a pena

```bash
sudo apt install fail2ban unattended-upgrades
```

O `fail2ban` bloqueia quem erra a senha várias vezes e o `unattended-upgrades` instala as correções de segurança sozinho.

## O pedido pronto pro Claude Code

Cola no Claude Code com o terminal já conectado no teu servidor:

```
Quero proteger o meu servidor Ubuntu que está na internet. Trabalha em duas fases.

FASE 1 (só leitura, não muda nada):
1. Lista as portas escutando (sudo ss -tlnp) e me diz quais estão abertas pra internet e o que roda em cada uma.
2. Mostra o status do UFW, se o SSH aceita senha, se o root entra por SSH,
   containers do Docker com porta publicada em 0.0.0.0 e se existe algum .env dentro da pasta pública do site.
3. Me entrega uma lista do que está arriscado, do mais grave pro menos grave.

FASE 2 (só depois que eu aprovar cada item):
- Libera o OpenSSH no UFW ANTES de ligar o firewall, nunca o contrário.
- Antes de desligar o login por senha, confirma comigo que eu já entro com chave numa janela nova.
- Para portas do Docker, troca para 127.0.0.1:PORTA e mantém o nginx na frente.
- Depois de cada mudança, me mostra como testar de fora que funcionou.
Não apaga nada e não reinicia o servidor sem me perguntar.
```

## Fontes

- Sophos, "Exposed: Cyberattacks on Cloud Honeypots" (2019): honeypot em São Paulo atacado em 52 segundos; média de 13 tentativas por minuto por servidor. https://www.sophos.com/en-us/press/press-releases/2019/04/cybercriminals-attack-cloud-server-honeypot-within-52-seconds
- Durumeric, Wustrow e Halderman, "ZMap: Fast Internet-wide Scanning" (USENIX Security 2013): a internet IPv4 inteira em menos de 45 minutos. https://zmap.io/paper.pdf
- Scheitle et al., "The Rise of Certificate Transparency and Its Implications on the Internet Ecosystem" (IMC 2018): domínios novos recebem visita minutos depois do certificado sair. https://arxiv.org/pdf/1809.08325
- SANS Internet Storm Center, "Increased Number of Configuration File Scans" (2023): `/.env` é o arquivo mais pedido pelos robôs. https://isc.sans.edu/diary.html?date=2023-05-03
- Documentação do Docker, "Packet filtering and firewalls": portas publicadas não passam pelas regras do UFW. https://docs.docker.com/engine/network/packet-filtering-firewalls/
- Trend Micro e Datadog: campanhas que procuram a API do Docker aberta (2375) e instalam minerador de cripto.
