# Lote 4: mais fotos em 40 guias que têm 1 só (26/12/2026)
**Estado: pedido de busca pronto, NÃO disparado. Nenhuma foto do Commons vista nem escolhida. Nada no ar.**
Números: `LEVANTAMENTO-2026-12-26.md`. Regras gerais: `LEIA.md` e `APLICAR.md`. Meta: 4 a 6 fotos novas por guia, de assuntos diferentes.
São dois caminhos separados: **A**, busca no Commons para os 40; **B**, fotos dos exploradores da WAS, em outros 12 guias.

# A. Busca no Commons
## 1. Disparar a busca (conversa principal)
```
cd /home/claude/was-mapa-dados && git pull --rebase
git mv ferramentas/fotos-guias/tmp/lote-03 ferramentas/fotos-guias/folhas-antigas/lote-03
cp ferramentas/fotos-guias/lote4-2026-12-26/consultas-lote-04.txt ferramentas/fotos-guias/consultas/lote-04.txt
git add ferramentas/fotos-guias/consultas/lote-04.txt ferramentas/fotos-guias/lote4-2026-12-26 ferramentas/fotos-guias/LOTE-04.md ferramentas/fotos-guias/LEVANTAMENTO-2026-12-26.md
git commit -m "Fotos dos destinos: lote 4, pedido de busca" && git push
```
O envio de `consultas/lote-04.txt` dispara sozinho o workflow "Fotos dos guias (buscar)". Não rodar à mão também.

- **Não pular o `git mv`.** `tmp/` tem 44 MB do lote 3, e a busca para em 60 MB. Com as folhas lá, ela faria uns 15 guias. Sem elas, os 40 dão uns 42 MB.
- **Tempo:** uns 50 minutos, estimados pelos lotes anteriores (limite: 95).
- **Limpeza do histórico do GitHub, 27/12 às 9h:** a busca grava no repositório quando termina. Disparar hoje e ver que acabou, ou deixar para depois da limpeza. Nunca as duas juntas.
- Ver se acabou: `gh run list --workflow=fotos-guias-buscar.yml -L 1`
- Parou no meio? Rodar de novo continua daí: `gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-buscar.yml/dispatches -f ref=main`

Sai: `resultados/lote-04.json` (autor, licença, medidas) e `tmp/lote-04/<slug>-1.jpg`, `-2`, `-3` (até 36 miniaturas por guia).

## 2. Escolher (um assistente que olhe as folhas)
1. `git pull`. Olhar as folhas e escrever `lote4-2026-12-26/escolha.json`, no formato explicado no alto de `lote2-2026-12-25/montar.py`: número, foco e alt nas 4 línguas.
2. Montar. **O nome de saída é `lote-04-a.json`:** já existe `escolhidas/lote-04.json`, com a Torre de Belém (capa de Lisboa). Não sobrescrever.
```
P=ferramentas/fotos-guias
python3 $P/lote2-2026-12-25/montar.py 04 $P/lote4-2026-12-26/escolha.json $P/escolhidas/lote-04-a.json
```
3. Guia com menos de 4 fotos boas: não forçar. Tirar da escolha e anotar.
4. Subir `escolhidas/lote-04-a.json` e `escolha.json`.

## 3. Baixar, conferir e aprovar
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-gerar.yml/dispatches -f ref=main -f 'inputs[lote]=04'
```
1. No fim, `git pull` e olhar `conferencia/lote-04/`. **Quem confere não é quem escolheu.** Reprovadas em `fora.txt`; autor errado em `autores.json`.
2. `python3 ferramentas/fotos-guias/aprovar.py 04` grava `escolhidas/mapa-lote-04.json`. Subir.
3. **A partir daí o mapa mostra as fotos sozinho**, na rotina das 5h50. Só subir depois da conferência.
4. A Torre de Belém entra junto nesse arquivo e aparece no álbum do mapa. É a foto já escolhida para a capa; na página nada muda, porque o lote 4 não mexe na galeria do lote 1.

## 4. Pôr nas páginas
Esperar o build da Cloudflare do passo 3. Primeiro o guia que o Alberto viu:
```
R=repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-gravar.yml/dispatches
gh api -X POST $R -f ref=main -f 'inputs[modo]=teste'  -f 'inputs[lote]=04'
gh api -X POST $R -f ref=main -f 'inputs[modo]=gravar' -f 'inputs[lote]=04' -f 'inputs[guias]=garden-route-otter-trail'
```
Publicar só o espelho e olhar o guia no claro e no escuro, no celular e no computador. Deu certo: o último comando sem `guias` faz os outros. Publicar o espelho, olhar 2 ou 3, e só então o oficial.
**Antes de gravar:** reler o aviso oficial de viagem de cada país. Os de agora vieram do texto dos guias; não abri as fontes.

**Desfazer:** a busca, apagar `consultas/lote-04.txt`, `resultados/lote-04.json` e `tmp/lote-04/`; as páginas e o mapa, seção "Desfazer" de `APLICAR.md`.

## Os 40
Critério: 1 foto hoje, sem aviso, na ordem de fama de `prioridade.json`, só os que têm a marca "entrada", "mapa" ou "laço" (o que cada uma quer dizer, e o que ela não pega, está no levantamento).

| Nº | Guia | País | Aparece em |
|---|---|---|---|
| 119 | `cotopaxi-volcano` | Equador | entrada, mapa |
| 121 | `carretera-austral` | Chile | entrada, mapa |
| 122 | `manaus-meeting-of-waters` | Brasil | entrada |
| 123 | `alter-do-chao` | Brasil | entrada |
| 124 | `anavilhanas` | Brasil | entrada, mapa |
| 125 | `sao-luis-maranhao` | Brasil | entrada |
| 126 | `jesuit-missions-of-the-guarani` | Brasil, Argentina, Paraguai | entrada |
| 127 | `petar-caves` | Brasil | entrada, mapa |
| 129 | `colonia-del-sacramento` | Uruguai | entrada |
| 130 | `potosi-cerro-rico` | Bolívia | entrada |
| 131 | `kuelap-chachapoyas` | Peru | entrada |
| 132 | `choquequirao` | Peru | entrada |
| 133 | `tiwanaku` | Bolívia | entrada |
| 134 | `cueva-de-las-manos` | Argentina | entrada, mapa |
| 138 | `juan-fernandez-islands` | Chile | entrada |
| 139 | `chimborazo` | Equador | mapa, laço |
| 142 | `monte-alban-oaxaca` | México | entrada |
| 143 | `sac-actun` | México | mapa |
| 145 | `great-blue-hole` | Belize | mapa |
| 146 | `arenal-monteverde` | Costa Rica | entrada, mapa |
| 147 | `tortuguero-national-park` | Costa Rica | mapa |
| 154 | `bonaire-marine-park` | Países Baixos Caribenhos | mapa |
| 157 | `garden-route-otter-trail` | África do Sul | entrada |
| 158 | `drakensberg` | África do Sul | entrada, mapa |
| 159 | `fish-river-canyon` | Namíbia | entrada |
| 160 | `skeleton-coast` | Namíbia | entrada, mapa |
| 163 | `great-zimbabwe` | Zimbábue | entrada |
| 164 | `toubkal-national-park` | Marrocos | mapa |
| 170 | `el-nido-palawan` | Filipinas | entrada |
| 171 | `sapa-and-fansipan` | Vietnã | entrada |
| 172 | `jeju-hallasan` | Coreia do Sul | entrada, mapa |
| 173 | `ladakh` | Índia | entrada |
| 175 | `kumano-kodo` | Japão | entrada, mapa |
| 177 | `baa-atoll-hanifaru-bay` | Maldivas | entrada |
| 178 | `kazbegi-gergeti` | Geórgia | entrada |
| 179 | `gobekli-tepe` | Turquia | entrada |
| 180 | `khao-sok-national-park` | Tailândia | entrada |
| 182 | `gobi-gurvansaikhan-national-park` | Mongólia | entrada |
| 187 | `song-kul` | Quirguistão | entrada |
| 188 | `charyn-canyon` | Cazaquistão | entrada |

## Ficaram fora, e por quê
| Guia | Motivo |
|---|---|
| antigua-guatemala-and-lake-atitlan, palenque, amboseli-national-park, macau, volcanoes-national-park, hunza-valley, jebel-shams | EUA em nível 3, "reconsidere a viagem" (em Palenque, o estado de Chiapas), segundo o texto do próprio guia. No lote 3, Havana e Mar Morto foram segurados porque galeria bonita convida a ir |
| mount-sinai-saint-catherine | Centro e norte do Sinai em nível 4, e dúvida sobre o trajeto aberto |
| hegra-alula, old-havana, dead-sea | O mapa marca cautela. Havana e Mar Morto já têm fotos prontas, seguradas em `fora.txt` |
| taroko-gorge | Shakadang, Baiyang, Primavera Eterna e outros fechados, alguns até 2029 ou 2031. As fotos seriam de lugar fechado |
| darvaza-gas-crater | O autor da foto atual mudou a licença no Flickr; decisão do Alberto em janeiro |
| tubbataha-reefs-natural-park | Só de barco, de março a junho, e perto da área de nível 4 do mar de Sulu |

**PERGUNTA PARA O ALBERTO (sim ou não):** guia de país em nível 3 dos EUA pode ganhar galeria, com o aviso na página? Se sim, Antigua, Palenque, Amboseli e Macau abrem o lote 5. Masai Mara (Quênia, também nível 3 desde 19/10/2026) já tem galeria desde o lote 1: a resposta vale para ela.

## Ao escolher
Valem as regras dos lotes 1 a 3: nada de rosto de criança, pessoa identificável, marca em destaque, gente na beira de penhasco, foto mole ou escura. E mais:
- **alter-do-chao:** existe outra Alter do Chão em Portugal. Conferir o lugar em cada foto.
- **anavilhanas:** nada de turista tocando, alimentando ou nadando com boto; o guia diz que é proibido.
- **manaus:** a categoria do MUSA tem fotos de visita de políticos. Fora.
- **potosi:** nada de múmias (há fotos delas na Casa da Moeda) nem de menores na mina.
- **petar-caves:** gente em caverna, só com capacete. O interior da Casa de Pedra está fechado desde 2003.
- **sac-actun, great-blue-hole, baa-atoll:** mergulhador sem tocar em nada. Em Hanifaru o cilindro é proibido. Bicho fotografado em outro atol: o alt diz "Maldivas", não "Baa".
- **tortuguero:** sem flash nem mão em tartaruga.
- **bonaire:** as casinhas da escravidão junto das salinas só com legenda que diga o que foram.
- **kuelap:** parte da muralha sul caiu em 2022. Foto antiga desse trecho engana.
- **toubkal:** o terremoto de 2023 atingiu vilas da região. O alt não diz "hoje".
- **fish-river-canyon:** a categoria de fotos aéreas mistura outros lugares da Namíbia.
- **sao-luis, jeju, ladakh, monte-alban:** retratos de brincantes, haenyeo, monges e moradores. Só gente de longe, de costas ou mascarada.
- **garden-route:** a capa já é a foz com a ponte ao fundo. Preferir Robberg, a costa da Otter Trail, o turaco, Knysna e a ponte de perto.
- **cotopaxi:** falhou no lote 3 por falta de assunto; as linhas de agora são outras (cavalos, lhamas, Rumiñahui).

# B. Fotos dos exploradores da WAS (não passam pela busca)
Decisão do Alberto, 26/12, 17h59: valem as de qualquer explorador, com o crédito, e têm prioridade. A tabela completa, com arquivo, crédito e a prova do lugar, está em `LEVANTAMENTO-2026-12-26.md`.

**Nenhuma é, com certeza, de um dos 40 do lote 4.** São de 12 guias que hoje mostram só fotos do Commons. Ordem sugerida:
1. **svalbard** (Alexandre Socci, 5) e **salar-de-uyuni** (Alberto Andrich, 6): os que mais ganham.
2. **bonito** (Ruver Bandeira, 8) e **los-glaciares** (Valter Patrial, 1: Fitz Roy ao amanhecer; merece ser olhada para capa).
3. **northwest-passage** (Igor Bely, 3; Alexandre Socci, 1), **pantanal** (Valter Patrial, 8), **fernando-de-noronha** (Ruver Bandeira, 1), **santorini** e **jalapao** (Alberto Andrich, 4 e 5).
4. **quebrada-de-humahuaca** e **pyramids-of-giza** (Arthur Simões, 1 cada). **kilauea** (Socci) só com aviso de segurança.

**O que falta fazer, nesta ordem:**
1. Alberto confirmar a lista e se o crédito fica exatamente como está.
2. Fazer uma versão nova de `galeria.py` e de `aprovar.py`: as de hoje só aceitam foto do Commons, porque o crédito termina em "via Wikimedia Commons" com link. As cópias ficam em `v1/leves/`, não em `v1/leves-h/`. Não fiz.
3. svalbard, salar-de-uyuni, bonito, quebrada-de-humahuaca e pyramids-of-giza já têm galeria dos lotes 1 e 3. O lote 4 não mexe nelas: entram como reforço no lote de origem (ver "Reforço" em `lote3-2026-12-25/LEIA.md`).
4. O mapa mostra 8 fotos no máximo. Nos guias que já têm 8, a do explorador só aparece se entrar no lugar de outra.
5. Alt nas 4 línguas, folha de conferência e segunda leitura, como nas outras.

**Pedir fotos dos 40** ao Alberto e aos exploradores. Um aviso com a lista dos 40 resolve.

# Notas da busca
- Medido nos lotes 1 a 3: as 2 primeiras categorias rendem em média 11 fotos escolhíveis cada; as 3 primeiras buscas por texto, 5 a 6 quando têm 1 ou 2 palavras, e menos de 4 com 3 ou mais. Por isso as categorias que rendem vêm primeiro e as buscas são curtas.
- As categorias foram vistas hoje pela busca na web em commons.wikimedia.org, na própria página ou na lista de outra. O Commons não abre daqui, e a busca mostra cópias que podem ter anos. Categoria que não existir é trocada pela parecida e anotada em `avisos`.
- Licença: o script só aceita domínio público, CC0, CC BY e CC BY-SA, com 1600 px ou mais. O passo 3 relê a licença.
- O arquivo foi lido com o leitor do próprio script: 40 guias, todos em `prioridade.json`. As consultas dos lotes 1 a 3 batem com o que está gravado, então nada antigo é refeito.

## Não conferido
- As fotos do Commons: ninguém viu nenhuma. Os que mais podem render pouco: `baa-atoll-hanifaru-bay`, `cueva-de-las-manos`, `great-zimbabwe`, `great-blue-hole`, `cotopaxi-volcano`.
- Avisos de viagem na fonte, e o que está aberto hoje em cada lugar.
- O workflow não foi rodado.
