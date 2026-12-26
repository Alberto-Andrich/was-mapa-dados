# Lote 5: mais fotos em 40 guias que têm 1 só (26/12/2026)
**Estado: pedido de busca pronto, NÃO disparado. Nenhuma foto vista nem escolhida. Nada no ar.**
Mesmo método do lote 4 (`LOTE-04.md`, `APLICAR.md`). Meta: 5 fotos novas por guia, de assuntos diferentes; mínimo 4.
Nenhum dos 40 está em `resultados/lote-01` a `lote-04.json`: não há miniatura para olhar, e por isso não escolhi às cegas.

## 1. Disparar a busca (conversa principal)
```
cd /home/claude/was-mapa-dados && git pull --rebase
git mv ferramentas/fotos-guias/tmp/lote-04 ferramentas/fotos-guias/folhas-antigas/lote-04
git add ferramentas/fotos-guias/consultas/lote-05.txt ferramentas/fotos-guias/lote5-2026-12-26 ferramentas/fotos-guias/LOTE-05.md
git commit -m "Fotos dos destinos: lote 5, pedido de busca" && git push
```
- **Subir `consultas/lote-05.txt` dispara sozinho** o workflow "Fotos dos guias (buscar)" (`fotos-guias-buscar.yml`, sem entradas). Não rodar à mão também. Não subir esse arquivo junto com outra coisa, sem o `git mv`.
- **O `git mv` é obrigatório:** `tmp/lote-04` tem 41 MB e a busca para em 60 MB. Com as folhas lá, faria menos da metade dos guias.
- **Tempo:** uns 50 minutos, estimados pelos lotes anteriores (limite: 95).
- **Limpeza do histórico do GitHub, 27/12 às 9h** (anotada em `LOTE-04.md`): a busca grava no repositório quando termina. Disparar com folga antes, ou só depois dela. Nunca as duas juntas.
- Ver se acabou: `gh run list --workflow=fotos-guias-buscar.yml -L 1`
- Parou no meio? Continua daí: `gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-buscar.yml/dispatches -f ref=main`

Sai: `resultados/lote-05.json` e `tmp/lote-05/<slug>-1.jpg`, `-2`, `-3`.

## 2. Escolher (um assistente que olhe as folhas)
Escrever `lote5-2026-12-26/escolha.json` (número, foco e alt nas 4 línguas; formato no alto de `lote2-2026-12-25/montar.py`). Montar:
```
P=ferramentas/fotos-guias
python3 $P/lote2-2026-12-25/montar.py 05 $P/lote5-2026-12-26/escolha.json $P/escolhidas/lote-05-a.json
```
Guia com menos de 4 fotos boas: tirar da escolha e anotar. Nome de autor a acertar: `autores.json`.
**Depois da conferência, não rodar `montar.py 05` de novo:** apagaria as correções.

## 3. Baixar, conferir, aprovar e gravar
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-gerar.yml/dispatches -f ref=main -f 'inputs[lote]=05'
```
1. `git pull` e olhar `conferencia/lote-05/`. **Quem confere não é quem escolheu.** Reprovadas em `fora.txt`.
2. `python3 ferramentas/fotos-guias/aprovar.py 05` e subir. A partir daí o mapa mostra as fotos sozinho, às 5h50.
3. Build da Cloudflare pronto: `fotos-guias-gravar.yml` com `lote=05`, primeiro `modo=teste`, depois `modo=gravar` com `guias=rock-of-gibraltar`. Publicar só o espelho, olhar no claro e no escuro, no celular e no computador. Bom: o mesmo sem `guias`.

**Desfazer:** apagar `consultas/lote-05.txt`, `resultados/lote-05.json` e `tmp/lote-05/`; páginas e mapa, seção "Desfazer" de `APLICAR.md`.

## Os 40
Ordem do levantamento, pulando os que estão na tabela seguinte. Os últimos números vão até o 215; o lote 6 começa no 216, `alps-of-albania-national-park`.

| Nº | Guia | Lugar | País |
|---|---|---|---|
| 128 | `marajo-island` | Ilha de Marajó | Brasil |
| 137 | `cabo-polonio` | Parque Nacional Cabo Polonio | Uruguai |
| 149 | `zona-colonial-santo-domingo` | Zona Colonial de Santo Domingo | República Dominicana |
| 151 | `pitons-saint-lucia` | Pitons e Soufrière | Santa Lúcia |
| 152 | `el-yunque` | El Yunque | Porto Rico |
| 153 | `the-baths` | The Baths | Ilhas Virgens Britânicas |
| 155 | `stingray-city` | Stingray City | Ilhas Cayman |
| 165 | `vallee-de-mai-nature-reserve` | Vallée de Mai | Seicheles |
| 166 | `le-morne-brabant` | Le Morne Brabant | Maurício |
| 167 | `tsingy-de-bemaraha-national-park` | Tsingy de Bemaraha | Madagascar |
| 168 | `lake-malawi-national-park` | Parque Nacional do Lago Malawi | Malaui |
| 169 | `bazaruto-archipelago-national-park` | Parque Nacional do Arquipélago de Bazaruto | Moçambique |
| 186 | `cherrapunji` | Sohra (Cherrapunji) | Índia |
| 189 | `seoraksan-national-park` | Seoraksan | Coreia do Sul |
| 190 | `cradle-mountain-tasmania` | Cradle Mountain e Tasmânia | Austrália |
| 191 | `rock-islands-palau` | Ilhas Rochosas | Palau |
| 192 | `bikini-atoll` | Atol de Bikini | Ilhas Marshall |
| 193 | `aitutaki-lagoon` | Lagoa de Aitutaki | Ilhas Cook |
| 194 | `vavau-tonga` | Vavaʻu | Tonga |
| 195 | `to-sua-ocean-trench` | To Sua | Samoa |
| 196 | `nan-madol` | Nan Madol | Micronésia |
| 197 | `rock-of-gibraltar` | Rochedo de Gibraltar | Gibraltar |
| 198 | `durmitor-national-park` | Parque Nacional de Durmitor | Montenegro |
| 199 | `rila-national-park` | Rila | Bulgária |
| 200 | `jotunheimen-national-park` | Parque Nacional de Jotunheimen | Noruega |
| 201 | `bialowieza-national-park` | Parque Nacional de Białowieża | Polônia |
| 202 | `skellig-michael` | Skellig Michael | Irlanda |
| 203 | `ben-nevis` | Ben Nevis | Reino Unido |
| 204 | `lanse-aux-meadows` | L’Anse aux Meadows | Canadá |
| 205 | `klondike-chilkoot-trail` | Klondike e a Chilkoot Trail | Canadá, Estados Unidos |
| 206 | `ordesa-y-monte-perdido-national-park` | Parque Nacional de Ordesa e Monte Perdido | Espanha |
| 207 | `swiss-national-park` | Parque Nacional Suíço | Suíça |
| 208 | `abisko-national-park` | Parque Nacional de Abisko | Suécia |
| 209 | `grytviken` | Grytviken | Ilhas Geórgia do Sul e Sandwich do Sul |
| 210 | `volunteer-point` | Volunteer Point | Ilhas Malvinas |
| 211 | `scott-shackleton-huts-ross-island` | Cabanas de Scott e Shackleton | Antártida |
| 212 | `pico-de-orizaba` | Pico de Orizaba (Citlaltépetl) | México |
| 213 | `iztaccihuatl-popocatepetl` | Parque Nacional Iztaccíhuatl-Popocatépetl | México |
| 214 | `sotano-de-las-golondrinas` | Sótano de las Golondrinas | México |
| 215 | `laguna-san-ignacio` | Laguna San Ignacio | México |

## Pulados na ordem, e por quê
Mesmo critério do lote 4. **Não achei no repositório a resposta do Alberto à pergunta feita em `LOTE-04.md`.** Se ele já respondeu "sim", os da primeira e da segunda linha entram num lote só deles.

| Guia | Motivo |
|---|---|
| cano-cristales, kaieteur-national-park, antigua-guatemala-and-lake-atitlan, copan, amboseli-national-park, volcanoes-national-park, hunza-valley, macau, jebel-shams | EUA em nível 3, "reconsidere a viagem", para o país (`v1/alerta/alertas.json`, atualizado em 26/12/2026) |
| palenque | Chiapas em nível 3, segundo `LOTE-04.md` |
| hegra-alula, old-havana, dead-sea, barranca-del-cobre, mariposa-monarca | O mapa marca cautela. Os três primeiros já passaram pela busca do lote 3 |
| mount-sinai-saint-catherine, taroko-gorge, darvaza-gas-crater, tubbataha-reefs-natural-park | Motivos escritos em `LOTE-04.md` |
| Os 37 "não viaje" (328 a 364) | Ficam no fim da fila |

**PERGUNTA PARA O ALBERTO, ainda aberta (sim ou não):** guia de país em nível 3 dos EUA pode ganhar galeria, com o aviso na página?

## Avisos de viagem dos que entraram
- **México** (4 guias): EUA em nível 2, aviso de 29/05/2026. Puebla, Veracruz, Estado do México, San Luis Potosí e Baixa Califórnia Sul também em 2; **Morelos em 3** (https://travel.state.gov/en/international-travel/travel-advisories/mexico.html, cópia de 26/12/2026). O parque Izta-Popo pega um pedaço de Morelos: preferir fotos do Paso de Cortés, de Amecameca e do lado de Puebla.
- **Veracruz:** o Reino Unido pede muita cautela no estado, com bloqueios ilegais de estrada (https://www.gov.uk/foreign-travel-advice/mexico/regional-risks, visto no resumo da busca, não na página inteira). Procurei esse aviso no texto de `pico-de-orizaba` que está no repositório e não achei: conferir o guia no ar.
- **Madagascar:** EUA em nível 2 desde 05/12/2025, com áreas em nível 3 (resumo da busca, não a página inteira; não vi a lista completa das áreas). Reler antes de gravar `tsingy-de-bemaraha-national-park`.
- **Índia e Moçambique:** o alerta do site cita outras áreas (Caxemira, Manipur e fronteira com o Paquistão; Cabo Delgado, Nampula e Niassa).
- Nos demais, `alertas.json` não traz aviso de governo. Não abri a fonte de cada um. Reler antes de gravar.

## Ao escolher
Valem as regras dos lotes 1 a 4: nada de rosto de criança, pessoa identificável, marca em destaque, gente na beira de penhasco, foto mole ou escura, foto igual à atual. E mais:
- **marajo-island:** a foto atual é de satélite. É o guia que mais ganha com foto de chão. A região traz também Belém e Combu: não são Marajó.
- **zona-colonial:** o Alcázar já é a foto atual. O Pico Duarte é citado no guia, mas fica longe: o alt diz o lugar.
- **pitons:** as melhores fotos devem repetir a vista dos dois picos. Uma basta; o resto, Sulphur Springs, a cidade, a mata, o mar.
- **el-yunque:** La Coca já é a foto atual. Não mostrar trilha ou cachoeira como aberta sem conferir.
- **stingray-city:** ninguém erguendo, abraçando ou beijando raia. Estrela-do-mar só dentro da água.
- **vallee-de-mai:** palmeira cultivada ou coco em loja não é a reserva. Há fotos dos anos 1970 com criança: fora.
- **le-morne-brabant, tsingy, sotano-de-las-golondrinas:** gente em trecho exposto só com corda ou cadeirinha à vista.
- **lake-malawi:** peixe de aquário não é o lago. O alt diz "espécie do lago Malawi", se a foto servir.
- **bazaruto:** dugongo e recife fotografados em outro país ficam fora, ou o alt não diz Bazaruto.
- **cherrapunji:** ponte de raízes, só as de Nongriat e Sohra; a busca traz também a de Dawki.
- **cradle-mountain, rock-islands, nan-madol, vavau, jotunheimen:** dizer o lugar exato no alt (Freycinet, German Channel, Sokehs, Kapa).
- **rock-islands:** no Lago das Medusas, ninguém de cilindro nem com medusa na mão.
- **bikini:** as fotos de 1946 são históricas, com data no alt. Nuvem da bomba como enfeite, não. Kwajalein e Majuro só com o nome.
- **vavau:** o autor da baleia atual mudou a licença no Flickr (decisão de janeiro). Preferir outros autores.
- **to-sua:** há uma série de um mesmo autor com uma mulher nadando, pelo nome no título: escolher as sem ela.
- **rock-of-gibraltar:** ninguém dando comida a macaco nem com macaco no ombro. Teleférico fechado para obras, segundo o guia.
- **rila:** o Mosteiro de Rila não é o parque nacional; se entrar, o alt diz só "Mosteiro de Rila".
- **bialowieza:** bisão fotografado do lado polonês. O lado bielorrusso é outro guia, com "não viaje". O alt diz se é o cercado de visitação.
- **skellig-michael, jotunheimen:** nada de gente em pose na beira. O pouso só é permitido de meados de maio a setembro.
- **klondike:** a travessia da fronteira a pé está proibida: nenhum alt sugere cruzar o passo. Foto da corrida do ouro, só com a data.
- **swiss-national-park:** ninguém fora da trilha nem com cachorro.
- **grytviken, volunteer-point:** gente a pelo menos 5 metros dos animais em Grytviken e 6 em Volunteer Point, como dizem os guias. Gripe aviária na região: sem animal morto ou doente.
- **scott-shackleton:** interior das cabanas sem ninguém tocando nos objetos.
- **iztaccihuatl-popocatepetl:** o Popocatépetl só de longe, com o raio de 12 km fechado, segundo o guia. Erupção leva a data.
- **laguna-san-ignacio:** sem gente agarrando ou empurrando baleia. Outras lagoas da Baixa Califórnia: dizer o nome.

## Notas da busca
- As categorias das 40 consultas foram vistas hoje pela busca na web em commons.wikimedia.org: na própria página, na lista de outra ou na página de um arquivo. A busca mostra cópias que podem ter anos. Categoria que não existir é trocada pela parecida e anotada em `avisos`.
- `Volunteer Point` e o naufrágio do Saratoga não têm categoria própria que eu tenha achado: vêm por busca de texto e categorias vizinhas.
- O arquivo foi lido com o leitor do próprio script: 40 guias, todos em `prioridade.json`, na ordem dela. As consultas dos lotes 1 a 4 batem com o que está gravado: nada antigo é refeito.
- **Podem render pouco:** `bikini-atoll`, `bazaruto-archipelago-national-park`, `lake-malawi-national-park`, `stingray-city`, `the-baths`, `vavau-tonga`, `laguna-san-ignacio`, `marajo-island`, `sotano-de-las-golondrinas`, `volunteer-point`. Se faltar foto, segunda busca com outras linhas só para eles.

## Não conferido
- As fotos do Commons: ninguém viu nenhuma.
- O que está aberto hoje em cada lugar, e o texto dos guias no ar: li as cópias guardadas no repositório, algumas de 13 a 20/12.
- O workflow não foi rodado.
