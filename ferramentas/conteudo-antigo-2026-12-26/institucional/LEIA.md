# Lotes 1 a 4: autores, países, institucionais e Histórico A (26/12/2026)
Estado: trocas prontas e testadas. **Nada gravado.** As filas finais nascem da leitura do CMS de hoje.

| Arquivo | Para quê |
|---|---|
| `ANTES-DEPOIS.md` | cada mudança, por página e língua |
| `PERGUNTAS.md` | dúvidas para o Alberto |
| `trocas_cms.py`, `monta_cms.py`, `testes_cms.py` | Histórico A e autores |
| `trocas_paginas.py`, `monta_paginas.py`, `testes_paginas.py` | páginas fixas |
| `../../cms/fila/historico-a-leitura-2026-12-26.json` | fila só para LER, 9 itens nas 4 línguas (36) |
| `../../cms/fila/autores-leitura-2026-12-26.json` | fila só para LER, **incompleta** (só Valter Patrial) |

## Histórico A
1. `gravar.py` com a fila de leitura em modo **teste**. Nunca gravar com ela.
2. `python3 -B monta_cms.py historico backup-webflow/cms-gravar/historico-a-leitura-2026-12-26-HHMM.json.gz`. Escreve `ferramentas/cms/fila/historico-a-revisao-2026-12-26.json`, `PROPOSTA-sete-cumes.json` (nesta pasta) e `LER-historico.md`. Se um trecho não bater, ou houver rascunho, mostra o motivo e não escreve nada.
3. **Segunda leitura** em `LER-historico.md`. O inglês e o espanhol destes 6 nunca foram lidos: edital, lançamento, Mike O'Shea, prevenção, Nepal e Uyuni. Erro novo entra em `trocas_cms.py` e volta ao passo 2.
4. `gravar.py` com a fila de revisão em teste, `python3 ferramentas/uma-foto/confere_trava.py <fila> <backup novo>`, e gravar só com PODE GRAVAR.
5. A proposta do Sete Cumes só segue depois do sim do Alberto, pelo mesmo caminho.

## Autores
1. Na coleção `64deae254b5dc28b318043d1`, pegar o id de `alvanir-jornada-oliveira`, `pedro-hauck`, `tatiana-zanardi` e `varios-fotografos` e somar 4 línguas de cada à fila de leitura (mesmos `cmsLocaleId`). O id de Valter Patrial veio da ligação das fotos dele; o montador confere o slug.
2. Seguir os passos 1 a 4 acima com `autores` no lugar de `historico`.

## Países
Trocar a descrição de SEO do modelo `64deae254b5dc28b3180422e` em pt, en e es (tabela em `ANTES-DEPOIS.md`).

## Páginas fixas
1. Ler com `get_page_content` (só dados, sem abrir o site), nas 4 línguas, e salvar no formato de `backup-webflow/o-que-fazemos-2026-12-25/textos-antes.json`. Pedir todos os nós (`offset`, se passar de 100).

| Página | page_id | Nome no montador |
|---|---|---|
| Conhecendo a WAS | `64deae254b5dc28b318041ec` | conhecendo |
| O que fazemos | `64deae254b5dc28b318042a2` | o-que-fazemos |
| Quem somos | `64deae254b5dc28b318042c3` | quem-somos |
| Onde estamos | `64deae254b5dc28b318042a3` | onde-estamos |
| Newsletter | `64deae254b5dc28b318041c1` | newsletter |
| Contato | `64deae254b5dc28b3180425a` | (só ler; sem troca pronta) |

`localeId` das páginas: en `6b084c5316d65d07bf2c66d0`, es `6b084c5316d65d07bf2c66d1`, fr `6b0db0cbbd280a2da6c9d11a`.
2. `python3 -B monta_paginas.py <nome> <leitura.json>`. Escreve `nos-<página>-<língua>.json` e `LER-<página>.md`. Nas três últimas da lista com troca, "AVISO" quer dizer que o texto já mudou desde 22/12.
3. Segunda leitura das 4 línguas, com as tabelas de tradução de `ANTES-DEPOIS.md`.
4. en, es, fr: `update_static_content` com o conteúdo de `nos-*`. Português é a língua principal: trocar o texto do elemento pela ferramenta de elementos ou no Designer. Não testei essa gravação.

## O que foi testado
`testes_cms.py` e `testes_paginas.py`, sem rede, com os textos reais que o repositório tem: aplica, não muda nada na segunda vez, recusa texto diferente, rascunho e item que falta, e a trava da casa responde PODE GRAVAR. Todo teste usa cópias; o CMS de hoje não foi lido.

## Vistos fora destes lotes (não mexi)
- Lote 7: Fernando Barros ("somado ao olhar", "dão destaques para"); vírgulas em Rapha Raine, Fred Furtado, Marlon Macarini, Ruver Bandeira e Entre Trilhas.
- Lote 16: o país "Bangladeche" tem o nome no CMS; trocar lá também para "Bangladesh".
- Os resumos do Histórico que viram descrição do Google são curtos demais em lançamento, Mike O'Shea, prevenção, Nepal, Uyuni e edital. Vale uma frase própria, como nas 10 já feitas.
- As abas "Apoie!" e "Participe!" de Conhecendo a WAS estão escondidas pelo menu, mas o texto segue na página. Só corrigi a língua.
