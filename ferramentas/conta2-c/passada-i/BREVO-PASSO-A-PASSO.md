# E-mail da abertura na Brevo: um clique por linha

Para o Alberto, no Mac, em 30/12/2026. Os botões estão em inglês, como na ajuda da Brevo; na sua tela podem aparecer em português.

## Antes de começar: 4 regras

1. **Até o teste dar certo, a única lista é a WAS Teste.**
2. **Nada pode sair para a WAS Newsletter antes de 31/12, às 21h05 de Brasília.** O portal abre às 20h59, e antes de enviar você confere se ele abriu. Até lá, só os testes, para a WAS Teste.
3. **Nunca clique em Schedule** nas campanhas "Abertura". Esse botão só é usado no teste da parte B e no dia 31, depois das 21h05.
4. Se a tela for diferente do que está aqui, pare e mande uma foto dela, sem mostrar e-mails de pessoas.

## Os textos (deixe esta página aberta)

| Campanha | Subject line | Preview text | Arquivo do desenho | Arquivo do texto simples |
|---|---|---|---|---|
| Abertura PT | O novo portal da WAS está no ar | Mapa da aventura, 500+ destinos e 500+ exploradores e aventureiros, em 4 idiomas. | [HTML](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-pt.html) | [TXT](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-pt.txt) |
| Abertura EN | The new WAS website is live | The Adventure Map, 500+ destinations and 500+ explorers and adventurers, in 4 languages. | [HTML](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-en.html) | [TXT](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-en.txt) |
| Abertura ES | El nuevo portal de la WAS ya está en línea | Mapa de la aventura, 500+ destinos y 500+ exploradores y aventureros, en 4 idiomas. | [HTML](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-es.html) | [TXT](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-es.txt) |
| Abertura FR | Le nouveau portail de la WAS est en ligne | La carte de l’aventure, 500+ destinations, 500+ explorateurs et aventuriers, en 4 langues. | [HTML](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-fr.html) | [TXT](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/modelo/abertura-fr.txt) |

**Só comece depois que a Conta 1 disser: "textos dos e-mails trocados"** (lista no fim). Senão, você vai colar o texto antigo.

---

# Parte A: montar a Abertura PT (30/12)

1. Entre em **app.brevo.com**.
2. Menu da esquerda: **Marketing**.
3. **Campaigns**.
4. **Create campaign**.
5. **Email**.
6. **Regular**.
7. No nome, escreva `Abertura PT`.
8. **Create campaign**. *Você deve ver: uma tela com quatro partes: remetente, destinatários, assunto e desenho.*
9. **Select sender** (ou **Manage sender**).
10. Escolha **WAS Newsletter** (news@).
11. **Save**.
12. **Add recipients**.
13. Em **Send to**, marque **só WAS Teste**. *Você deve ver: 1 ou 2 contatos. Se o número for maior, você está na lista errada.*
14. **Save**.
15. **Add subject**.
16. Cole o **Subject line** e o **Preview text** da tabela.
17. **Save**.
18. **Start designing**.
19. **Create from scratch** (em algumas telas, **Start from scratch**).
20. **HTML custom code**. *Você deve ver: um editor com código.*
21. Em outra aba, abra o link **HTML** da tabela.
22. No GitHub, clique no ícone de dois quadradinhos, **Copy raw file**, no alto do código, à direita.
23. Volte à Brevo e clique dentro do código.
24. **Command + A**, depois **Delete**: o editor fica vazio.
25. **Command + V**. *Você deve ver: a primeira linha é `<!DOCTYPE html>` e, rolando até o fim, a última é `</html>`.*
26. **Save & quit**.
27. Na parte do desenho, três pontinhos **···** > **View the plain text version**.
28. **Edit**.
29. **Command + A**, **Delete**, e cole o **TXT** da tabela (mesmo ícone de copiar).
30. **Save**.
31. Volte a **Marketing > Campaigns**, **sem** clicar em **Schedule**. *Você deve ver: a Abertura PT na lista, como rascunho (Draft).*

**Não mude** `{{ unsubscribe }}` nem `{{ mirror }}`: a Brevo troca os dois por links.

---

# Parte B: testar (30/12)

## Teste rápido, em cada língua
1. Dentro da campanha: **Preview & Test**.
2. Aba **Send test email**.
3. Escolha o seu e-mail. Se ele não aparecer: **Manage test list**, ponha o e-mail e recarregue a página.
4. **Send test**.
5. Abra o e-mail no celular e no computador. Nesse teste, os links param de funcionar uns 30 minutos depois de o e-mail chegar.

## Teste de verdade, só em português
1. **Marketing > Campaigns > Email**.
2. Na linha da Abertura PT, três pontinhos **···** (ou **More action**) > **Duplicate**.
3. Abre uma janela com itens marcados. Deixe **todos** marcados.
4. **Duplicate campaign**.
5. Abra a **cópia** e mude o nome para `TESTE PT`.
6. Confira o nome no alto: tem de ser **TESTE PT**. **Se for Abertura PT, saia.**
7. Olhe os destinatários: **só WAS Teste**, 1 ou 2 contatos. **Se houver outra lista, pare.**
8. **Schedule**.
9. **Send now**.
10. **Send Now** outra vez, para confirmar.

## O que conferir
- [ ] Chegou na caixa de entrada, com o nome WAS Newsletter.
- [ ] O assunto e a prévia estão certos.
- [ ] O mapa aparece e o texto se lê nos temas claro e escuro.
- [ ] O endereço da WAS está no fim.
- [ ] Há **um** link de cancelar e **um** "Ver no navegador". Se houver dois: **Edit settings**, parte **Design**, e veja **Edit default header**, **Edit default footer** e **Enable mirror link**. Corrija nas **4** campanhas Abertura.
- [ ] O link de cancelar abre a página de saída. Não confirme a saída com o e-mail que você quer manter na lista.

**Achou erro?** Corrija na **Abertura PT**, não na cópia já enviada, e faça outra cópia de teste.

**É normal:** os links levam à contagem regressiva, porque o portal só abre no dia 31. O selo "Sent with Brevo" não sai no plano grátis.

---

# Parte C: as outras três (30/12)

1. Repita a parte A com `Abertura EN`, `Abertura ES` e `Abertura FR`, cada uma com a sua linha da tabela.
2. Faça o teste rápido em cada uma.

---

# Parte D: trocar a lista (31/12, à tarde, só se os testes deram certo)

Antes, os inscritos do "Avise-me" têm de estar na lista **WAS Newsletter**, com **LINGUA** e **ORIGEM** preenchidas ([como fazer](https://github.com/Alberto-Andrich/was-mapa-dados/blob/main/ferramentas/brevo-2026-12-26/ORGANIZAR-CONTATOS.md)). Anote quantas linhas do "Avise-me" há na sua planilha: é o total para comparar.

Em cada campanha "Abertura":
1. Abra a campanha e clique em editar os destinatários.
2. Em **Send to**, tire **WAS Teste** e marque **WAS Newsletter**.
3. Deixe **desligado** o **Don't send to unengaged contacts**. Em **Don't send to**, não marque nada.
4. **Advanced options**.
5. **Add a condition**.
6. **+ Add a filter**.
7. Campo **LINGUA**, igual a **PT** (ou EN, ES, FR).
8. Junte a segunda condição com **And**, nunca com **Or**: campo **ORIGEM**, igual a **Avise-me**.
9. **Apply condition**.
10. **Save**.
11. Anote o número de pessoas.
12. Saia **sem** clicar em **Schedule**.

**Conta de conferência:** PT + EN + ES + FR tem de dar o total de inscritos do "Avise-me". Se der menos, pode ser alguém sem língua, com a língua escrita de outro jeito, ou que já saiu da lista (a Brevo não conta quem está bloqueado). Pare e avise.

**Some agora os 4 números. Passou de 300?** Leia "O limite do plano grátis" antes de enviar e decida a ordem.

Quem se inscrever depois desta conferência só recebe se já estiver na lista com LINGUA e ORIGEM. Se entrar depois, use **Send to new contacts**.

---

# Parte E: enviar (31/12, depois das 21h05)

1. **20h59:** o portal abre sozinho.
2. **21h05:** numa janela anônima (**Command + Shift + N** no Chrome), abra os 16 endereços da lista abaixo.
3. **Algo não abriu? Não envie.** Avise no chat. O e-mail pode ir no dia 1º.
4. **Tudo abriu?** Abra a **Abertura PT**.
5. Confira: lista WAS Newsletter e o número anotado.
6. **Schedule**.
7. **Send now**.
8. **Send Now**, para confirmar. **Depois disso não há volta.**
9. Repita com as outras, na ordem que você decidiu.

**Os 16 endereços**

- PT: [início](https://www.worldadventuresociety.org), [mapa](https://www.worldadventuresociety.org/world/adventure-map), [guias](https://www.worldadventuresociety.org/guias-de-destino), [uma foto](https://www.worldadventuresociety.org/world/one-photo-one-story)
- EN: [início](https://www.worldadventuresociety.org/en), [mapa](https://www.worldadventuresociety.org/en/world/adventure-map), [guias](https://www.worldadventuresociety.org/en/guias-de-destino), [uma foto](https://www.worldadventuresociety.org/en/world/one-photo-one-story)
- ES: [início](https://www.worldadventuresociety.org/es), [mapa](https://www.worldadventuresociety.org/es/world/adventure-map), [guias](https://www.worldadventuresociety.org/es/guias-de-destino), [uma foto](https://www.worldadventuresociety.org/es/world/one-photo-one-story)
- FR: [início](https://www.worldadventuresociety.org/fr), [mapa](https://www.worldadventuresociety.org/fr/world/adventure-map), [guias](https://www.worldadventuresociety.org/fr/guias-de-destino), [uma foto](https://www.worldadventuresociety.org/fr/world/one-photo-one-story)

---

# O limite do plano grátis

- São **300 e-mails por dia**, para as 4 campanhas **somadas**. O que sobra não passa para o dia seguinte.
- A Brevo não diz se os testes contam. Por isso, faça os testes em 30/12 e não mande mais nada no dia 31.
- **Se a soma passar de 300:** só 300 pessoas recebem no dia. Nos dias seguintes:
  1. **Marketing > Campaigns > Email**.
  2. Na lista de situação, escolha **Sent**.
  3. Na linha da campanha, três pontinhos **···** > **Send to new contacts** (a ajuda também usa o nome antigo, **Requeue**).
  4. **Confirm**. Só vai para quem ainda não recebeu.
     A campanha não está em **Sent**? Procure em **Suspended**: **···** > **Resume campaign** > **Confirm**.
  5. Repita a cada dia, até acabar.
- **Mande primeiro as campanhas que cabem inteiras.** Exemplo: PT 220 e EN 60 cabem juntas; a próxima fica para o dia seguinte.
- Depois de gastar os 300, a Brevo não deixa agendar para o dia seguinte: espere o limite recomeçar. A ajuda fala em 24 horas. Tente no dia seguinte, depois das 21h30.
- Para mandar tudo de uma vez, só com plano pago. A decisão é sua.

# O que nunca clicar

| Botão | Por quê |
|---|---|
| **Schedule**, antes de 31/12, 21h05 | Leva ao envio. Exceção: a cópia TESTE PT |
| **Schedule for later** | A campanha sai mesmo que o portal tenha um problema |
| **Send at best time**, **Send in batches** | A Brevo escolhe a hora; são de plano pago |
| **Duplicate** numa campanha já enviada à lista de verdade | A cópia vai de novo para quem já recebeu |
| **Resend campaign** | Vai de novo para quem recebeu e não abriu. Não é o **Send to new contacts** |
| **Upgrade** | É compra |

---

# Leitura dos 4 e-mails (29/12)

**Certos:** 500+ destinos (hoje 512), 300+ exploradores (hoje 375), 300+ rotas (301), endereço nas 4 línguas, nenhum [ENDEREÇO DA WAS] sobrando, um link de sair e um de ver no navegador, HTML e texto simples iguais, os 3 atalhos no índice da busca.

**Trocar.** Os 8 arquivos já corrigidos, com o gerador, estão em `passada-i/brevo-modelo/`.
**Conta 1:** copiar os 9 arquivos dessa pasta por cima dos de `ferramentas/brevo-2026-12-26/modelo/`. **Não rodar o `gerar.py` antigo:** ele punha "Brasil" no endereço em inglês e em francês. O novo corrige isso.

A sua decisão de 28/12 põe as línguas nesta ordem: inglês, português, espanhol, francês.

| | Hoje | Trocar por |
|---|---|---|
| PT | português, inglês, espanhol e francês | inglês, português, espanhol e francês |
| EN | Portuguese, English, Spanish and French | English, Portuguese, Spanish and French |
| ES | portugués, inglés, español y francés | inglés, portugués, español y francés |
| FR | portugais, anglais, espagnol et français | anglais, portugais, espagnol et français |
| FR | routes et chemins sur la carte | itinéraires et sentiers sur la carte |
| FR | carte du monde vivante à tourner | carte du monde vivante à faire tourner |
| EN | our gift to round off 10 years | our gift to mark 10 years |
| EN | for the launch notice and the newsletters | to receive the launch announcement and our newsletters |

O português só muda na ordem das línguas.

**Atenção, Conta 1:** o e-mail em português usa `/world/adventure-map` e `/world/one-photo-one-story`. Se `/world` virar `/mundo-was` em português, os dois endereços precisam continuar abrindo.

**Não conferi:** a tela da sua conta (não entrei na Brevo) nem os links no ar, porque o portal está fechado.

**Ajuda oficial da Brevo, lida em 29/12 (cópias de 28 e 29/12):** [criar campanha](https://help.brevo.com/hc/en-us/articles/4413566705298), [colar HTML](https://help.brevo.com/hc/en-us/articles/4672127581074), [testar](https://help.brevo.com/hc/en-us/articles/4741964626066), [filtrar](https://help.brevo.com/hc/en-us/articles/15152720243730), [plano grátis](https://help.brevo.com/hc/en-us/articles/208580669), [reenviar](https://help.brevo.com/hc/en-us/articles/4526670078610). Também [duplicar e retomar](https://help.brevo.com/hc/en-us/articles/4411394977810). O caminho do texto simples vem do guia de 26/12: a página não abriu hoje.
Segunda leitura por outro assistente: 18 pontos, todos atendidos aqui; o aviso no alto do `LEIA.md` fica para a Conta 1.
