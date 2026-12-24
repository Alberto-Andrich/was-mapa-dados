# Lote 11 da conta 2: 17 guias prontos (24/12/2026)
e288 a e302, e304 e e305. **O e303 (Ilha de Moçambique) fica de fora:** o Alberto mandou esperar.
Nada foi gravado no Webflow, publicado nem enviado ao GitHub. O passo 4 foi testado numa cópia, com ids e fotos de mentira.

## Ordem dos comandos (na raiz do repositório)
Antes: `roda.sh` e `sobe.sh` fazem `git add -A` e levam tudo o que estiver na pasta, também arquivos de outros assistentes pela metade. Olhar `git status` primeiro.

1. **Fotos.** Junta os 17 nomes à lista, sem repetir, e roda o workflow (faz as versões de 800 e 1600 px no Worker):
   ```
   grep -vxFf ferramentas/fotos-leves/commons-capas-2.txt ferramentas/destinos/lote11/fotos.txt >> ferramentas/fotos-leves/commons-capas-2.txt
   cp ferramentas/destinos/lote11/consultas-fotos.txt ferramentas/buscar-commons/consultas.txt
   bash ferramentas/cms/roda.sh "Lote 11: guias corrigidos e fotos" fotos-leves.yml
   ```
   O mesmo envio dispara o "Buscar Commons", que devolve autor, licença e tamanho das 17 fotos.
2. **Conferir as licenças** (daqui o Wikimedia Commons não abriu):
   ```
   git pull --rebase
   python3 -B ferramentas/destinos/lote11/lote11.py fotos ferramentas/buscar-commons/resultados.json
   ```
   Tem de dizer "ok" nas 17. "OLHAR" ou "não veio": abrir a página da foto antes de seguir.
3. **Criar os itens** na coleção Destinos com `create_collection_items` e o conteúdo de `criar-itens.json` (17 itens, 4 línguas, rascunho, só nome e slug; uma chamada). Copiar `ids-vazio.json` para `ids.json` e preencher `{slug: id}`. Não criar de novo um slug que já exista.
4. **Trocar os marcadores pelos ids:**
   ```
   python3 -B ferramentas/destinos/lote11/lote11.py ids ferramentas/destinos/lote11/ids.json
   ```
   Para se faltar id, id repetido ou foto. Grava `ferramentas/cms/fila/lote11-1.json` (36), `lote11-2.json` (32) e `lote11-categorias.json` (28). Também faz os registros da receita antiga: `v1/alerta/destinos-paises.json`, atlas novo (`v1/home/destinos-atlas-1.0.NN.js`, o comando diz o número), cópia no gerador e o LEIA dele. **Não usar `lote/publica.py` neste lote:** ele refaz as filas com o espanhol dos botões em "usted".
   Atenção: `destinos-paises.json` é um arquivo já servido, e a receita de todos os lotes acrescenta nele. Se a regra "nunca editar .json publicado" valer também aqui, desfaça só esse arquivo com `git checkout` e faça versão nova.
5. **Gravar os guias:**
   ```
   ferramentas/cms/sobe.sh "Lote 11: filas" && git push -q origin HEAD:main
   ferramentas/cms/dispara.sh lote11-1.json fim
   ferramentas/cms/dispara.sh lote11-2.json fim
   ```
   Esperado: 68 vezes "conferido igual".
6. **Categorias, depois dos guias.** Primeiro em modo teste, que só lê e guarda a cópia:
   ```
   gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f 'inputs[arquivo]=ferramentas/cms/fila/lote11-categorias.json' -f 'inputs[modo]=teste'
   git pull --rebase     # quando o workflow acabar
   python3 -B ferramentas/destinos/lote11/lote11.py categorias backup-webflow/cms-gravar/lote11-categorias-HHMM.json.gz
   ferramentas/cms/dispara.sh lote11-categorias.json fim     # só se disser PODE GRAVAR
   ```
7. **Publicar:** `ferramentas/cms/espera-worker.sh` tem de dizer PRONTO; trocar a versão do atlas no rodapé da Home (página 64deae254b5dc28b31804160: ler e regravar inteiro); ver a contagem regressiva no domínio oficial; publicar 2 vezes, com 95 segundos entre uma e outra. Nunca `publish_collection_items`.
8. **Conferir 3 guias, claro e escuro:** /destinations/luang-prabang (es), /destinations/potosi-cerro-rico (fr), /destinations/sequoia-kings-canyon (pt). Ver a foto, o ícone, o mapa, a foto de compartilhamento e o aviso "Aventure-se com responsabilidade" no fim.
9. **Depois:** colar `entradas.txt` no alto do ENTRADAS-NO-SITE.md. "Busca", "Guias: totais", "Mapa: guias" e "Quando ir" se atualizam sozinhos.

## O que não deve sair
- e303 Ilha de Moçambique, por ordem do dono.
- Dentro do e304 (Luang Prabang), saiu o roteiro do barco lento. Ele parte de Huay Xai, em Bokeo, na faixa de 10 km em que o Canadá pede para evitar viagem não essencial.

## Correções da terceira leitura (páginas oficiais abertas em 24/12/2026)
As ferramentas leem uma cópia guardada; a data é a da própria página.

| Guia | O que mudou | Fonte e data |
|---|---|---|
| e304 Luang Prabang | GRAVE. Convidava a vir de barco lento, com preço e horário. Agora o cartão diz "por ora, não", com o motivo; título, resumo, busca, dados e fontes acompanham. Entraram Bokeo e Boten nos avisos | Canadá, 15/10/2026: travel.gc.ca/destinations/laos. Reino Unido, 19/11/2026: gov.uk/foreign-travel-advice/laos/regional-risks (combates em Bokeo). EUA, 28/07/2026 |
| e304 | Dizia que o CDC afirma que o Laos exige febre amarela: vinha de cópia de 2018. O CDC e o Canadá dizem que não exige. O conselho de levar o certificado ficou | CDC, página do Laos, 23/04/2025; Canadá, 15/10/2026 |
| e304 | Raiva em cães; colete para todos no barco a Pak Ou, perto de onde houve o naufrágio | CDC, a mesma página; The Laotian Times, 23/12/2025 |
| e288 Kuélap | Faltava a fronteira com o Equador, com minas; a Austrália cita ali a região Amazonas. Kuélap fica a cerca de 200 km (conta nossa). Ambulância: 116 (Canadá) e 117 (Austrália) | travel.gc.ca/destinations/peru e smartraveller.gov.au, sem data |
| e289 Potosí | Não há norma oficial mínima de segurança para agências; a Austrália cita os passeios às minas. A página britânica ainda fala em estado de emergência | travel.gc.ca/destinations/bolivia e smartraveller.gov.au, sem data; gov.uk, 02/12/2026 |
| e290 Colônia | Só dava o 911. Entraram 02911 fora de Montevidéu, 105 e 104 | smartraveller.gov.au, sem data; Canadá, 13/10/2026 |
| e290 | O link para Darwin não casava com o texto e faria a geração do lote parar | — |
| e292 Sequoia | A estrada entre os parques em geral fecha do começo de janeiro a meados de março; Cedar Grove reabre no fim de abril ou começo de maio, e não "em abril" | nps.gov, guia de inverno de 09/12/2025 e estradas de 07/12/2026 |
| e302 Grande Zimbábue | Só dava o 112. Entraram 999 e 114 (NetOne) | Canadá, 01/12/2026; Austrália, sem data; gov.uk, "getting help" |
| e305 Ayutthaya | Na fronteira com o Camboja, o Canadá pede para evitar toda viagem (20 km) e a Austrália diz não viajar (50 km). Os dois lugares ficam a mais de 200 km dela | Canadá, 09/12/2026; Austrália, sem data |
| 12 guias | Páginas oficiais da segunda e da terceira leitura entraram na lista de fontes | `fontes.py` |
| 17 guias | Espanhol dos textos fixos em "tú"; espaço que não quebra no francês | `lote11.py` |

As trocas dos e288 a e305 já estão nos arquivos; `terceira_leitura.py` e `fontes.py` ficam de registro. As trocas 1 do e292, 1 e 2 do e304 em `segunda-leitura-lote11.md` foram substituídas por estas: não aplicar de novo.

## Conferido e igual ao texto
- Nível, data e motivo dos EUA: Peru, Bolívia, Uruguai, México, Noruega, Reino Unido, Irlanda, Croácia, Romênia, Zimbábue, Laos, Tailândia.
- Reino Unido: Peru, Bolívia, Uruguai, México, EUA, Noruega, Irlanda, Croácia, Romênia, Zimbábue, Laos, Tailândia. Canadá: os 13 países, com os EUA. Austrália: Peru, Bolívia, Uruguai, México, Zimbábue, Laos (página sem os níveis) e Tailândia; não abri a de Estados Unidos, Noruega, Reino Unido, Irlanda, Croácia e Romênia.
- Nenhum guia fica em área que um governo manda evitar.
- Trechos fechados: Great Smoky (16 e 18/12/2026), Trilha dos Apalaches (12/11/2026), Moher (aviso de 01/08/2026), comboio do Cabo Norte 2027.
- Malária no Zimbábue abaixo de 1.200 m, de novembro a junho (TravelHealthPro).
- Telefones iguais aos de `v1/emergencia/paises-3.json`.

## Não confirmado
- Licença das 17 fotos: ver o passo 2.
- Estado das estradas de Sequoia no dia: a página de condições deu erro; o guia dá o telefone.
- Túnel de Lærdal: a página em inglês não traz o horário das 18h às 6h; quem fez a segunda leitura o viu no site norueguês.
- Muralha de Adriano: a página nacional da trilha não mostra o desvio; ele está no site do condado, lido na segunda leitura.
- Lei da Rota 66: chegou ao presidente em 18/12; sem notícia de assinatura.

## Reler, com data
| Quando | O quê |
|---|---|
| 30 ou 31/12 | Avisos de todos; Bolívia (e289) e fronteira da Tailândia (e305) primeiro. Rota 66 (e294): se a lei foi assinada, trocar o fim da história |
| Depois de 26/12 | e292: tirar o aviso de tempestade de 24 a 26/12 |
| 1 a 5/01 | e291: preço novo do INAH e taxa de turista. e301: preço da rovinietă. e305: tirar a entrada grátis de 31/12 e 1º/01 |
| Meados de janeiro | e289: novo estado de exceção? e293: Cades Cove fecha até 15/01. e305: feira acaba em 17/01 |
| Fevereiro | e288: a emergência de 90 dias acaba no fim do mês. e297: Vindolanda volta a abrir todo dia em 13/02. e300: preços de 2027 |
| 31/03 e abril | e293: Damascus e estrada de Kuwohi. e292: estradas. e295: preço do trem. e296: taxa do platô |

## Sugestões
- Altitude (serviço Saúde e quadro "Antes de ir"): faltam Potosí (ponto mais alto e noite a 4.067 m) e Kuélap (3.000 m; noite a 2.335 m). Pede `altitudes-3.json` e versão nova dos dois scripts.
- `gerador/build.py` ainda escreve os textos fixos em espanhol com "usted". Vale corrigir antes do próximo lote.
- Categorias escolhidas: `CAT`, em `lote11.py`. Dúvida: o Cabo Norte entrou só em Trilhas; poderia entrar também em Polos e geleiras.
