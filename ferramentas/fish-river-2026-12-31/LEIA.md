# Fish River Canyon: revisão aprovada (31/12/2026)
**APLICADA e no OFICIAL em 31/12/2026, 13h58 e 14h (Conta 2). O que segue foi escrito antes.**
**Estado:** PREPARADA, nada gravado. Fila: `ferramentas/cms/fila/fish-river-revisao-1.json` (4 línguas, 14 trocas em cada, com trava; muda também `atualizado-em` para 31/12/2026).
**Base:** cópia particular dos destinos de 31/12. As gravações dos links dos parques e do Aconcágua não mexeram neste guia. Se o texto do CMS mudou depois, a gravação para sozinha.
**Desfazer:** gravar `desfaz-fish-river-revisao-1.json` (desta pasta), ou a cópia feita pelo `gravar.py`.

| Ponto | Antes (pt) | Depois (pt) | en | es | fr |
|---|---|---|---|---|---|
| Emergência | 112, polícia 10111, ambulância 10177 | 10111 e pedir ambulância; em Windhoek, 211111; fonte e data | igual | igual | igual |
| Sem sinal | só o aviso | telefone por satélite e seguro com resgate | igual | igual | igual |
| Atestado | no máximo 40 dias antes | recente, exigido pela NWR; confirmar a validade | recent | reciente | récent |
| Lodge | "quem prefere guia" | outro roteiro e acesso; lodge a oeste, Hobas a leste; preço em 2026 | igual | igual | igual |
| Fogueira | nada | proibida | campfires | hogueras | feux de camp |
| Travessias | mais de 20 | cerca de 20, conforme a água | about 20 | cerca de 20 | environ 20 |
| Taxa (ficha e Custos) | adulto estrangeiro 280 | fora da SADC 280 e 180 (9 a 15 anos); SADC 180 e 100 | igual | igual | igual |
| Visto na chegada | sem ressalva | só em postos autorizados, com link da lista | igual | igual | igual |
| Nome Ai-Ais | quente como fogo | água ardente (Ministério do Ambiente) | burning water | agua ardiente | eau brûlante |
| Fontes | | 3 novas (saúde gov.uk, visitnamibia, lodge), 3 rótulos ampliados, data de conferência | igual | igual | igual |

**Fontes lidas:** gov.uk (saúde), diário oficial 8877 (taxas), visitnamibia.com.na e Ministério do Interior (postos de visto), ficha do Ministério do Ambiente na Embaixada na França (fogueira, sem data), meft.gov.na (nome), página do Fish River Lodge.

**Pendente (`grupo-b.json`, fora da fila):** número de saídas de emergência e idade mínima. O PDF da NWR não abriu. A ficha do Ministério, sem data, diz duas saídas e menores de 13 não. Depois de ver o PDF: `python3 ferramentas/fish-river-2026-12-31/monta.py 4,5` (ou só um dos números) escreve `fish-river-revisao-2.json` nesta pasta; gravar depois da fila 1.

**Não mudado:** o campo `resumo` ainda diz "280 dólares namibianos por dia", sem citar a SADC (o `gravar.py` não trava esse campo). O 10177 também está em `skeleton-coast` e `sossusvlei-deadvlei`, nas 4 línguas, e na observação da Namíbia em `v1/emergencia/paises*.json`.
