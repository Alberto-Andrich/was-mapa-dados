# Cloudflare na frente de worldadventuresociety.org (33-B), 22/12/2026
Não publica nada no site. Domínio registrado na Locaweb (Alberto, 22/12 5h32). Lançamento: 31/12.

## DNS público hoje (conferido 22/12/2026, 5h35, só leitura)
| Tipo | Nome | Valor | No Cloudflare |
|---|---|---|---|
| NS | @ | ns1, ns2, ns3.locaweb.com.br | trocar na Locaweb (passo 4) |
| A | @ | 198.202.211.1 (Webflow) | trocar por CNAME @ -> cdn.webflow.com, nuvem cinza primeiro |
| CNAME | www | cdn.webflow.com | igual, nuvem cinza primeiro |
| MX | @ | 1 aspmx.l.google.com · 5 alt1 e alt2.aspmx.l.google.com · 10 alt3 e alt4.aspmx.l.google.com | igual (e-mail é Google) |
| CNAME | pop | mail.ita.locamail.com.br | igual, cinza |
| CNAME | mail, smtp, imap | pop.worldadventuresociety.org | igual, cinza |
| CNAME | webmail | webmail.ita.locamail.com.br | igual, cinza |
| CNAME | autodiscover | autodiscover.email.locaweb.com.br | igual, cinza |
| CNAME | ftp | worldadventuresociety.org | igual, cinza |
| TXT | _webflow | one-time-verification=06feac5e-133a-4674-80b0-e554f0074818 e one-time-verification=60a44e5a-fca1-4fac-a317-edc046223554 | igual (os dois) |
Sem CAA, sem DNSSEC (DS), sem AAAA, sem curinga. **Pode haver outros nomes que a consulta pública não revela: a lista completa é a da Locaweb (passo 1).**
Achado: não há SPF, DKIM (google/default) nem DMARC visíveis; e-mails da WAS podem cair no spam. Tratar DEPOIS da mudança, conferindo no Google Workspace.

## Passos
1. **Locaweb, print:** Central do Cliente > zona de DNS do domínio. Fotografar TODOS os registros. Nada a mudar.
2. **Cloudflare:** mesma conta do Worker > "Onboard a domain" (Add a domain) > worldadventuresociety.org > plano Free. Ele lê os registros sozinho.
3. **Conferir com o print e a tabela acima.** MX, webmail, pop, mail, smtp, imap e autodiscover iguais. `www` e `@` com nuvem CINZA (DNS only). Anotar os 2 servidores que o Cloudflare mostrar (…ns.cloudflare.com).
4. **Locaweb:** Central do Cliente > Registro de domínio > Administrar > desligar "Usar nameservers da Locaweb" > pôr os 2 do Cloudflare > Alterar. Leva de minutos a 48 h.
5. **Esperar "Active"** e testar: site oficial abre; e-mail envia e recebe.
6. **Ligar a proteção:** `@` e `www` em nuvem LARANJA. Conferir o cadeado do site. Erro 525: voltar para cinza. O Webflow pode mostrar "Update needed": é esperado se o site abre.
7. **Robôs:** bloqueio de treino de IA + robots.txt gerenciado + Bot Fight Mode. Conferir que Google e Bing continuam livres.
8. **Cache do HTML (28 a 30/12):** regra só para páginas públicas, com tempo curto, e limpar o cache a cada publicação. Testar com o site atual antes do lançamento.

Desfazer: nuvem cinza (minutos) ou voltar aos nameservers da Locaweb (até 48 h).
Fontes: help.webflow.com (O2O), locaweb.com.br/ajuda (alterar DNS), developers.cloudflare.com (managed robots.txt).
