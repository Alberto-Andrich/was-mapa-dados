# Lote 2 de galerias dos destinos (25/12/2026)
**Estado: pedido de busca pronto. NENHUMA foto foi vista nem escolhida. Nada no ar.** As regras gerais são as de `../LEIA.md` e `../APLICAR.md`.

## Os 20 (todos com 1 foto só hoje, sem aviso de viagem em `prioridade.json`, com id no CMS)
Ordem de `prioridade.json`, que foi feita à mão pela fama do lugar: não há medida de acessos por trás.

| # | Destino | Slug | Pré-seleção | O que a galeria precisa mostrar |
|---|---|---|---|---|
| 1 | Dubrovnik | dubrovnik | 5 | muralhas, Stradun, Lokrum |
| 2 | Falésias de Moher | cliffs-of-moher | 2, da mesma série | outro ângulo, papagaio-do-mar, o Burren |
| 3 | Bryce Canyon | bryce-canyon-national-park | 4 | Martelo de Thor, trilha por dentro, neve |
| 4 | Arches e Canyonlands | arches-canyonlands-moab | 4 | Mesa Arch, um arco, Green River |
| 5 | Grand Teton | grand-teton-national-park | 3 | celeiro, lago, alce |
| 6 | Geirangerfjord | geirangerfjord | 4 | Sete Irmãs, Ørnesvingen, vila |
| 7 | Calçada dos Gigantes | giants-causeway | 3 | colunas de perto, Dunluce, ponte de corda |
| 8 | Pamukkale | pamukkale | 3 | terraços, teatro, necrópole |
| 9 | Éfeso | ephesus | 3 | templo de Adriano, mosaico, grande teatro |
| 10 | Delfos e Olímpia | delphi-and-olympia | 3 | tolo, teatro, Olímpia |
| 11 | Vale de Kathmandu | kathmandu-valley | 3, só Patan | Swayambhunath, Bhaktapur, Pashupatinath |
| 12 | Varanasi | varanasi | 3 | barcos, aarti, Sarnath |
| 13 | Samarcanda, Bukhara e Khiva | samarkand-bukhara-khiva | 2, só Bukhara | Shah-i-Zinda e Khiva |
| 14 | Luang Prabang | luang-prabang | 3, só Kuang Si | Wat Xieng Thong, Mekong |
| 15 | Ayutthaya e Sukhothai | ayutthaya-and-sukhothai | 3, só Ayutthaya | Sukhothai (Wat Si Chum), Buda nas raízes |
| 16 | Fez | fez-medina | 3 | porta azul, madraça, rua da medina |
| 17 | Merzouga e Erg Chebbi | merzouga-erg-chebbi | 3 | duna, caravana, noite |
| 18 | Baía de Kotor | bay-of-kotor | 3 | Perast, cidade velha, catedral |
| 19 | Cúpula de São Pedro e Via Francígena | st-peters-dome-vatican | 3 | cúpula por dentro, ponte, Via Francígena |
| 20 | Madeira | madeira-levadas-and-peaks | 3 | levada, floresta, Ponta de São Lourenço |

Pulados na mesma faixa: `hegra-alula`, `old-havana` e `dead-sea` (alerta de cautela); `trolltunga` (quase toda foto tem gente na beira); `sognefjord` (parecido com Geiranger). Os outros 40 da lista antiga (`dossies/w75-parado/fotos-guias-consultas-lote-02.txt`) ficam para o lote 3.

## Arquivos
| Arquivo | O que é |
|---|---|
| `consultas-lote-02.txt` | Pedido de busca, no formato do workflow. Pede pelo nome as 63 fotos da pré-seleção, para aparecerem nas folhas |
| `candidatas.json` | As 63, com o que se leu de autor, licença e tamanho, os avisos e o rascunho do alt em 4 línguas. **Foto não conferida em nenhuma** |
| `montar.py` | Junta a escolha (número, foco, alt) com os dados do Commons e recusa licença ruim, língua faltando ou foto repetida |
| `autores-acrescentar.json` | 4 nomes certos de autor, para somar a `../autores.json` se essas fotos forem escolhidas |

## Comandos, na ordem (conversa principal, na raiz do repo)
**1. Disparar a busca.** `tmp/lote-01` tem 58 MB e a busca para em 60 MB: tem de sair na mesma subida (a escolha do lote 1 acabou, e as folhas continuam no histórico do git). Subir a pasta `consultas/` dispara a busca sozinha.
```
cd /home/claude/was-mapa-dados && git pull --rebase
git rm -r -q ferramentas/fotos-guias/tmp/lote-01
cp ferramentas/fotos-guias/lote2-2026-12-25/consultas-lote-02.txt ferramentas/fotos-guias/consultas/lote-02.txt
git add ferramentas/fotos-guias/consultas/lote-02.txt ferramentas/fotos-guias/lote2-2026-12-25
git commit -m "Fotos dos destinos: lote 2, pedido de busca" && git push
```
Parou no meio? `gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-buscar.yml/dispatches -f ref=main`

**2. Escolher (um assistente, com olhos).** `git pull`; olhar `tmp/lote-02/<slug>-1.jpg`, `-2`, `-3` e ler `resultados/lote-02.json` (autor e licença que valem). Escolher **4 por guia** (2 x 2; 5 e 6 também fecham sem espaço vazio) e escrever `lote2-2026-12-25/escolha.json` no formato do topo de `montar.py`. Depois:
```
P=ferramentas/fotos-guias
python3 $P/lote2-2026-12-25/montar.py 02 $P/lote2-2026-12-25/escolha.json $P/escolhidas/lote-02.json
```
Subir `escolhidas/lote-02.json` e, se preciso, `autores.json`. Guia com menos de 4 boas: mudar as linhas dele em `consultas/lote-02.txt` e subir; só ele é refeito, e as folhas dele mudam de número.

**3. Baixar e reduzir.** `gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-gerar.yml/dispatches -f ref=main -f 'inputs[lote]=02'`
São uns 160 arquivos a mais em `v1/leves-h`. Hoje `v1/` já tem 20.126: ver se o build da Cloudflare passou.

**4. Conferir (outro assistente, que não escolheu).** `git pull`; olhar `conferencia/lote-02/*.jpg`; reprovadas em `fora.txt`. Se reprovar, repor até 4 antes de seguir. Depois `python3 ferramentas/fotos-guias/aprovar.py 02` e subir. Daqui em diante o mapa já mostra as fotos.

**5. Gravar**, só depois do build da Cloudflare:
```
R=repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-gravar.yml/dispatches
gh api -X POST $R -f ref=main -f 'inputs[modo]=teste'  -f 'inputs[lote]=02'
gh api -X POST $R -f ref=main -f 'inputs[modo]=gravar' -f 'inputs[lote]=02' -f 'inputs[guias]=dubrovnik'
```
Publicar como em `APLICAR.md`, olhar Dubrovnik (claro e escuro, celular, tablet e computador, foto ampliada) e então o mesmo `gravar` sem `guias`.
Desfazer: `modo=desfazer`, `lote=02`.

## Ao escolher
- Vale o que reprovou foto no lote 1: ninguém na beira de penhasco (Moher, Bryce), ninguém em cima dos arcos, rosto identificável, marca ou logotipo, foto mole ou escura.
- Varanasi: nenhuma foto de cremação nem de gente se banhando de perto. Não usar `Dhamek Stupa, Sarnath.jpg` (GONG JIE): os dados da câmera falam em licença não comercial.
- Kathmandu: foto de antes de 25/04/2015 pode mostrar prédio que o terremoto derrubou. Duas da pré-seleção são de 2010 e 2014.
- Uma foto por assunto: a pré-seleção tem pares repetidos, marcados em `aviso`.
- Alt e legenda são o mesmo texto. Os 63 rascunhos vêm do título e da descrição do arquivo: refazer olhando a foto.

## Não conferido
- As fotos: nitidez, impacto, corte, pessoas. Ninguém viu nenhuma.
- As páginas do Commons não abriram daqui: a leitura foi só dos trechos que a busca na web mostrou. Em 11 das 63 falta autor ou licença (`null` no JSON). O workflow lê os dois direto do Commons e descarta sozinho licença não aceita.
- Os nomes das categorias. Categoria errada não trava: o buscador procura a parecida e anota em `avisos`.
- Se a busca por nome (`intitle:`) traz as 63: não foi testada contra o Commons.
