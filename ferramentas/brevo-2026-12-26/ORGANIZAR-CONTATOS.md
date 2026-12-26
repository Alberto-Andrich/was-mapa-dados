# Organizar os contatos da newsletter

Escrito em 26/12/2026. Isto não é parecer jurídico. O diretor jurídico da WAS deve ler antes do primeiro envio.

> **A lista nunca entra neste repositório.** Ele é público: qualquer pessoa lê. Também não vai no chat. Guarde a planilha no Google Drive da WAS, aberta só para você.

## A pergunta que decide tudo

**"Consigo mostrar que esta pessoa pediu para receber?"** Se não, ela ainda não entra.

## Os três grupos

### VERDE: pode entrar
Pediu para receber, sabia que era da WAS, há menos de 2 anos, e há prova.

- Quem se inscreveu no **"Avise-me"**. O texto cita só o lançamento e as newsletters da WAS, e o formulário guarda o texto aceito e a língua.
- Quem se inscreveu na **newsletter do site** e marcou o aceite: entra só para notícias da WAS. Esse aceite fala também em "seus parceiros" e "ofertas e promoções"; não use para isso (pergunta 79). Peça a opinião do diretor jurídico sobre ele.

### AMARELO: convite individual antes
Há contato real, mas sem prova, ou é antigo.

- Autorizou há mais de 2 anos.
- Participou de campanha, evento ou live da WAS; deu o e-mail de boca ou em cartão pessoal.
- Amigos, parentes, colegas, colaboradores, fotógrafos, embaixadores.

**Como convidar:** uma mensagem pessoal, para uma pessoa, com o link da inscrição. Só entra quem se inscrever. Quem não responde fica de fora; não insista. Nada de disparo em massa nem cópia oculta para muitos.

Os agradecimentos dos 10 anos, que já são individuais, podem levar essa frase no fim:

> Se quiser receber as notícias da WAS por e-mail, inscreva-se aqui: [link]. Se não quiser, não precisa fazer nada.

A Brevo aceita que uma organização importe os próprios membros. Use isso só para associados atuais, com registro. Na dúvida, amarelo.

### VERMELHO: não entra
- Lista comprada, alugada, emprestada ou recebida de terceiros.
- E-mail copiado de site, rede social ou de mensagem com vários destinatários.
- Quem pediu para sair, em qualquer época.
- Endereços gerais, como info@ ou contato@.
- Endereço que já voltou como inexistente.
- Menores de idade, se você souber. A LGPD tem regra própria (art. 14).
- Quando você não lembra de onde veio.

Regras da Brevo: [Build a legitimate contacts database](https://help.brevo.com/hc/en-us/articles/213405965-Build-a-legitimate-contacts-database-for-optimal-deliverability-and-compliance), consulta em 26/12/2026. A própria Brevo diz: em dúvida, não importe.

## A planilha

Faça duas abas ou, melhor, dois arquivos: **TRABALHO** (tudo) e **IMPORTAR** (só os verdes, uma aba só).

| Coluna | O que pôr | Vai para a Brevo? |
|---|---|---|
| EMAIL | um endereço por linha | sim |
| FIRSTNAME | nome | sim |
| LASTNAME | sobrenome | sim |
| LINGUA | PT, EN, ES ou FR | sim |
| PAIS | só se a pessoa disse; não adivinhe | sim |
| ORIGEM | Avise-me, Newsletter do site, Convite | sim |
| DATA_AUTORIZACAO | DD-MM-AAAA | sim |
| TEXTO_AUTORIZACAO | versão do texto aceito, ex.: AVISEME-2026-12 | sim |
| PROVA | onde está a prova | não |
| GRUPO | VERDE, AMARELO, VERMELHO | não |
| CONVITE_EM | data do convite individual | não |
| OBSERVACAO | o mínimo; nada de saúde, religião ou política | não |

### Exemplo (pessoas inventadas; example.com não é endereço real)

| EMAIL | FIRSTNAME | LASTNAME | LINGUA | PAIS | ORIGEM | DATA_AUTORIZACAO | TEXTO_AUTORIZACAO | PROVA | GRUPO |
|---|---|---|---|---|---|---|---|---|---|
| fulana@example.com | Fulana | Fictícia | PT | Brasil | Avise-me | 23-12-2026 | AVISEME-2026-12 | Exportação do Webflow | VERDE |
| john.fake@example.com | John | Fake | EN | | Evento de 2019 | | | Nenhuma | AMARELO |
| beltrano@example.com | Beltrano | Inventado | ES | | Pediu para sair | | | E-mail dele | VERMELHO |

### Cuidados com o arquivo
- Formato .CSV em UTF-8 (para os acentos) ou .XLSX, com uma aba só.
- Na Brevo, deixe a data em DD-MM-YYYY, igual à da planilha.
- Nomes de campo só com letras, números e sublinhado: LINGUA, não LÍNGUA.
- **Telefones ficam de fora.** O plano grátis não tem WhatsApp, e autorizar e-mail não é autorizar WhatsApp.
- [Fonte: arquivo](https://help.brevo.com/hc/en-us/articles/208729849-Create-a-file-to-import-your-contacts) e [campos](https://help.brevo.com/hc/en-us/articles/10617359589906-Create-and-manage-custom-contact-attributes), consulta em 26/12/2026.

## A ordem do trabalho

1. Exporte "Cadastrar Mailing" do Webflow. Guarde o original sem mexer: ele é a prova.
2. Tire os testes e os repetidos.
3. Marque VERDE, AMARELO ou VERMELHO.
4. Importe só os verdes.
5. Convide os amarelos aos poucos, um por um.
6. Guarde a lista de quem saiu. Ela impede que a pessoa volte por engano.

## O que a LGPD pede, em palavras simples

| Regra | Na prática |
|---|---|
| Autorização livre, informada e clara, para uma finalidade (art. 5º, XII) | Caixa desmarcada, texto curto |
| Finalidade certa; autorização genérica é nula (arts. 6º, I, e 8º, § 4º) | "Newsletters da WAS", não "assuntos em geral" |
| Quem prova é a WAS (art. 8º, § 2º) | Guardar data, origem e texto |
| Sair é grátis e fácil, a qualquer hora (art. 8º, § 5º) | Link em todo e-mail |
| Dizer quem usa os dados e com quem divide (art. 9º) | Política de privacidade citando a Brevo |
| Só o necessário (art. 6º, III) | Não pedir o que não vai usar |
| Apagar quando a pessoa pede, com exceções (arts. 16 e 18) | Responder ao pedido e anotar |
| Proteger os dados (art. 46) | Segunda proteção na conta; planilha fechada |
| Regras para dados fora do Brasil (art. 33) | A Brevo guarda na União Europeia: o jurídico deve ver |

Fontes, consulta em 26/12/2026: [Lei 13.709/2018, Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm); [direitos do titular, ANPD](https://www.gov.br/anpd/pt-br/assuntos/titular-de-dados-1/direito-dos-titulares); [onde a Brevo guarda os dados](https://help.brevo.com/hc/en-us/articles/360001005510-Data-storage-location).

**Leitores de outros países** podem ter outras leis (na Europa, o GDPR). Não estudei cada uma. O caminho mais seguro é o mesmo para todos: pedido claro, confirmação dupla, prova e saída fácil.
