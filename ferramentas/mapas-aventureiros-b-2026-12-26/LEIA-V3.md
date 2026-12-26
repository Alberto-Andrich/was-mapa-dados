# Mapa dos aventureiros v3 e nomes de crianças (26/12/2026)
Nada foi publicado. Nenhum arquivo antigo foi mexido. Decisão do Alberto (26/12, 17h49, vale sempre): nome de filho criança de aventureiro sai do site. Aqui não se escreve nenhum nome.

## 1. `v1/mini/mini-mapa-aventureiros-v3.js`
= v2 (que já traz o conserto de largura no celular) + textos. Gerador: `gerar-v3.py`.
**Trocar:** rodapé do modelo **Aventureiros**, no lugar da v1 ou da v2.
**integrity:** `sha384-wsO+zmhEV2Gwi+NWpHRfRqRC19Vrk07LTpMcw83xCfZzh4VIYSxTSoRYytPFrok9` (pede também `crossorigin="anonymous"`).
**Desfazer:** voltar para `mini-mapa-aventureiros-v2.js`; ela ainda tem o nome da criança.

| Perfil e ponto | Antes | Depois (4 línguas, salvo aviso) |
|---|---|---|
| Roy e Michelle, rota da Patagônia (6 trechos; também no mapa da reportagem) | "com a filha" e o nome | "com a filha" |
| Arthur Simões, Paso de Jama | a mais de 4.700 m | por uma estrada que passa dos 4.700 m |
| Karina Oliani, Erta Ale | recorde sobre a lava (2021) | recorde sobre a lava (dezembro de 2017). O anúncio de 8/3/2021 continua no texto |
| Marcio Lisa, Dorob | 2025 | Prêmio de 2025 |
| Marcio Lisa, Inhambane (só francês) | Galerie Extinction | Galerie Extinção |
| Marcio Lisa, Lalibela | sem aviso | "Não é hora de visitar", conflito em Amhara desde abril de 2023, e o pedido dos Estados Unidos (27/08/2026) |
| Madhusudan, Kilimanjaro (só francês) | après environ 22 heures en haute montagne | avec environ 22 heures en haut de la montagne |
| Waldemar, Everest em 2025 | liderou uma expedição | liderou e recuou a cerca de 8 mil metros por causa do vento forte, sem ir ao cume |

Fontes: as dos lotes C, D e E (`ferramentas/conteudo-antigo-2026-12-26/`). O aviso de Lalibela junta a frase do guia da WAS (`v1/mapa-aventura/guias/guias-1-*.json`) e a que já foi aprovada para a Karina. Nenhuma fonte foi reaberta.

**Conferido:** `node --check`; fora dos dados, código idêntico ao da v2, só uma linha de comentário a mais; função `sangra` igual à da v2; 70 textos mudados em 7 mapas, mesma estrutura (entra um texto francês que faltava em Dorob); sha384 por dois meios.
**Não conferido:** a tela (claro, escuro, celular). As fichas de Lalibela e do Everest cresceram.

## 2. Onde mais há nome de filho
Lista com página, língua e frase: `/tmp/nomes-criancas.json` (tem os nomes; não pode entrar no repositório).

| Onde | Aparece? | Estado |
|---|---|---|
| Reportagem world-by-land, mapa: `mini-mapa-reportagens-v5.js` | sim, na ficha da rota | falta versão nova |
| Mapa da aventura, ficha da rota Patagônia: `mapa-rotas.json` e `i18n/dados-v5-{en,es,fr}.json` | sim, 2 frases por língua | faltam versões novas dos 4 e do script |
| `mini-mapa-destinos-v87.js` (e v86), `mini-mapa-v142.js`, `v143` | não na tela; está no arquivo | na próxima versão |
| `rotas-indice.json` | nenhum script do site lê | na próxima versão |
| Perfil de Carolina Schrappe, `corpo` | sim | a fila do lote 12 já tira |
| O mesmo perfil, campos antigos `texto-de-apresentacao` e `-rtf` | não se sabe | fila nova `ferramentas/cms/fila/nomes-de-filhos-2026-12-26.json`, 4 itens, só com o texto novo. Pelas datas do perfil, os três filhos já devem ser adultos: a regra pode não valer, mas o corpo já tira |
| Relato da remada em volta da Ilhabela (Conteúdo Geral) | fora do ar desde 25/12 | trocar antes de voltar |

**Versões novas:** `python3 -B tirar-nome.py <de hoje> <novo>`. Ensaiado em /tmp com 8 arquivos: a chave em português dos dicionários continua batendo com o dado, e o nome some. O script não muda cabeçalho nem endereços. Ordem para o Mapa da aventura: `mapa-rotas-v2.json`, `dados-v6-*.json` e depois `mapa-aventura-v108.js` apontando para eles (`rot:` na lista `GH`, linha 77, e a linha `DICD`). Os mini mapas também baixam `mapa-rotas.json`, sem mostrar a frase: trocar o endereço nas próximas versões.

**Fila:** segunda leitura; `gravar.py` em teste; `ferramentas/uma-foto/confere_trava.py`; gravar só com PODE GRAVAR. Contra a cópia de 26/12, 20h52 UTC, deu PODE GRAVAR.

**O repositório é público.** Os nomes continuam nas versões antigas de `v1/`, em `backup-webflow/`, na fila e no `trocas.py` do lote 12 e no histórico do git. Versão nova não apaga isso: decidir se entra na limpeza de 27/12.

## 3. Para decidir
- A ficha da rota Patagônia ainda diz a idade da criança na viagem. Sem o nome, a frase ficou como estava.
- Karina, Erta Ale no mapa: sem aviso, porque o cartão do perfil já tem. Fica na mesma Etiópia de Lalibela.
- Arthur, francês: o mapa diz "Monument aux Bandeiras" e "Abou Dhabi"; a página, "Monumento às Bandeiras" e "Abou Dabi". Não mexi.

## 4. Onde procurei
Última versão de cada arquivo de texto de `v1/` e `worker/`; as 469 cópias `.json.gz` do CMS, com o valor mais recente de cada campo; as páginas do site antigo; livros e linha do tempo. A busca foi por palavras de parentesco em português perto de nome próprio, com leitura do que apareceu. Nome solto, sem "filho" por perto, pode ter escapado.
**Fora do alcance:** o corpo da reportagem world-by-land (não há cópia no repositório) e legendas dentro de fotos.
Filhos adultos ou de personagens históricos ficaram.
