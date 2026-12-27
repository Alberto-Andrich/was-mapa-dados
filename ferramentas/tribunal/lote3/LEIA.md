# Tribunal da História, lote 3: os 2 últimos casos (27/12/2026)
**Nada foi gravado no Webflow, publicado nem enviado ao GitHub.** Com estes dois, a série chega a 20.

| Caso | Arquivo | Endereço | Balança |
|---|---|---|---|
| O mapa de Vinland é falso? | `casos/mapavinland.py` | /court-of-history/is-the-vinland-map-a-fake | quase todos de um lado |
| Quando chegaram os primeiros humanos à América? | `casos/primeirosamericanos.py` | /court-of-history/when-did-the-first-people-reach-the-americas | pende |

**Não rodar `fila.py preparar`:** ele reescreve listas dos outros lotes. Os comandos são na raiz do repositório. `sobe.sh` leva tudo o que estiver na pasta: olhar `git status` antes, porque há outros assistentes trabalhando.

## Passos
**1. Monte Verde primeiro.** Seguir `monte-verde/LEIA.md`. O caso novo tem ligação para essa página.

**2. Fotos.** Ver antes se `ferramentas/buscar-commons/consultas.txt` não está em uso por outro lote. O envio dispara sozinho "Buscar Commons" (licença e miniatura) e "Fotos leves" (1600 e 800 em `v1/leves-h`).
```
cp ferramentas/tribunal/fotos/consultas-lote3.txt ferramentas/buscar-commons/consultas.txt
grep -vxFf ferramentas/fotos-leves/commons-capas-2.txt ferramentas/tribunal/fotos/lista-lote3.txt >> ferramentas/fotos-leves/commons-capas-2.txt
git add ferramentas/tribunal ferramentas/buscar-commons/consultas.txt ferramentas/fotos-leves/commons-capas-2.txt
git commit -m "Tribunal lote 3: 2 casos e pedido das fotos" && git pull --rebase --autostash && git push origin HEAD:main
gh run list -R Alberto-Andrich/was-mapa-dados -L 4      # esperar as duas terminarem
git pull --rebase --autostash
python3 -B ferramentas/tribunal/fila.py licencas | tail -2
```
Conferir licença e tamanho, abrir as duas fotos ao lado da legenda e do alt em `fotos_casos.py`, acertar `pos` e pôr `'conferida':True`.
- `v1/leves-h/Vinland_Map_HiRes-ec4613d9-1600.webp`: a Vinlanda Insula (alto, à esquerda) tem de aparecer no cartão.
- `v1/leves-h/Archeologists_Uncover_Ice_Age_Footprints__7970cc77-e177-4e4f-e8c01c5a-1600.webp`: as duas cabeças têm de aparecer. Não há restos humanos.
- Reservas, já nas consultas: `Ausschnitt der Vinland-Karte.jpg` e `Footprints at the Trench (5f00efce-524f-4981-9286-8d2a83af5fa8).JPG`.

**3. Itens no CMS.** `data_cms_tool` > `create_collection_items` com `ferramentas/tribunal/criar-itens-lote3.json`, uma chamada só, como no lote 2. Pôr os 2 ids em `ferramentas/tribunal/ids.json`, com o slug como chave.

**4. Fila.**
```
python3 -B ferramentas/tribunal/monta.py todos
python3 -B ferramentas/tribunal/fila.py ids ferramentas/tribunal/ids.json ferramentas/cms/fila/tribunal-lote3.json mapavinland,primeirosamericanos
bash ferramentas/cms/sobe.sh "Tribunal lote 3: fila" && bash ferramentas/cms/dispara.sh tribunal-lote3.json fim
```
Esperado: 8 vezes "igual".

**5. Espelho.** Publicar só o espelho. Ver os 2 casos em pt e fr, claro e escuro, no computador e no celular; e a entrada, com 20 cartões. A entrada lê a coleção: nada a mudar nela. Depois, o oficial.

**6. Ligações de volta**, com os casos no ar (textos em `LIGAR.md`):
```
python3 -B ferramentas/tribunal/lote3/ligar.py filas
python3 -B ferramentas/tribunal/lote3/ligar.py casos
python3 -B ferramentas/tribunal/monta.py vinland brasil
python3 -B ferramentas/tribunal/fila.py ids ferramentas/tribunal/ids.json ferramentas/cms/fila/lig-lote3-casos.json vinland,brasil
bash ferramentas/cms/sobe.sh "Tribunal lote 3: ligações"
for f in lig-lote3-perfis lig-lote3-guias lig-lote3-casos; do bash ferramentas/cms/dispara.sh $f.json fim; done
```
Se o Monte Verde já tiver sido gravado sem a ligação: ler o CMS de novo e rodar `monte-verde/gera.py ligacao`. Publicar o espelho e o oficial.

**7. Busca.** Registrar os 2 casos em `ENTRADAS-NO-SITE.md` (o envio dispara o índice) ou:
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/busca-indice.yml/dispatches -f ref=main -f 'inputs[forcar]=/court-of-history,/accidental-discoveries/monte-verde-mastodon'
```

## O que mudou nos casos (as cópias de `conta2-c` não foram tocadas)
Os dois foram lidos inteiros nas 4 línguas. `monta.py todos`: 20 OK, e as 18 saídas antigas ficaram idênticas.

| Caso | Mudança | Fonte |
|---|---|---|
| Primeiros humanos | White Sands: escavação publicada em 14/10/2026, 20 camadas com pegadas, 23.500 a 21.700 anos, riscos de varas de carga. "55 datas" virou "dezenas", porque a conta cresceu | [USGS](https://www.usgs.gov/publications/humans-experienced-abrupt-environmental-changes-white-sands-during-last-glacial) |
| | DNA: resposta de Ben Potter, David Reich, Surovell e outros; os artigos seguiram até 6/11/2026. Era só "genes não datam um sítio" | [Meltzer](https://www.tandfonline.com/doi/full/10.1080/20555563.2026.2727824), [Potter](https://www.tandfonline.com/doi/abs/10.1080/20555563.2026.2747537) |
| | DNA: revisão da Universidade do Kansas, 20 mil a 14 mil anos | [Fox News](https://www.foxnews.com/travel/ancient-dna-challenges-theories-about-when-humans-first-reached-north-america) |
| | Macacos-prego: entrou a resposta de Fabio Parenti. O RETORNO-3 dizia não ter achado resposta da equipe; o nosso perfil de Guidon já a trazia | [Correio Braziliense](https://www.correiobraziliense.com.br/ciencia-e-saude/2023/01/5065229-estudo-que-nega-presenca-humana-na-pedra-furada-e-invalido-diz-arqueologo.html) |
| | Cerutti: "a tese mais fraca" virou "a tese com menos apoio" | Tom neutro |
| Mapa de Vinland | es: "Vinlandia" virou "Vinland", como no resto do site; "de Ohio State University" virou "de la Universidad Estatal de Ohio" | Língua |
| | Ligação para o caso dos nórdicos em "Para ir mais longe" | RETORNO-3, item 6 |
| Os dois | `consulta` 27/12/2026, `titulo_curto`, `NOMES` em `nomes_fontes.py` | Como no lote 2 |

Nome e frase do cartão ficaram como vieram: os nomes têm até 57 letras e as frases até 62; os outros casos vão até 61 e 70.

Programas: `monta.py` deixa um caso ligar para outro que já tem id mas ainda não está na busca. `fila.py ids` aceita uma lista de casos no fim; sem ela, segue exigindo id e foto de todos os 20. Testado: a fila do lote 2 refeita assim sai idêntica à que foi gravada.

## Fica para decidir ou olhar
1. **Ordem na home:** com data de 27/12, os 2 casos ficam em 13º e 14º, fora dos 9 da home. Para abrirem a lista, pôr a data do dia da publicação em `PUBS` (`fila.py`), se for outro dia.
2. **Tamanho:** o caso dos primeiros humanos ficou longo, 1.432 palavras em português na página montada, contando fontes. O maior até aqui era o de Cabral, com 1.347.
3. **Mapa de Vinland, licença:** o domínio público vale nos Estados Unidos; o Commons avisa que outros países podem ter outra regra. A legenda diz isso. Se incomodar, trocar pela gravura de Formaleoni (`Nordenskiöld 1897 Figure 07 LOC Image 034.jpg`).
4. **Envelhece rápido:** os observadores da escavação de setembro preparam um artigo. Procurar de novo no dia de publicar.
5. **Achado fora do pedido:** o perfil de Leif Eriksson termina com "terras que ninguém tinha pisado". Havia povos indígenas ali há 6 mil anos. Não mexi.
6. **Leitura das fontes novas:** só trechos da busca; nenhuma página foi aberta. Nenhum falante nativo leu o inglês, o espanhol e o francês.
