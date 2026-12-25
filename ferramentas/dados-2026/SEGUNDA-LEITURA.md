# Segunda leitura: gnus, baleia, pinguins, Monte Verde e Isabel Godin (25/12/2026)
Nada foi gravado no Webflow nem publicado. Quem leu não escreveu as filas 1 a 4. As trocas novas (gnus-b, Godin, linha do tempo) foram escritas aqui e ainda precisam de leitura por outra pessoa.

## Veredito
| Fila | Veredito | Observação |
|---|---|---|
| dados-2026-1-gnus | **CORRIGIR**: usar `dados-2026-1-gnus-b.json` no lugar | Tudo certo nos gnus; falta "uma das maiores" no Serengeti. A "-b" traz as 36 trocas da original e mais 4 |
| dados-2026-2-baleia-cinzenta | **APROVADA** | |
| dados-2026-3-volunteer-point | **APROVADA** | O guia não fala de gripe aviária (abaixo) |
| dados-2026-4-resumo-masai-mara | **APROVADA**, com cuidado | Sem trava: comparar `resumo_antes` com o CMS antes de gravar |
| dados-2026-5-monte-verde-SO-LER | só `teste` | |

Texto exato da troca nova do Serengeti:
- pt: a maior migração de grandes mamíferos da Terra acontece → uma das maiores migrações de grandes mamíferos da Terra acontece
- en: the largest migration of large mammals on Earth plays out → one of the largest migrations of large mammals on Earth plays out
- es: la mayor migración de grandes mamíferos de la Tierra ocurre → una de las mayores migraciones de grandes mamíferos de la Tierra ocurre
- fr: la plus grande migration de grands mammifères de la planète se déroule → l’une des plus grandes migrations de grands mammifères de la planète se déroule

Não gravar a 1 e a "-b": a segunda pararia na trava.

## Conferido por programa
- Cada "antes" existe uma vez na base (a impressão digital da base bate) e, no caso do Masai Mara, também no backup `gravar-lote-01-2026-12-25-005315`. Aplicar as trocas dá exatamente o corpo da fila. HTML em par. Nenhum travessão longo novo.
- Base do Volunteer Point: cópia de 22/12, a mais nova do repositório.
- Mesmos números, anos e ressalvas em pt, en, es e fr, lidos lado a lado. Sem falante nativo.

## Fatos
| Ponto | Resultado | Fonte |
|---|---|---|
| Gnus: 1,3 milhão de avião; menos de 600 mil por satélite; agosto de 2022 e 2023; setembro de 2025 | Confere (324 a 338 mil e 503 a 533 mil) | Nota de Oxford e resumo do artigo no arquivo de Oxford (ORA) |
| "Os autores não dizem que sumiram" e "falta comparar os dois na mesma época" | Confere: dizem que o próximo passo é voar e fotografar em paralelo | Nota de Oxford; texto dos autores no allAfrica, 21/10/2025 (trecho da busca) |
| Baleia: 17.750 (15.930 a 20.530); pico de 27 mil em 2015 e 2016; motivo em aberto; poucos filhotes | Confere | Relatório NOAA NMFS-SWFSC-737, julho de 2026; trecho da página da NOAA de 15/7/2026 |
| Baleia: 12.890 em 2025 | Confere, com nota: é o valor de 2024/2025 na tabela de 2026; o texto do mesmo relatório traz 12.950 | Mesmo relatório |
| Baleias encalhadas em 2026, algumas magras | Confere | OPB, 20/4/2026, e trecho da NOAA |
| Pinguins: 782 em 15/10/2025, 882 antes | Confere | Trecho do relatório 2025/2026 na busca |
| 1.000 a 1.500 casais, cerca de 95% aqui | Confere | Relatório da temporada de 2020 (Ramsar). O de 2023/2024 diz 1.500 e "mais de 95%" |
| Sudão do Sul: cerca de 5,9 milhões de antílopes, "a maior migração de mamíferos terrestres" | Confere: o Serengeti não pode dizer "a maior" | African Parks (contagem de 2023) |

## Achado de segurança: Volunteer Point e gripe aviária
Houve casos em Volunteer Point e na lagoa vizinha; as restrições foram retiradas em 1/12/2025 (governo das Falklands). Em 18/11/2026 houve teste positivo em Beaver Island e Fitzroy, com revisão marcada para 30/12/2026 (MercoPress, 25/11/2026). Não achei fechamento atual de Volunteer Point, mas a página do governo não abriu. O guia não cita o assunto. Sugestão: uma frase mandando ver o aviso do governo antes de ir. Não escrevi.

## Isabel Godin
Fila `godin-2026-12-25.json` (Perrengues, item 6b1ee54bc0211de1b05a82a9): 6 trocas no corpo por língua (24) e o `resumo` novo.
- **Quem saiu de Riobamba em 1/10/1769 (42):** Isabel, dois irmãos, um sobrinho, três criadas, dois franceses, um criado deles, Joaquim e 31 carregadores indígenas.
- **Voltaram de Canelos:** os carregadores. A carta não conta o destino de cada um.
- **Foram na frente e chegaram a Andoas:** Joaquim e os dois franceses.
- **Ficaram na floresta (8):** Isabel, irmãos, sobrinho, três criadas e o criado. Só ela se salvou.
- **Afogou-se:** o piloto indígena contratado no caminho, fora dos 42.
- **Rota:** Riobamba, Canelos, rio Bobonaza, Andoas, Laguna, Amazonas, Oiapoque (22/7/1770).
- **Versões:** a Wikipédia em inglês abre com "única sobrevivente" de 42, mas conta no corpo que Joaquim sobreviveu. O texto novo mostra isso.
- **Outros erros corrigidos:** não foi a canoa que virou, foi a jangada; "nove dias" passou a "cerca de oito ou nove"; os sapatos eram dos irmãos, não de um só.
- **Frase errada:** só no `resumo`, nas 4 línguas. No corpo, a ideia vinha de "um a um, os companheiros não resistiram". Descrição de busca, título e índice da busca estão certos.
- **Perfil em /explorers:** certo ("dos oito que ficaram presos"). Mapa, categorias, linha do tempo e globo: nada a trocar.
- `ferramentas/perrengues/lote1/dados1.py` e `payloads.json` ainda têm o texto velho: não regravar por eles.
- A base é de 13/12, sem cópia mais nova. A trava protege o corpo. O `resumo` só vai junto se o corpo passar; comparar antes com `resumo_antes`.
- Fontes: carta de Jean Godin a La Condamine (1773) em francês e português (Cadernos de Tradução, UFSC, 2022, https://dialnet.unirioja.es/descarga/articulo/8806251.pdf) e em inglês (https://www.gutenberg.org/files/22792/22792-h/22792-h.htm). São duas edições da MESMA carta, a fonte primária; não consegui ler o livro de Whitaker.

## Monte Verde na linha do tempo
- Conferido: 4.200 a 8.200 anos (Science, 19/3/2026, resumo no USGS); resposta mantém 14.500 (PaleoAmerica, 19/8/2026); cartas críticas de maio (The Debrief). A réplica de 18/6 eu não reli.
- Arquivo novo: `v1/linha-do-tempo/linha-do-tempo-detalhes-v2.json`. De 1.241 fatos, só `r67` mudou, nas 4 línguas.
- Texto um pouco diferente da proposta: "a equipe que escavou o lugar", "se convirtió en", "a avancé qu’il avait".
- **Quem lê:** `linha-do-tempo-1.10.0.js`. Precisa de versão nova (1.10.1) com UMA troca na função `carregaDet`: `busca('linha-do-tempo-detalhes.json')` → `busca('linha-do-tempo-detalhes-v2.json')`, mais o número e a data no comentário do alto.
- **Página:** no embed da home (64deae254b5dc28b31804160, elemento 5dc554ad-87d5-9c37-ce6e-cb8e1a700152), `F` = 1.10.0 → 1.10.1.
- **Risco:** o Plantão, `adicionar.py`, a rotina Fotos leves e outros leem ou reescrevem o nome fixo `linha-do-tempo-detalhes.json`. Se a página passar a ler a v2, fatos novos não aparecem. O `aplicar.py` de w75c registra que por isso esse arquivo não tem versão nova. Decidir: (a) trocar o nome em todos eles, ou (b) conteúdo vivo, trocar o texto no arquivo de sempre. Recomendo (b), com autorização, porque é exceção à regra.
- Se o original mudar antes, refazer com `python3 ferramentas/dados-2026/monte_verde_linha.py`.

## Páginas que não abriram
PNAS Nexus (academic.oup.com), página da NOAA, PDF 2025/2026 da Falklands Conservation e gov.fk: o pedido de permissão ficou sem resposta. Usei Oxford, o relatório da NOAA e trechos da busca. Várias leituras vieram de cópias guardadas (outubro a dezembro de 2026).

## Não conferido
Texto atual do CMS, páginas em tela, temas claro e escuro, falante nativo, corpo da página de Monte Verde.
Achado extra: `v1/fichas/ZM.json` chama a migração de gnus da Zâmbia de "segunda maior da África"; com o Sudão do Sul, a conta pode estar errada. Não mexi.
