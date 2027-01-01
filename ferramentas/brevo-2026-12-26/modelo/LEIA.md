> **Para montar e enviar, siga `ferramentas/conta2-c/passada-i/BREVO-PASSO-A-PASSO.md`. Este arquivo é só referência.**

# E-mail da abertura do portal: como colar, testar e enviar

Escrito em 26/12/2026. Nada foi enviado. Os nomes dos botões estão em inglês, como na ajuda da Brevo; na sua tela podem aparecer em português.

## Os textos de cada língua

| Língua | Assunto (Subject line) | Prévia (Preview text) | Arquivos |
|---|---|---|---|
| PT | O novo portal da WAS está no ar | Mapa da aventura, 500+ destinos e 500+ exploradores e aventureiros, em 4 idiomas. | `abertura-pt.html` e `.txt` |
| EN | The new WAS website is live | The Adventure Map, 500+ destinations and 500+ explorers and adventurers, in 4 languages. | `abertura-en.html` e `.txt` |
| ES | El nuevo portal de la WAS ya está en línea | Mapa de la aventura, 500+ destinos y 500+ exploradores y aventureros, en 4 idiomas. | `abertura-es.html` e `.txt` |
| FR | Le nouveau portail de la WAS est en ligne | La carte de l’aventure, 500+ destinations, 500+ explorateurs et aventuriers, en 4 langues. | `abertura-fr.html` e `.txt` |

## Antes de tudo: o endereço da WAS
No fim de cada e-mail está escrito **[ENDEREÇO DA WAS]**. Troque pelo endereço postal da WAS, nas 4 línguas, no HTML e no texto simples. **Não envie enquanto ele aparecer.**

---

# Parte 1: montar uma campanha (faça primeiro a de português)

1. **Marketing > Campaigns > Create campaign > Email > Regular**. Nome: `Abertura PT`. Clique em **Create campaign**.
2. **Select sender:** escolha **WAS Newsletter** (news@). **Save**.
3. **Add recipients:** por enquanto, só a lista **WAS Teste**. **Save**.
4. **Add subject:** cole o assunto e a prévia da tabela. **Save**.
5. **Start designing > Create from scratch > HTML custom code** (em algumas telas, **Start from scratch**).
6. Abra `abertura-pt.html` num editor de texto, ou no navegador: botão direito, **Ver código-fonte da página**. Copie **tudo**, da primeira à última linha. Não copie a página já desenhada.
7. Apague o que houver no editor da Brevo e cole. Troque **[ENDEREÇO DA WAS]**.
8. **Save & quit**.
9. Texto simples: na parte **Design**, três pontinhos **···** > **View the plain text version > Edit**. Apague, cole o `abertura-pt.txt`, troque o endereço e clique em **Save**.

**Não mude** `{{ unsubscribe }}` nem `{{ mirror }}`. A Brevo troca o primeiro pelo link de sair e o segundo pelo link "Ver no navegador".

# Parte 2: testar

**Teste rápido:** **Preview & test > Send test email > Send test**. Se o seu endereço não aparecer, use **Manage test list**. No plano grátis, os links desse teste param de funcionar cerca de 30 minutos depois que ele chega.

**Teste de verdade, para o link de sair:** envie a campanha à lista **WAS Teste**. Clique em sair só com um endereço seu que possa ficar fora da lista. Depois do teste, **não reaproveite essa campanha**: crie outra para o dia 31.

Confira:
- [ ] Chegou na caixa de entrada, não no spam. Remetente: WAS Newsletter.
- [ ] Assunto e prévia na língua certa.
- [ ] Celular e computador, tema claro e escuro.
- [ ] O mapa aparece. Com as imagens bloqueadas, tudo continua legível.
- [ ] "Ver no navegador" abre o e-mail.
- [ ] "Cancelar a inscrição" abre a página de sair.
- [ ] Só existe **um** link de sair e **um** "Ver no navegador". Se houver dois, a Brevo somou o cabeçalho e o rodapé padrão dela: em **Additional settings**, veja **Edit default header**, **Edit default footer** e **Enable mirror link**.
- [ ] O endereço da WAS aparece no lugar de [ENDEREÇO DA WAS].

**É normal antes da abertura:** o botão e os 3 atalhos levam à contagem regressiva. As páginas só abrem ao público em 31/12, às 20h59 de Brasília. **Nunca** ponha o link secreto do portal no e-mail, nem para testar.

**Selo da Brevo:** no plano grátis, "Sent with Brevo" aparece em todo e-mail e não sai. Só sai em plano pago.

---

# Parte 3: as 4 campanhas do dia 31

### Até 30/12
1. Ponha os contatos na lista **WAS Newsletter**, com os campos **LINGUA** (PT, EN, ES ou FR) e **ORIGEM** preenchidos.
2. Crie `Abertura PT`, `Abertura EN`, `Abertura ES` e `Abertura FR`, cada uma com o seu arquivo.
3. Em cada uma: **Add recipients > WAS Newsletter > Advanced options > Add a condition > + Add a filter**. Condições, as duas juntas ("e", não "ou"):
   - campo **LINGUA** igual a **PT** (ou EN, ES, FR);
   - campo **ORIGEM** igual a **Avise-me**. O e-mail diz "você pediu o aviso": só é verdade para essas pessoas.
   
   Depois, **Apply condition > Save**.
4. **Conta de conferência:** PT + EN + ES + FR tem de dar o total de inscritos do "Avise-me". Se der menos, alguém está sem língua ou com a língua escrita de outro jeito, e não receberia nada.
5. Acerte a hora da Brevo: **Settings > Campaigns > Default settings**, fuso de São Paulo. É esse fuso que vale para o envio, não o da conta.
6. Deixe as 4 prontas e **sem agendar**.

### No dia 31
Os 300 e-mails por dia valem para as 4 campanhas **somadas**. Não faça outros envios nesse dia: não achei escrito se os testes também contam.

| Hora de Brasília | O que fazer |
|---|---|
| 20h59 | O portal abre sozinho |
| 21h05 | Numa janela anônima, abra a página inicial, /en, /es, /fr e os 3 atalhos |
| **Tudo abriu** | Em cada campanha: **Schedule > Send now**. Ordem: PT, EN, ES, FR |
| **Algo não abriu** | **Não envie.** Avise no chat. O e-mail pode sair no dia 1º |

**Recomendação: enviar à mão, depois de ver o portal aberto.** Campanha agendada sai mesmo que o portal tenha algum problema. Se você preferir festejar, mande em **1º de janeiro, às 10h**: o texto continua certo.

### Se passar de 300 pessoas
1. Mande primeiro as campanhas que cabem inteiras. A que estourar entrega só até o limite.
2. No dia seguinte: **Marketing > Campaigns > Email > Sent**, três pontinhos da campanha **> Send to new contacts > Confirm** (antes se chamava **Requeue**). Vai só para quem ainda não recebeu. Repita a cada dia.
3. **Não duplique a campanha:** a cópia vai de novo para quem já recebeu.
4. Depois de gastar os 300, a Brevo não deixa agendar para o dia seguinte: espere o limite recomeçar. Não achei a que horas isso acontece.

### No dia seguinte
Veja o relatório. A Brevo pode parar o envio com mais de 2% de endereços inexistentes, 1% de saídas ou 0,2% de reclamações. Se um número chegar perto, pare e avise.

---

# De onde veio cada coisa

- **Números** (regra em `ferramentas/teaser/REGRA-NUMEROS.md`), contados no índice da busca de 26/12: 503 destinos = 500+; 303 exploradores = 300+. As 301 rotas vêm do teaser 3.1.19 = 300+.
- **Atalhos**, no índice da busca, lidos nas 4 línguas: `/world/adventure-map`, `/guias-de-destino`, `/world/one-photo-one-story`. Em inglês, espanhol e francês entram /en, /es e /fr na frente.
- **Entrada:** quem recebe em português e está fora do Brasil pode cair na língua do país ao clicar no botão, porque a entrada escolhe a língua pelo país. O menu do portal volta ao português. Os atalhos não têm esse desvio.
- **Imagem:** capa do Mapa da aventura (`v1/home/mapa-capa-v2-og-1200.jpg`), da WAS, já servida pelo Worker.
- **Mudar um texto:** em `gerar.py`, e depois `python3 gerar.py`. O programa refaz os 8 arquivos e apaga trocas feitas à mão neles, inclusive o endereço.

**Fontes da Brevo** (cópias de 26/12/2026): [link de sair](https://help.brevo.com/hc/en-us/articles/209553645-Insert-a-custom-unsubscribe-link-in-your-emails), [variáveis](https://help.brevo.com/hc/en-us/articles/4402386448530--Manual-Personalize-your-messages-with-dynamic-content-Brevo-Template-Language), [criar campanha](https://help.brevo.com/hc/en-us/articles/4413566705298-Create-and-send-an-email-campaign), [colar HTML](https://help.brevo.com/hc/en-us/articles/4672127581074-Upload-an-HTML-file-to-design-your-campaign), [texto simples](https://help.brevo.com/hc/en-us/articles/360000486460-How-do-I-create-edit-the-plain-text-version-of-HTML-emails), [testar](https://help.brevo.com/hc/en-us/articles/4741964626066-Preview-and-test-your-email), [filtrar](https://help.brevo.com/hc/en-us/articles/15152720243730-Exclude-and-filter-recipients-from-your-email-campaigns), [fuso](https://help.brevo.com/hc/en-us/articles/208699769-When-I-m-programming-my-campaign-what-is-the-time-zone), [plano grátis](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan), [reenviar](https://help.brevo.com/hc/en-us/articles/4526670078610-Resend-an-email-campaign).

# O que ainda não foi conferido
- O e-mail dentro da Brevo, do Gmail, do Outlook e do celular de verdade. Só foi visto no Chrome, em 375 e 700 px, claro e escuro. O Gmail e o Outlook podem escurecer as cores do jeito deles.
- Os links no ar: o portal ainda está fechado.
- Se `{{ unsubscribe }}` também vira link na versão só texto. Ver no teste.
- As 4 línguas tiveram uma segunda leitura em 26/12/2026, por outro assistente. Nenhuma pessoa nativa de inglês, espanhol ou francês leu.
