# Brevo: passo a passo

Escrito em 26/12/2026. Faça uma etapa por vez. Os nomes dos botões estão em inglês, como nas páginas de ajuda da Brevo; na sua tela podem aparecer em português.

## Em que pé está (o que o repositório mostra)

- **Conta na Brevo:** não há registro de que tenha sido criada. Em 19/12 a pergunta "a chave já está no Cloudflare?" ficou sem resposta. Se você já criou uma conta antes, entre nela e não crie outra.
- **Domínio na Brevo:** nenhum registro de autenticação.
- **E-mail da WAS:** funciona no Google. Em 23/12, às 20h27, o domínio não tinha SPF, DKIM do Google nem DMARC. Não há anotação posterior de que tenham sido postos.
- **"Avise-me" (página da contagem) e newsletter do site:** o "Avise-me" manda para o formulário "Cadastrar Mailing" do Webflow. Nada vai para a Brevo.
- **Antes de ligar o site:** falta responder à pergunta 79 (tirar "e seus parceiros" do aceite da newsletter).

## Três coisas que nunca vão no chat

1. Senha ou código recebido por e-mail ou celular.
2. Chave de API da Brevo.
3. A lista de e-mails, nem em foto da tela.

Antes de mandar uma foto da tela, veja se não aparece nenhuma dessas três coisas.

---

# ETAPA 1: criar a conta (cerca de 10 minutos)

Tudo nesta etapa é **só você** quem faz. Nada aqui mexe no site nem no e-mail da WAS.

### 1.1 Abrir
- Digite no navegador: **www.brevo.com**
- Clique em **Sign up free**.
- Não precisa de cartão. Se pedirem cartão, pare: você saiu do plano grátis.

### 1.2 Cadastrar
- Use o seu e-mail **@worldadventuresociety.org**, não um Gmail.
- Crie uma senha nova, que você não usa em outro lugar, e guarde-a.
- Leia os termos e aceite, se concordar.
- **Deve aparecer:** um aviso de que mandaram um e-mail para você.

### 1.3 Confirmar o e-mail
- Abra a mensagem da Brevo e confirme.
- **Não chegou?** Olhe o spam, espere uns minutos e peça outra. Não crie uma segunda conta.

### 1.4 Preencher o perfil
- Ponha dados verdadeiros da WAS: nome, site **https://www.worldadventuresociety.org**, endereço e telefone.
- Se perguntarem quantos contatos você tem, diga a verdade. Não envie lista nenhuma agora.
- Escolha o plano **Free**.
- Se pedirem um documento ou dado que você não tem, pare e me conte qual é.

### 1.5 Ver se a conta foi liberada
- Abra **app.brevo.com/compliance** e olhe a situação do envio.

| Aparece | Quer dizer | O que fazer |
|---|---|---|
| Validated | Liberada | Nada |
| Pending validation | Esperando a Brevo | Completar o perfil, se faltar algo; depois esperar |
| Under review | Envio parado durante a análise | Esperar; se parecer engano, falar com o suporte |
| Sending restricted | Envio bloqueado | Falar com o suporte |

A Brevo não diz, na página que li, quanto tempo a análise leva. [Fonte](https://help.brevo.com/hc/en-us/articles/360017299259-Understanding-your-email-sending-status-in-the-Deliverability-center), consulta em 26/12/2026.

### 1.6 Avisar
Escreva no chat só isto: **"Conta criada. Está aparecendo: ____"** (a palavra da tabela).

**Pare aqui.** A etapa 2 mexe no domínio e pede calma.

---

# ETAPA 2: proteger a conta e criar o remetente (10 minutos)

**Só você:** senha e códigos.

### 2.1 Segunda proteção
- Vá em **Settings > Security > Two-factor authentication > Enable**.
- Escolha **Authenticator app** (o SMS só aparece para conta já validada). [Fonte](https://help.brevo.com/hc/en-us/articles/360021203440-Secure-your-account-with-Two-Factor-Authentication-2FA)
- Se a tela mostrar códigos de reserva, guarde-os fora do computador.

### 2.2 Remetente
- Vá em **Settings > Senders, Domains, IPs > Senders > Add a sender**.
- **From name:** World Adventure Society pode aparecer cortado (muitas caixas mostram só 20 a 30 letras). Sugestão: **WAS Newsletter**.
- **From email:** um endereço @worldadventuresociety.org que **já existe e que você abre**, porque a Brevo manda para ele um código de 6 números.
- Clique em **Save**, copie o código do e-mail e clique em **Verify sender**. [Fonte](https://help.brevo.com/hc/en-us/articles/208836149-Create-a-new-sender-From-name-and-From-email)
- **O código não chegou?** Confira se o endereço existe no Google e olhe o spam.

---

# ETAPA 3: o domínio (com calma, nós dois juntos)

Esta etapa prova que a Brevo pode enviar em nome da WAS. Sem ela, a Brevo troca o seu endereço por um **@brevosend.com**. [Fonte](https://help.brevo.com/hc/en-us/articles/16045394674066-Troubleshooting-Domain-authentication)

## O que NÃO tocar na Cloudflare

- **MX:** é por onde os e-mails chegam ao Google. Não editar, não apagar.
- **SPF** (texto que começa com `v=spf1`): a Brevo não pede SPF para autenticar o domínio, salvo quem tem IP próprio. Se já houver um, não mude por causa da Brevo. Nunca crie um segundo.
- **DMARC** (nome `_dmarc`): só pode existir um. Se já houver, não troque nem apague: me avise.
- **google._domainkey** e **google-site-verification**, se existirem.
- Registros **A**, **CNAME** e **NS** que já estão lá, e as nuvens laranja.

Regra simples: **só Add record. Nunca Edit, nunca Delete.** Se algo já existir com o mesmo nome, pare.

### 3.1 Tirar a foto de antes
- Na Cloudflare, abra o domínio e vá em **DNS > Records**.
- Fotografe a lista inteira. É o caminho de volta.
- Diga-me se existe: `v=spf1`, `google._domainkey`, `_dmarc`.

### 3.2 Primeiro, o e-mail do Google
Se SPF e DKIM do Google ainda faltarem (era assim em 23/12), eles vêm antes do DMARC.

- **SPF, só se não houver nenhum:** Add record > **TXT** > Name **@** > Content `v=spf1 include:_spf.google.com ~all` > Save. Este valor serve para quem envia só pelo Google. Se outro serviço também envia com @worldadventuresociety.org, avise antes. [Fonte](https://knowledge.workspace.google.com/admin/security/set-up-spf)
- **DKIM do Google:** no Google Admin, **Apps > Google Workspace > Gmail > Authenticate email > Generate New Record**. Copie o nome e o valor para um registro **TXT** na Cloudflare. Só depois de salvar lá, volte e clique em **Start authentication**. [Fonte](https://knowledge.workspace.google.com/admin/security/set-up-dkim)
- Anote o dia e a hora: o DMARC espera **48 horas** a partir daqui. [Fonte](https://knowledge.workspace.google.com/admin/security/set-up-dmarc)

### 3.3 Pedir os registros à Brevo
- **Settings > Senders, Domains, IPs > Domains > Add a domain**.
- Digite **worldadventuresociety.org** (sem www).
- Escolha **Authenticate the domain yourself** ou **Manual**.
- **Não escolha o automático.** Ele entra na sua Cloudflare e põe tudo de uma vez, inclusive o DMARC, antes das 48 horas.
- Algumas contas veem uma tela a mais, **Branded subdomain**. É opcional no plano sem IP próprio. Se não der para pular, pare e me mostre. [Fonte](https://help.brevo.com/hc/en-us/articles/35337929909778-Set-up-your-domain-in-Brevo)

### 3.4 Pôr o código e o DKIM da Brevo (pode ser hoje)
Na Cloudflare, **DNS > Records > Add record**, um de cada vez, copiando da tela da Brevo:

| Registro | Type | Cuidado |
|---|---|---|
| Brevo code | TXT | O nome é @ ou o domínio. Vários TXT no @ podem conviver |
| DKIM 1 | CNAME | **Proxy status desligado** (nuvem cinza) |
| DKIM 2 | CNAME | **Proxy status desligado** (nuvem cinza) |

- Em algumas contas o DKIM é um só, do tipo TXT. Siga o que a sua tela mostrar.
- Deixe o TTL como está.
- Em **DNS > Settings**, a opção **CNAME flattening for all CNAME records** precisa estar desligada. Se estiver ligada, não mude: avise-me, porque ela vale para o domínio todo.
- [Fonte da Brevo](https://help.brevo.com/hc/en-us/articles/12163873383186-Authenticate-your-domain-with-Brevo-Brevo-code-DKIM-DMARC), [fonte da Cloudflare sobre registros](https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/) e [sobre flattening](https://developers.cloudflare.com/dns/cname-flattening/set-up-cname-flattening/)

### 3.5 Pôr o DMARC (48 horas depois do 3.2)
- Só se não existir nenhum `_dmarc`.
- Add record > **TXT** > Name `_dmarc` > Content copiado da Brevo. O valor que ela recomenda é `v=DMARC1; p=none; rua=mailto:rua@dmarc.brevo.com`.
- **Confira que está escrito `p=none`.** Com ele as mensagens são entregues normalmente. Se aparecer `quarantine` ou `reject`, não salve. [Fonte](https://support.google.com/a/answer/10032473)

### 3.6 Conferir
- Na Brevo, clique em **Authenticate this email domain**. Deve aparecer **Authenticated**.
- "Not authenticated yet": espere. Pode levar até 48 horas. Não refaça os registros.
- Mande um e-mail da WAS para um Gmail e responda. Ida e volta têm de funcionar.
- **O e-mail da WAS falhou?** Pare e me mande a foto de antes e a de agora. Compare primeiro os MX.

---

# ETAPA 4: campos e listas (15 minutos)

- **CRM > Contacts > Lists:** crie **WAS Newsletter** e **WAS Teste** (só você e quem aceitar testar).
- Os campos podem ser criados durante a importação. Estão em ORGANIZAR-CONTATOS.md.
- Uma lista só, com o campo **LINGUA**, é mais simples do que quatro listas.

# ETAPA 5: trazer os contatos do "Avise-me" (20 minutos)

1. No Webflow: **Site settings > Forms > Cadastrar Mailing > View submissions > Export all**. [Fonte](https://help.webflow.com/hc/en-us/articles/33961344521235-Form-submissions)
2. Organize a planilha seguindo ORGANIZAR-CONTATOS.md. Tire os testes. **Na coluna ORIGEM, troque "Teaser do lançamento" por "Avise-me"**: é por esse nome que as campanhas do dia 31 filtram.
3. Na Brevo: **CRM > Contacts > Import contacts > Upload a file > Confirm your file**.
4. Ligue cada coluna ao campo certo e clique em **Confirm mapping**. Para o que não quer levar, **Do not import**.
5. Primeiro use só a lista **WAS Teste**, com duas linhas suas.
6. Deixe desligadas as opções **Import empty fields** e **Blocklist**.
7. Só marque a caixa de confirmação se for verdade para **todas** as linhas.
8. **Confirm your import** e depois **See import report**: o número de contatos tem de bater com a planilha.

[Fonte](https://help.brevo.com/hc/en-us/articles/115000719584-Import-your-contacts-to-Brevo)

# ETAPA 6: primeiro envio

- Mande antes para **WAS Teste** e olhe no celular, no computador e nas 4 línguas.
- Confira o link de sair, clicando nele com um endereço de teste.
- Só envie com a conta **Validated** e o domínio **Authenticated**.
- Mais de 300 pessoas: só 300 recebem no dia; o resto você reenvia à mão com **Requeue**, até 300 por dia.
- A Brevo pausa o envio com mais de 2% de endereços inexistentes, 1% de saídas ou 0,2% de reclamações. Por isso as listas antigas não entram. [Fonte](https://help.brevo.com/hc/en-us/articles/360017299259-Understanding-your-email-sending-status-in-the-Deliverability-center)

## O aviso do dia 31

O prazo é apertado. Se SPF e DKIM do Google entrarem em 26/12, o DMARC entra em 28/12 e a Brevo pode levar até 48 horas para reconhecer: 30/12 no pior caso. Falta ainda a liberação da conta, sem prazo publicado.

**Plano B:** se em 30/12 a Brevo não estiver pronta, avise pelo Gmail da WAS, uma pessoa por vez, quem se inscreveu no "Avise-me". Não mande um e-mail só com todos os endereços à vista.

---

# O plano grátis (consulta em 26/12/2026)

| Item | Limite |
|---|---|
| E-mails | 300 por dia; o que sobra não passa para o dia seguinte |
| Contatos guardados | até 100.000 |
| Prazo | sem prazo |
| Usuários | 1 |
| Marca | "Sent with Brevo" em todo e-mail, não sai no grátis |
| Automações | até 2.000 contatos diferentes |
| Não tem | WhatsApp, janelas pop-up, landing pages, teste A/B |

[Fonte: limites do plano grátis](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan). Primeiro plano pago: Starter, a partir de US$ 9 por mês, com 5.000 e-mails por mês ([preços](https://www.brevo.com/pricing/)). Não há motivo para pagar agora.

# O que não achei em fonte oficial

- As telas exatas do cadastro: a etapa 1.2 a 1.4 pode mudar de ordem.
- Quanto tempo leva a liberação da conta.
- A que horas o limite de 300 recomeça.
- Desconto para organizações sem fins lucrativos: a página de preços não fala dele.

As páginas da Brevo foram lidas em cópias guardadas de 25 e 26/12/2026.
