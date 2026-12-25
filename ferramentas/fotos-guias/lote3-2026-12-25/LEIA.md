# Lote 3 de galerias dos destinos (25/12/2026)
**Estado: pedido de busca pronto, NÃO disparado. Nenhuma foto vista nem escolhida. Nada no ar.** Regras gerais em `../LEIA.md` e `../APLICAR.md`.

`consultas-lote-03.txt` tem 44 guias:
- **40 novos**: todos os do lote 2 de `prioridade.json` que não estão em `escolhidas/mapa-lote-02.json`, na mesma ordem. Nenhum tem alerta 2 nem está na lista FORA de `coleta.py`, então nenhum saiu. Três têm alerta 1 (cautela): `hegra-alula`, `old-havana` e `dead-sea`. O aviso oficial de viagem não foi relido hoje: ler antes de gravar esses três.
- **4 reforços**, no fim do arquivo: `madeira-levadas-and-peaks` (levada), `fez-medina` (rua), `ephesus` (grande teatro), `merzouga-erg-chebbi` (noite). Seguem outro caminho: ver "Reforço".

## 1. Disparar a busca (conversa principal, na raiz do repo)
As folhas do lote 2 têm de sair de `tmp/` na mesma subida. Elas continuam guardadas em `folhas-antigas/`, como as do lote 1.
```
cd /home/claude/was-mapa-dados && git pull --rebase
git mv ferramentas/fotos-guias/tmp/lote-02 ferramentas/fotos-guias/folhas-antigas/lote-02
cp ferramentas/fotos-guias/lote3-2026-12-25/consultas-lote-03.txt ferramentas/fotos-guias/consultas/lote-03.txt
git add ferramentas/fotos-guias/consultas/lote-03.txt ferramentas/fotos-guias/lote3-2026-12-25
git commit -m "Fotos dos destinos: lote 3, pedido de busca" && git push
```
Parou no meio? `gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-buscar.yml/dispatches -f ref=main`

**Espaço.** O lote 2 ocupa 20,95 MB em 20 guias (1,05 MB cada). 44 guias dão uns 46 MB.
| | Total | Cabe em 60 MB? |
|---|---|---|
| Com as folhas do lote 2 em `tmp/` | uns 67 MB | Não. Pararia por volta do 38º guia, sem fazer os reforços |
| Sem elas | uns 46 MB | Sim |

O limite só conta `tmp/*/*.jpg`; `folhas-antigas/` não entra. Tirar as folhas não refaz os lotes 1 e 2: as 80 consultas foram comparadas com a marca gravada em `resultados/` e todas batem.

**Workflow: não precisa de mudança.** Ele já lê qualquer `consultas/lote-*.txt`, grava `resultados/lote-03.json` e `tmp/lote-03/`. Tempo: uns 55 minutos, estimados pelas pausas do script (limite: 95 minutos na busca, 120 no Actions). Para deixar as folhas do lote 2 em `tmp/`, a saída seria pôr `env: { LIMITE_MB: '90' }` no passo "Buscar"; não recomendo, não há ganho.

## 2. Escolher os 40 novos
Igual ao lote 2: olhar `tmp/lote-03/<slug>-1.jpg`, `-2`, `-3`, escolher 4 por guia (5 e 6 também fecham sem espaço vazio) e escrever `lote3-2026-12-25/escolha.json` **sem os 4 reforços**.
```
P=ferramentas/fotos-guias
python3 $P/lote2-2026-12-25/montar.py 03 $P/lote3-2026-12-25/escolha.json $P/escolhidas/lote-03.json
```
Aqui não há `candidatas.json`: toda foto precisa de alt nas 4 línguas. Depois: gerar (`lote=03`), conferir por outro assistente, `aprovar.py 03`, gravar (`lote=03`), como em `APLICAR.md`.

## 3. Reforço: os 4 guias que já têm galeria
**Pelo lote 3 não entra.** `galeria.py` (função `poe`) só troca a galeria do mesmo número de lote. Com `lote=03` num guia marcado `data-fg="02"` ele responde "já tem galeria que não é deste lote" e pula. Nada se perde, mas a foto nova não aparece. Pior: o mapa lê todos os `escolhidas/*.json` e mostraria uma foto que a página não tem.

**Caminho certo: buscar no lote 3 e gravar no lote 2.** Não é preciso mudar nenhum script.
1. Escolher 1 ou 2 fotos por guia nas folhas de `tmp/lote-03/`. Conferir que não estão em `escolhidas/lote-02.json`, porque a busca nova pode trazer as mesmas. Escrever só esses guias em `lote3-2026-12-25/escolha-reforco.json`.
2. Montar num arquivo a mais do lote 2 (o `z` faz as novas ficarem depois das antigas). O mínimo normal é 4 fotos por guia, por isso a chamada é esta:
```
cd /home/claude/was-mapa-dados/ferramentas/fotos-guias
python3 -c "import sys; sys.path.insert(0,'lote2-2026-12-25'); import montar; montar.main('03','lote3-2026-12-25/escolha-reforco.json','escolhidas/lote-02z-reforco.json',minimo=1,maximo=2)"
```
3. Subir e rodar `fotos-guias-gerar.yml` com `lote=02`. Baixa só as novas e refaz só as folhas desses guias em `conferencia/lote-02/`.
4. Olhar as folhas. **Reprovou uma do reforço? Apagar a foto de `lote-02z-reforco.json`, não usar `fora.txt`.** O `fora.txt` só guarda guia e número, e o número da busca nova pode ser igual ao de uma foto antiga, que cairia junto.
5. `python3 ferramentas/fotos-guias/aprovar.py 02` e subir. Regrava `escolhidas/mapa-lote-02.json` com as 80 antigas mais as novas.
6. Rodar `fotos-guias-gravar.yml` com `lote=02` e `guias` = só os que ganharam foto. Primeiro `modo=teste`, depois `modo=gravar`. O log diz `TROCADA`. Publicar como em `APLICAR.md`.

Desfazer: apagar `lote-02z-reforco.json`, repetir os passos 5 e 6. Não usar `modo=desfazer`: ele tira a galeria inteira.

**Testado aqui, sem rede**, com os corpos reais dos 4 guias (backup de 25/12) nas 4 línguas: `lote=03` é recusado; `lote=02` com 5 fotos troca a galeria, mantém as 4 antigas e deixa o resto do corpo igual; o maior corpo, com 6 fotos, fica em 35 mil letras (limite: 60 mil). O passo 2 foi ensaiado numa cópia. As 80 fotos de hoje batem com `mapa-lote-02.json` e têm as cópias leves, então `aprovar.py 02` não perde nenhuma. Os passos com rede (3 e 6) não foram rodados.

## Como as consultas foram feitas
- Fotos **sem selo** do Commons vêm das **3 primeiras B:** e também das **2 primeiras C:** (só arquivos soltos na categoria, não nas subcategorias). Essas 5 posições pedem assuntos diferentes: vista de longe, detalhe, gente na atividade, natureza, outra estação. As outras posições só trazem foto com selo.
- A busca em subcategorias (`deepcat`) avisou "Search is currently too busy" em todos os 80 guias dos lotes 1 e 2. Por isso preferi categorias específicas, com arquivos soltos.
- Termos muito gerais trouxeram lixo no lote 2: "Fanal Madeira" trouxe igrejas de madeira da Noruega e da Polônia, e "Ephesus" trouxe altares da Europa.

## Categorias: o que foi conferido
Pela WebSearch em commons.wikimedia.org: ou a página da categoria apareceu, ou o nome apareceu dentro de outra página do Commons (lista de subcategorias ou página de arquivo). As páginas não abrem daqui (o WebFetch devolve erro), e a busca mostra cópias que podem ter anos.
| Categoria | Situação |
|---|---|
| Hardangerfjorden (trolltunga) | **Não confirmada hoje.** Consta como conferida em 24/12 nas notas antigas |
| Levada do Caldeirão Verde (madeira) | Não vista na busca de hoje; o próprio Commons a listou nos avisos de `resultados/lote-02.json` |
| Todas as outras | Vistas hoje |

Nomes que mudaram em relação à lista antiga, que não existiam ou não apareceram: `Svalbardrein` (renas), `Kuwohi` (antes Clingmans Dome), `Cares Trail`, `Laugavegur hiking trail`, `Santa Claus' Village`, `Levadas in Madeira`, `Ancient Greek theatre (Ephesus)`.
Categoria errada não trava: o buscador procura a parecida e anota em `avisos`.

## Ao escolher
Valem as regras do lote 2 (ninguém na beira de penhasco, rosto identificável, marca, foto mole). E mais:
- **hadrians-wall: não usar foto da árvore de Sycamore Gap.** Foi derrubada em setembro de 2023 ([National Trust](https://www.nationaltrust.org.uk/services/media/statement-on-the-felling-of-the-sycamore-gap-tree)).
- **trolltunga, preferir** Låtefossen, o lago e o fiorde: quase toda foto da pedra tem gente na beira.
- **lhasa, tayrona, fez:** há muitos retratos de perto, de peregrinos, monges e indígenas Kogi. Só gente de longe ou de costas.
- **old-havana, route-66:** placas de carro, letreiros e marcas em destaque.
- **mesa-verde, caminito-del-rey, cotopaxi, tongariro, na-pali-coast, samaria-gorge:** antes de escolher foto de gente dentro do lugar ou na trilha, ver em fonte oficial se está aberto. Não conferi.
- **rovaniemi, nordkapp, glencoe, transylvania:** as categorias cobrem a região toda. O alt deve dizer o lugar exato da foto.
- **Fotos antigas:** Havana, Svalbard, Trolltunga e o Mar Morto têm muitas imagens de arquivo. O limite de nota ajuda, mas não barra.

## Reforço de Merzouga: chance baixa
Não achei no Commons nenhuma foto boa de céu estrelado que diga ser de Merzouga:
- `Morrocan desert under moonlight.jpg` (4032 x 3024): vai aparecer na folha, mas **não diz o lugar**. Sem confirmação, não serve para este guia.
- `Sahara Night Sky (229876491).jpeg`: 1350 x 900, menor que o mínimo, e cita outras dunas (Erg Chegaga e Erg Lihoudi).
- `Milky Way Over Rose Valley (17454794180).jpg`: é do Vale das Rosas, não de Merzouga.

Se a busca não trouxer outra, deixar Merzouga com as 4 de hoje, ou pedir uma foto ao Alberto ou a um fotógrafo.

## Não conferido
- As fotos: ninguém viu nenhuma. Autor, licença e tamanho só saem com a busca.
- Quantas fotos boas cada guia vai render. Os mais incertos: `trolltunga`, `hegra-alula`, `vezere-valley-lascaux`, `colca-canyon` e `quebrada-de-humahuaca`.
- Se cada lugar pedido é citado no texto do guia. Conferir ao escolher; se não for, preferir outra foto.
