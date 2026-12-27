# Esconder perfis até ficarem completos (26/12/2026)
**Nada foi aplicado.** Karina Oliani está pronta para sair. O mesmo programa prepara vários de uma vez e traz de volta.

## Como o site escondeu páginas antes
| Caso | O que foi feito | O que ensinou |
|---|---|---|
| 6 aventureiros vazios (14/12) | rascunho nas 4 línguas e "Publicar" desligado | **Rascunho sozinho não tirou a página do ar.** Foi preciso despublicar o item; as versões en, es e fr ainda abriam no espelho em 26/12 |
| Os mesmos 6, no oficial | desvio no porteiro (`VELHOS`) para Exploradores e aventureiros | o desvio cobre tudo o que o Webflow deixar aberto |
| 29 textos do blog (25/12) e edital de 2022 (26/12) | rascunho e desvio (`GERAIS`, `FECHADAS`) | desvio 302, sem guardar cópia: volta na hora |
| Huni Kuin (25/12) | rascunho, desvio, menu e cartões | a busca guarda a página por até 7 dias se ninguém pedir a releitura |

Por isso aqui são três travas: CMS, porteiro e cartões de `v1/`.

## O que o porteiro passa a fazer com quem está na lista
- Desvia as 4 línguas para `/world/explorers-and-adventurers` (302, provisório). As páginas duplas `/explorers/…` vão para o perfil completo da mesma pessoa.
- Tira o endereço do mapa do site e do RSS.
- Tira das páginas o cartão ou o botão que leva a ele; link no meio do texto vira texto simples. **O CMS dos outros perfis não precisa mudar.**

## Karina: passo a passo
Antes: `python3 -B ferramentas/perfis-lancamento-2026-12-26/esconder.py karina-oliani` de novo, se `v1/sugestoes`, `v1/destinos` ou `worker/porteiro.js` mudaram desde 26/12, 22h45. Ele parte sempre do que há na hora.

1. **CMS** (`cms-rascunho.json`): coleção `64deae254b5dc28b3180428d`, item `64deae264b5dc28b318046bc`, nas 4 línguas: `isDraft: true` e `publicar: false`. **Nunca usar `publish_collection_items`** e **não usar `gravar.py` neste item: ele grava `isDraft: false` e traz o perfil de volta.** Vale para qualquer fila futura que inclua um escondido.
2. Publicar o site só no **espelho**. Abrir o perfil nas 4 línguas. Se alguma ainda abrir: `unpublish_collection_items` só daquele item e daquela língua. Isso tira também do oficial; nada é apagado.
3. **`v1/`**: copiar `v1-novos/` para `v1/` e esperar 200 nos dois `.json`. Só depois trocar os scripts registrados:

| Script | Sai | Entra | integrity |
|---|---|---|---|
| wascontinue (modelos Aventureiros e Grandes exploradores) | 1.1.7 | `v1/sugestoes/wascontinue-1.1.8.js` | `sha384-hnuKizx1T/GFiEdxGHHzwlGG+/AhYUzG3p1RCqKttrxGRV8Bcc79Nl6AV815wie7` |
| wasdestav (modelo Destinos) | 1.0.5 | `v1/destinos/wasdestav-1.0.6.js` | `sha384-Zt0E6o6G0O2gVzurn9Ng+91X5n7GKfsm2qTuhyYLsRdz9xwaL9yrj/GtKJgCBtXc` |

   Os dados: `wassugestoes07.json` e `wasdestav-dados-6.json` (sha384 em `versoes.json`). **As versões novas já trazem as de `exploradores-2200` (1.1.7 e 1.0.5):** se aquelas ainda não entraram, vão juntas; gravar então a fila de rótulos no mesmo dia.
4. **Porteiro**: `cp ferramentas/perfis-lancamento-2026-12-26/porteiro-novo.js worker/porteiro.js`, só se `sha256sum worker/porteiro.js` ainda começar por `569cad0165886527`. Se mudou, rodar o programa de novo antes. O trecho está em `porteiro-trecho.js`.
5. **Busca**: trocar a linha `EXCL` por `busca-trecho.txt` em `ferramentas/busca/gerar_indice.py` e rodar o fluxo "Índice da busca". Não editar `v1/busca/indice.json`.
6. Publicar no oficial e conferir pelo link do portal: o perfil nas 4 línguas (desvia); os perfis de Celso Cavallini, Coronel Leite e Waldemar Niclevicz (sem o cartão dela); o guia Erta Ale; a busca por "Karina"; `/world/explorers-and-adventurers` (sem ela). Olhar no claro, no escuro e no celular.

**Voltar a Karina:** `isDraft: false` e `publicar: true` nas 4 línguas; rodar o programa com a lista **sem ela** (`--ninguem`, se for a única), que repõe os cartões em `v1/`, a linha do porteiro e a da busca; publicar. Se nada mais mudou, basta voltar os números antigos dos dois scripts.

## Todos os lugares que apontam para ela
| Lugar | O que há | Fica resolvido em |
|---|---|---|
| Cartão em outros perfis | Celso Cavallini, Coronel Leite, Waldemar Niclevicz (4 línguas, 12 cartões) | passo 4. Alexandre Socci cita o nome, sem link |
| "Continue a aventura" (`wassugestoes`) | sugestão em 11 páginas | passo 3. Entraram: Sylvia Earle (Socci, Marcio, Ruver), Junko Tabei (Ziller, Kausch, Madhusudan), Wanda Rutkiewicz (Waldemar), Amelia Earhart (Liz, Sylvia Earle), Carolina Schrappe (Allan), Jane Goodall (Carolina) |
| "Exploradores que passaram por aqui" (`wasdestav`) | Erta Ale, Everest, Sagarmatha | passo 3. Erta Ale fica sem cartão da WAS |
| "Outros exploradores e aventureiros" e lista da página Exploradores e aventureiros | vêm do CMS | passos 1 e 2 (`publicar: false` também a tira das listas do Worker) |
| Links automáticos nos textos (ligador) | só liga nomes que existem em `/dados-lugares` | passos 1 e 2; conferir |
| Laços de aventura, mini-mapas, "Para ler" | só dentro da página dela; laços só levam a `/explorers/` | nada a fazer |
| Mapa da aventura, rotas, linha do tempo, menu, home | não há link nem nome dela em `v1/`. Páginas fixas do Webflow: não há cópia de todas; se houver link, o porteiro o tira | nada a fazer |
| Livros da Biblioteca | nenhum aponta para ela nas cópias | nada a fazer |
| Mapa do site e RSS | endereço nas 4 línguas | passo 4 |
| Busca | 1 perfil no índice | passo 5 |
| Contagens | "300+" conta Grandes exploradores (303), não Aventureiros | nada a fazer |

**Só o nome, sem link (não mudei):** a história "Vestidos e Tubarões", que é sobre ela, e a sua chamada em "Uma foto, uma história"; o perfil do Socci; um crédito traduzido em `waslegendas`; o mapa do Socci (Bahamas); os nomes em Quem somos e Onde estamos.

**Perguntar ao Alberto:** (1) a ficha dela na equipe, `/staff/karina-oliani`, só com o nome, fica? Já está fora do Google. (2) O nome em Quem somos e Onde estamos fica? (3) "Vestidos e Tubarões" segue no ar?

## Vários de uma vez
```
python3 -B ferramentas/perfis-lancamento-2026-12-26/esconder.py karina-oliani liz-parkinson explorers/igor-bely
MF=/tmp/mf python3 -B ferramentas/perfis-lancamento-2026-12-26/testes/teste.py
```
- Dar **sempre a lista inteira**. Quem sair da lista volta. `explorers/<nome>` é a página de Grandes exploradores.
- Escreve nesta pasta (ou em `--saida PASTA`) os mesmos arquivos deste guia, com os números seguintes aos de `v1/`. Os nomes exatos dos perfis estão em `situacao.json`.
- `LUGARES.md`, refeito a cada rodada, lista onde cada um aparece. O que estiver "à mão" é para olhar: hoje, rotas do mapa (Valter, Guilherme, Beto), linha do tempo (Guilherme, Beto) e o menu e a home (Igor). O clique já é desviado.
- As trocas em "Continue a aventura" são automáticas (quem mais aparece junto dos que ficaram). Para escolher à mão: `substitutos.json`. Ler a tabela antes de publicar.
- `fila-cartoes-*.json` é **opcional**: tira os cartões do próprio CMS, útil só para o espelho. Não leva a trava do texto inteiro e complica a volta; não recomendo.
- Se escondermos todos os "Pela metade", os guias Etosha, Fernando de Noronha, Moremi, Raja Ampat e Serengeti ficam sem cartão da WAS, e "Outros exploradores" fica com 20 pessoas.

## Testado (sem rede, sem tocar no site)
- **Karina:** porteiro num Worker de verdade, 8.438 conferências, 0 falhas. Os 8 endereços dela (aberto e com o link do portal) desviam; 7.824 outros endereços não mudam; os 12 cartões somem dos textos reais dos 3 perfis; o mapa do site perde só os 4 dela. Num navegador, as 11 páginas de "Continue a aventura" ficam com 4 cartões por bloco, e os 3 guias, certos.
- **15 de uma vez:** 0 falhas, e nenhuma página perde cartão em "Continue a aventura".
- **Ida e volta:** esconder, somar mais dois, tirar um, trazer todos. No fim, os dados ficam iguais aos de hoje.
- **Conjunto de testes do porteiro** (`seo-2026-12-26/testes/roda.sh`): antes da mudança **já terminava em "HOUVE FALHA"**, por causa do edital de 2022, escondido hoje. Com a mudança, as únicas diferenças são as da Karina. O teste `seo_teste.mjs` precisa saber dos escondidos.

## Não testado
O CMS, o espelho e o oficial; a tela nos dois temas e no celular; se o Webflow tira o perfil das listas só com o rascunho; o que está nas páginas fixas do Webflow; o fluxo da busca com a linha nova (só a expressão foi montada).

## Escondidos agora (26/12, 23h40): karina-oliani, maximo-kausch, max-fercondini
Fora do ar com `unpublish_collection_items` + rascunho + `publicar: false` nas 4 línguas. Só o rascunho não basta.
**Ao trazer de volta:** Maximo e Max ficaram FORA das filas de "só o ano de nascimento" e do rótulo "Explorador WAS" (o `gravar.py` os poria de novo no ar). Aplicar antes as filas inteiras guardadas em `ao-voltar/` (01 = Maximo, 02 = Max; rótulo = Max).
