# Relatório do que falta, 21/12/2026, 09h25 (Brasília): fim do chat "WAS Inicial 66"

## Feito no chat 66 (tudo só no espelho, conferido em was-mirror.webflow.io, temas claro e escuro, tema de volta no escuro)
- **Acesso ao repositório:** o modo automático recusou de novo o add_repo com push; o Alberto autorizou às 07h51 e a 2ª tentativa passou (dica 235).
- **Europa, 9 destinos novos** (gerador `backup-webflow/destinos-europa-2026-12-20/gerador/`, `e58.py` a `e66.py`; detalhes no `LEIA.md` da pasta):
  - Estônia: Lahemaa (`lahemaa-national-park`, item `6b290670fb74da596f444e44`).
  - Finlândia: Oulanka / Karhunkierros (`oulanka-national-park`, `6b290852ec44d700c4edd0b7`).
  - França: Vanoise (`vanoise-national-park`, `6b290a19d21d67de9e51dba0`), 1º destino francês do site.
  - Hungria: Aggtelek / gruta de Baradla (`aggtelek-national-park`, `6b290ec9ec44d700c4eff4be`), ícone caverna.
  - Irlanda: Killarney (`killarney-national-park`, `6b2910b71c7dc7feeffc96d3`).
  - Kosovo: Bjeshkët e Nemuna / garganta de Rugova (`bjeshket-e-nemuna-national-park`, `6b291299d9cc940197d0a434`), modo normal, texto neutro sobre o status.
  - Letônia: Gauja (`gauja-national-park`, `6b29144c2c4acac37aa57749`).
  - Liechtenstein: Fürstensteig e Drei Schwestern (`furstensteig`, `6b29160bec44d700c4f1309f`), ícone expedição (o país não tem parque nacional).
  - Lituânia: Istmo da Curlândia (`curonian-spit-national-park`, `6b291923cd0c3e6662948818`).
  - `v1/alerta/destinos-paises.json`: ee, fi, fr, hu, ie, xk, lv, li, lt.
- **Burocracia de viagem, mini mapas nos cards** (pedido do Alberto 08h13; cores 09h08): a silhueta de fundo saiu; entra um mapinha de ~96×72 px no rodapé do card (país em destaque, vizinhos com fronteiras, mar; anel nos pequenos, ponto+anel nos micro-países). Dados `v1/burocracia/minimapas-v2.json` (gerador `ferramentas/burocracia/minimapas.py`, Natural Earth 1:50m). Versões 1.0.16 (nunca aplicada), 1.0.17, 1.0.18 e **1.0.19 (no ar no espelho desde 09h15)**, no rodapé livre da página `6b2740e198044dd0f43c036a`. Backup do rodapé anterior: `backup-webflow/burocracia-2026-12-19/footer-antes-1.0.17.html`. Histórico no `LEIA.md` da pasta.
- **Plantão das 8h40:** rodou às 8h40, gravou 5 propostas às 8h47 (`ferramentas/plantao/propostas-2026-12-21-08h47.json`) e pediu aprovação na conversa da própria tarefa; `v1/plantao/notas.json` ainda sem as novas (esperando o Alberto). A nota automática de História de 21/12 (`ha-2026-12-21-1933`) está no ar.
- Pedido do Alberto (08h00) para o prompt seguinte: começar com o nome do chat em sequência e a autorização clara do repo com push (`dossies/NOTAS-PROXIMO-PROMPT.md`).

## O que falta, por ordem da fila
1. **(rápida)** Conferir a 2ª rodada do Plantão (17h40 de 21/12): rodou? pediu aprovação? E se o Alberto aprovou as propostas das 8h47 (as aprovadas entram no `v1/plantao/notas.json`).
2. **(rápida)** Burocracia: quando o Alberto avaliar os mapinhas (B21), ajustar numa versão nova (1.0.20 em diante; nunca editar 1.0.19) e publicar só o espelho.
3. **(rápida)** Corrigir o redirecionamento quebrado: `/servicos/burocracia` leva a `/servicos/travel-requirements`, que dá 404 no espelho; a página certa é `/travel-requirements`. Achar a regra (CSV de 301 da leva 4 ou tabela P da ponte do tema) e corrigir.
4. **Capa v2, depois que o Alberto fizer o passo a passo do Designer** (B20): conferir o print, publicar só o espelho, tirar o script wascapamapaw da home, conferir a capa nas 4 línguas e nos 2 temas.
5. **Europa, seguir a fila** (próximo gerador **e67**): Luxemburgo, Macedônia do Norte, Malta, Moldávia (conferir aviso; Transnístria pode exigir modo alerta), Mônaco, Montenegro, Noruega, Países Baixos, Polônia (candidato: PN de Białowieża), Reino Unido, República Tcheca, Romênia… Ritmo real: ~8 a 10 min por destino.
6. **Resto da FILA-TRABALHO.md** (Neste dia, exploradores dos Polos, Laços de aventura, Destaque do dia na home etc.).
7. **Grande reportagem do Heinz Stücke** (`ferramentas/reportagens/heinz-stucke-PROMPT.md`): por último.
- Sem prioridade: guia completo do Carnê ATA (link nos dois sentidos com #equipamento); widget no celular para aprovar o Plantão.

## Pendências com o Alberto (PENDENTES-ALBERTO.md)
- B22: aprovar as 5 propostas do Plantão das 8h47 (na conversa da tarefa agendada).
- B21: avaliar os mapinhas da Burocracia 1.0.19 nos dois temas.
- B20: troca da capa no Designer (Image → Code Embed), passo a passo em `backup-webflow/capa-v2-2026-12-21/PASSO-A-PASSO-DESIGNER.md`.
- B3: aprovar ou recusar as propostas do Radar.
- C18: tirar o wasreportagenshome da home (faixa oculta atrás do rodízio) ou deixar?
- Foto de Oleg e Sophie Bely: pedida ao Igor; aguardar.
