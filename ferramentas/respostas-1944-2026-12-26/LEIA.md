# Respostas do Alberto, 26/12/2026, 19h44: filas prontas (nada gravado)
**Falta a segunda leitura (quem não escreveu).** Partida: cópias do CMS de 22 a 26/12 mais as filas gravadas depois (`comum.py`). Tudo nas 4 línguas.
Montar: `python3 -B monta.py`. Testar: `python3 -B testes.py` (roda o `gravar.py` e a trava de verdade contra um CMS de mentira). Conferir `v1/`: `python3 -B trocas_v1.py`.

## Filas (`../cms/fila/respostas-1944-*.json`)
| Fila | Itens | O que muda |
|---|---|---|
| `reservada` | 4 | Waldemar Niclevicz: só o ano, em 4 lugares do texto: caixa, 1º parágrafo, linha do tempo e `birthDate`. Resumo, SEO e textos antigos já não tinham a data |
| `aconcagua-perfil` | 4 | Perfil do Alberto: parágrafo e número em destaque. O voo atingiu 7.000 m; o cume tem 6.961 m. Entram o piloto e o "talvez" |
| `aconcagua-galeria` | 4 | Galeria `monte-aconcagua-aereo`, os dois campos de descrição. O piloto e o "talvez" já estavam lá e ficam |
| `aconcagua-guia` | 4 | Guia `aconcagua`: legenda da abertura e cartão da galeria. Substitui `../sobras-2026-12-26/proposta-aconcagua-altitude.json`, que tirava a altitude: **não usar aquela** |
| `aconcagua-historia` | 4 | OPCIONAL, ele não citou: história "Porta Aberta nas Alturas", com os mesmos 7.000 m. Descrição de busca, texto e a frase do piloto |
| `credito-socci` | 4 | Perfil do Socci: o fim da página dava a ele todas as fotos da Rota Polar, mas a do cartão (Arctic Bay) é do Igor |
| `conferir-creditos-livros` | 24 | SÓ LEITURA, não gravar. Ver "Crédito do Igor" |

**Ordem:** nenhuma depende da outra. Sugestão: a `reservada` primeiro. Cada uma: `gravar.py` em teste, `../uma-foto/confere_trava.py`, gravar só com PODE GRAVAR.

## Crédito do Igor: "Igor Bely / WAS / Rota Polar"
**No CMS já está certo.** Perfis do Beto, do Igor e do Léo: lido nas cópias de 26/12. Livros: trocado em 24/12, 23h45 (`backup-webflow/creditos-was-2026-12-24-2345/relatorio-gravar.md`), mas não há cópia posterior. A fila de leitura tira a dúvida: PODE GRAVAR quer dizer que está certo.
**Os 3 cartões do Léo não vêm do texto dele.** O crédito é posto por `v1/legendas/wascredcards-12.json`.

## O que trocar em `v1/` (`trocas-v1.json`, com o número de vezes conferido)
Nada foi editado. Cada arquivo pede versão nova.
| Arquivo de hoje | O que tem |
|---|---|
| `mini/mini-mapa-aventureiros-v5.js`, `mini-mapa-destinos-v88.js`, `mini-mapa-v144.js` | **Data completa do Waldemar** (ponto Foz do Iguaçu, 4 línguas) e "cerca de 7 mil metros" (2 vezes por língua) |
| `mapa-aventura/guias/fotos/{pt,en,es,fr}-2.json` | "cerca de 7 mil metros". O "2" é a parte do acervo, não a versão: pede pasta ou nome novo, trocado também no `mapa-aventura` (hoje v108) |
| `legendas/wascredcards-12.json` | 1 "Igor Belly / Rota Polar" e 17 "Igor Bely / Rota Polar" |
| `livros/wasmos48.json` | 9 "Igor Belly / Rota Polar" |
| `site/wasmosaico-1.0.7.js` | 1 "Igor Belly / WAS" |
| `home/wasreportagenshome-1.1.10.js` | 3; o francês é feito a partir do português |
| `linha-do-tempo/linha-do-tempo-detalhes.json` | 1; não tem número de versão, o nome novo entra no `linha-do-tempo-1.10.1.js` |
| `teaser/teaser-3.1.19.js` | 1 "Igor Bely / WAS"; sai do ar em 31/12, pode ficar |
- **Atenção às sobras:** `wascredcards-13`, `wasmos49` e `wasmosaico-1.0.8`, ainda não publicados, só corrigem "Belly". Falta o "/ WAS / Rota Polar". Melhor corrigir antes de publicar, na função `bely()` de `gerar.py`.
- `v1/busca/indice.json`: refazer depois de publicar. Ainda tem o texto antigo da galeria e da história.
- Data do Waldemar: não achei em linha do tempo, neste-dia, globo, busca, laços nem sugestões. As versões antigas dos mini-mapas ainda têm e continuam abertas no Worker: destinos v79 a v87, aventureiros v1 a v4, geral v55 e v65 a v143.
- `worker/`: nenhum crédito do Igor, nem a data.

## À mão no Webflow
1. **Reportagem Rota Polar** (`/world/polar-route`, página `6b08111f9e65b4d1cf73b288`): 11 legendas dizem "Igor Bely / Rota Polar". Ids e texto final em `textos-webflow.json`. Em 5 delas a cópia não traz o português: ler e trocar só o nome.
2. **Quem somos** (Conselho), ver abaixo.
3. Trocar as linhas de script quando as versões novas de `v1/` existirem.

## Marcos Palhares e Marco Brotto (são duas pessoas)
| Onde | Marcos Palhares, Conselho | Marco Brotto, embaixador |
|---|---|---|
| Perfil, 4 línguas | "membro do conselho da entidade", no presente | "embaixador global da WAS", no presente; também na descrição de busca |
| Quem somos | Só no bloco antigo, "Conselho Técnico, Aeroespacial" (elemento `52f15b72-fdef-5970-df6d-61369c2f1774`), que parece escondido. **No bloco novo ele não aparece** | Em "Embaixadores globais" e em "Ártico". Também no Conselho honorário, "ainda não nomeados" |
| Onde estamos | Em "Embaixadores globais" | Em "Embaixadores globais" |
| Busca | Perfil, sem falar do Conselho | "Embaixador global da WAS" |
Não achei "ex-" nem tempo passado para nenhum dos dois, e por isso não há fila. A ficha `/staff/marco-brotto` (há duas, a outra termina em `-2`) não tem cópia aqui: ler a função. Marcos Palhares não tem ficha em `/staff`; `/staff/amandio-palhares` é outro nome.

## Fontes
- Altitude do voo, piloto e "talvez": relato do Alberto (`dossies/DECISOES-ALBERTO.md`, 26/12, 18h01 e 19h44).
- Cume: 6.960,8 m, medida oficial de 2012, arredondada para 6.961 ([RPP/EFE](https://rpp.pe/lima/actualidad/nueva-altura-oficial-del-cerro-aconcagua-es-de-69608-metros-noticia-518097), [Los Andes](https://www.losandes.com.ar/el-aconcagua-la-ciencia-explica-cual-es-la-altura-del-coloso/)). Vistas no resultado da busca, não abri as páginas.
- Fotos do Igor: legendas da própria reportagem.

## Perguntas para o Alberto
1. **Aconcágua:** a Airbus conta que, em 2019, o piloto Freschi "nunca tinha estado lá em cima". Pode ser só sobre pousar no cume, mas quem leu a matéria pode estranhar o voo de 2013 a 7.000 m. Ele tem algum registro da altitude (foto do painel, GPS da câmera)? Não impede a gravação.
2. **Conselho:** mostrar o Conselho Técnico, com Marcos Palhares, no bloco novo de Quem somos?

## Não conferido
O CMS de hoje (o teste real diz), a tela nos dois temas, e se o bloco antigo de Quem somos aparece. No perfil do Alberto, olhar o número em destaque no celular: a frase ficou mais comprida.
