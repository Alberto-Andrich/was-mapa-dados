# "Ajude a melhorar este conteúdo" (10/12/2026)

Pedido do Alberto: um convite, em todas as páginas de conteúdo, para o visitante mandar correções.

## Como funciona
- Script `v1/melhorar/melhorar-1.0.1.js (1.0.0 guardado)`, servido pelo Worker.
- Aparece no fim das páginas de conteúdo (perfis, expedições, destinos, reportagens, guias, filmes etc.), logo antes de "Gostou? Compartilhe". Não aparece na página inicial, no Mapa da aventura em tela cheia, no Monte seu roteiro, na busca, nas páginas de contato e nas de membros.
- O botão "Enviar uma correção" abre, por cima da página, o formulário da página Reporte um erro (/contato/reportar-erro), mostrando só o formulário. O endereço da página vem preenchido. Se a pessoa tiver selecionado um trecho do texto antes de clicar, o trecho vem escrito na mensagem.
- O envio é o do próprio formulário do Webflow ("Contato do Site"): mesmo e-mail de destino (o configurado no Webflow para os formulários) e mesma proteção reCAPTCHA. Nada novo foi criado no Webflow para receber.
- 4 idiomas (o formulário abre na versão do idioma da página).

## Onde foi ligado
O site já usava os 15 scripts permitidos pelo Webflow. Por isso foi criado o script registrado `wasrolagemmelhorar` 1.0.0, que tem exatamente o conteúdo do `wasrolagemiphone` 1.0.0 (ajuste de rolagem no iPhone) e, abaixo dele, o carregador do melhorar-1.0.1.js (1.0.0 guardado). Ele entrou no lugar do `wasrolagemiphone` nos scripts do site (cabeçalho).

## Como desfazer
1. Webflow › Site settings › Custom code (scripts aplicados): tirar `wasrolagemmelhorar` e aplicar de novo `wasrolagemiphone` 1.0.0 no cabeçalho.
2. Publicar.
Alternativa rápida, sem mexer no Webflow: apagar `v1/melhorar/melhorar-1.0.1.js (1.0.0 guardado)` deste repositório (o carregador não acha o arquivo e nada aparece).

## 13/12 18h40: texto novo (melhorar-1.0.2)
Pedido do Alberto (18h31): novo texto do convite (apuração, Conselho Editorial, apoio de IA; convite para enviar correção), revisado e um pouco mais curto, nas 4 línguas. Arquivo `v1/melhorar/melhorar-1.0.2.js`; o script registrado `wasrolagemmelhorar` passou a 1.0.2 (carrega a 1.0.2).
Como desfazer: nos scripts do site, voltar `wasrolagemmelhorar` para a versão 1.0.1 e publicar só o espelho.

## 1.0.3 (13/12, 20h)
Texto mais curto para caber em 3 linhas (PT: sem "nosso", "ela" e "cada vez"; ES e FR equivalentes; EN igual) e seção sem fundo bege dos lados no tema claro. Loader wasrolagemmelhorar 1.0.3. Desfazer: aplicar de novo a versão 1.0.2 do wasrolagemmelhorar e publicar só o espelho.

## 1.0.4 (17/12, 11h12)
Pedido do Alberto (11h08, aprovado às 11h10): "correção" vira "colaboração". Botão "Enviar uma colaboração" (EN "Send a contribution", ES "Enviar una colaboración", FR "Envoyer une contribution"), e o convite passa a chamar também quem tem algo a acrescentar ("Viu um erro, um dado desatualizado ou tem algo a acrescentar? Envie sua colaboração: ..."), nas 4 línguas. O formulário da página Reporte um erro não usa a palavra "correção" e ficou como estava. Arquivo `v1/melhorar/melhorar-1.0.4.js`; script registrado `wasrolagemmelhorar` 1.0.52 (igual à 1.0.51, só troca melhorar-1.0.3 por 1.0.4), aplicado no cabeçalho do site às 11h12; espelho publicado às 11h13 (publishTaskId b0459c61-ded5-4034-8910-b408e608f432) e conferido às 11h14 na página do Sven Hedin.
Desfazer: nos scripts do site, voltar `wasrolagemmelhorar` para 1.0.51 e publicar só o espelho.
