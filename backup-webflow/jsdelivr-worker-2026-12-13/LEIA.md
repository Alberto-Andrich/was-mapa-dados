# jsDelivr → Worker (13/12/2026)

## O problema
O jsDelivr passou a recusar o repositório was-mapa-dados ("Package size exceeded 50 MB").
O repositório tem 88 MB, e cerca de 64 MB vêm de 10 cópias de `linha-do-tempo-detalhes.json` em `backup-webflow/`.

## Como ficou cada uso, conferido em 13/12
- **Funcionam:** todos os endereços `@<commit>` em uso no espelho.
  - Waldseemüller (menu v3.25 no rodapé do site; cabeçalho, JSON-LD e OG da página continentes)
  - roteiros (`@943791c`, `@823acf0`)
  - wasrevisao.js (`@9709728`, 152 perfis)
  - mini-mapa-v65 (`@387bc7d`, `@73de87d`, `@32dc150`)
  - radar, neste-dia, acervo e o recurso da linha do tempo (`@345d15e`)
- **Corrigido, o único de risco real:** `continentes-1.0.1.js` buscava as fotos em `@main`. Arquivos novos em `@main` dão 403.
  - Criei `v1/continentes/continentes-1.0.2.js`, com as fotos vindas do Worker.
  - O rodapé da página continentes (6b1ec11f324727c95a950283) agora carrega a 1.0.2 pelo Worker.
- **Sem mudança:** `home-fr.json` e `recordes-dados.json` em `@main` são só reserva. O primeiro endereço é o Worker.
- **Não pode ir para o Worker:** o Worker só serve `v1/`. `revisao/wasrevisao.js` e `roteiros/v1/` ficam no jsDelivr fixado.
  - `roteiros/v1/` nem existe mais no `main`; foi para o repositório was-roteiros.

## Como desfazer
1. Colar `continentes-footer-antes.html` no rodapé da página continentes.
2. Publicar só o espelho.

## Sugestão, não feita
Para o jsDelivr voltar a aceitar arquivos novos, o repositório precisa ficar abaixo de 50 MB. Por exemplo:
- compactar (.gz) as cópias de `linha-do-tempo-detalhes.json` em `backup-webflow/`; ou
- levá-las para um repositório só de backups.

Depende de decisão do Alberto.
