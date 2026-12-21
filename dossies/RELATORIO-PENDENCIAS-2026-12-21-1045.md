# Relatório do que falta, 21/12/2026, 10h45 (Brasília): fim do chat "WAS Inicial 67"

## Feito no chat 67 (tudo só no espelho, conferido em was-mirror.webflow.io, temas claro e escuro, tema de volta no escuro)
- **Redirecionamento /servicos/burocracia (404):** causa achada. A regra genérica da leva 4 `/(.*)/burocracia(.*) → /%1/travel-requirements%2` também pega o `/servicos`. A API de 301 do Webflow só funciona no plano Enterprise (testado: recusado), então a correção é no painel: CSV `backup-webflow/slugs-ingles-2026-12-20/redirects-2026-12-21-leva5.csv` (829 regras = leva 4 + 4 regras de /servicos/burocracia antes da genérica) e passo a passo `PASSO-A-PASSO-LEVA5.md`. Pendência **B23 (C)**, para fazer junto com a B20.
- **Velocidade da home (pedido do Alberto 10h06, prioridade):** medição em `backup-webflow/home-velocidade-2026-12-21/LEIA.md`. Corrigido: **capa-mapa 1.1.1** (registro wascapamapaw 1.1.1, head da home) faz as fotos lazy das faixas de #materias-home só aparecerem depois do rodízio (DOMContentLoaded + 80 ms; trava 6 s). Antes, ~1 MB de fotos escondidas baixava em toda visita (castelos 700 KB, auroras, reportagem sorteada, faixa-reportagens). Conferido nos 2 temas. Pendência **C24**: desligar o reCAPTCHA do site (~360 KB e um script que bloqueia o desenho em todas as páginas).
- **Europa, 4 destinos novos** (gerador `e67.py` a `e70.py`; detalhes no `LEIA.md` da pasta):
  - Luxemburgo: Mullerthal Trail (`mullerthal-trail`, item `6b29265e208faa8bb02ec706`), ícone expedição (sem parque nacional).
  - Macedônia do Norte: Galičica (`galicica-national-park`, `6b292858d76704eb29d2e57f`).
  - Malta: Dwejra, Gozo (`dwejra-gozo`, `6b292a4490d446fa625ebf60`), ícone mergulho.
  - Moldávia: Orheiul Vechi (`orheiul-vechi`, `6b292c2ce6b75194de622778`), ícone caverna, modo normal (nível 2; Transnístria nível 3 fora do destino).
  - `v1/alerta/destinos-paises.json`: lu, mk, mt, md.

## O que falta, por ordem da fila
1. **(rápida)** Depois das 17h40 de 21/12: conferir a 2ª rodada do Plantão (tarefa trig_01DfziCKBnMNU37YakTSShhn): rodou? gravou propostas? pediu aprovação?
2. **(rápida)** Contraste 4,46 no tema claro, em TODAS as páginas de destino: a legenda do semáforo (`p.dw-small` com ■) e o crédito "Foto: Wikimedia Commons…" (também `dw-small`). Corrigir com um `html[data-tema="claro"] .dw-small{color:…}` mais escuro numa versão nova do tema (ou do ajustes), conferir em 2 ou 3 destinos.
3. **(rápida, possível)** Home: juntar o CSS dos 5 scripts pequenos do head (waslinkazul, wascards2e5col, wasrolagemmelhorar no site; wasradarabas, wasinuitcapa na home) numa versão nova do tema e tirar os 5 registros: menos 5 pedidos bloqueantes na 1ª visita (250–440 ms cada). Ler os 5 fontes primeiro (no navegador o texto vem "[BLOCKED]"; usar o backup `backup-webflow/tema-claro-2026-12-13/site-scripts.json` ou o `home-scripts-antes.json`).
4. Quando o Alberto avisar que está no computador: **B20** (capa no Designer; tira também a foto antiga capa-v12 que ainda baixa), **B23** (Import da leva 5 de 301), **C18** (wasreportagenshome), **C24** (reCAPTCHA). Depois: publicar só o espelho, tirar o wascapamapaw da home (B20) e testar.
5. **Europa, seguir a fila** (próximo gerador **e71**): Mônaco (candidato: Reserva Marinha do Larvotto, ícone mergulho, ou área de montanha vizinha), Montenegro (Durmitor), Noruega, Países Baixos, Polônia (Białowieża), Reino Unido, República Tcheca, Romênia… Ritmo real: ~8 min por destino.
6. **Resto da FILA-TRABALHO.md** (Neste dia, exploradores dos Polos, Laços de aventura, Destaque do dia na home etc.).
7. **Grande reportagem do Heinz Stücke** (`ferramentas/reportagens/heinz-stucke-PROMPT.md`): por último.
- Sem prioridade: guia completo do Carnê ATA (link nos dois sentidos com #equipamento); widget no celular para aprovar o Plantão.

## Pendências com o Alberto (PENDENTES-ALBERTO.md)
- C24 (nova): desligar o reCAPTCHA dos formulários do site para a home e o resto carregarem mais rápido, ou manter?
- B20, B23, C18: quando ele estiver no computador; ele avisa e decidimos juntos. Não cobrar antes.
- Foto de Oleg e Sophie Bely: pedida ao Igor; aguardar.
