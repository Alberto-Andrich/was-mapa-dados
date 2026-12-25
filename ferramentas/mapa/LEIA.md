# Mapa da aventura: v99, cards novos, lugares da vida, teses, fotos e avisos (24/12/2026)

Aprovado pelo Alberto (16h52, 16h55 e 17h06). **Ainda não aplicado.** Contém a v98: aplicar só a v99.

| Peça | O que faz |
|---|---|
| `ferramentas/mapa/versao_99.py` | Gera `mapa-aventura-v99.js` a partir da v98. Nunca editar o .js |
| `v1/mapa-aventura/exploradores/exploradores-2-*.json` | Exploradores com a ficha (nascimento, morte, idade, grande feito, quem passou por aqui). O `-1-` continua, para a v98 |
| `v1/mapa-aventura/exploradores/exploradores-vida-2-*.json` | Lugares da vida e teses. Só é pedido quando alguém abre um explorador |
| `v1/mapa-aventura/guias/fotos/{língua}-{0..15}.json` | Até 8 fotos por guia. O mapa pede só o pedaço do guia aberto |
| `mapa-vulcoes-v4`, `mapa-cumes-v3`, `i18n/dados-v2-*` | Fichas conferidas (`VULCOES-V4.md`). As três trocas vão sempre juntas |

- **Explorador:** foto em pé, inteira, com a ficha ao lado. Lugares da vida numerados e ligados por linha; “Ver todos no mapa”.
- **Teses:** ponto tracejado com “?”, sempre com o que diz a maioria dos historiadores e as fontes dos dois lados.
- **Lugares:** “Quem passou por aqui”. Fotos lado a lado com três ou mais; tocar amplia.
- **Aviso no card do guia:** guia sem aviso próprio herda o `al` da ficha ligada (K2, Yasur, Orizaba e mais 6): mesma caixa, sem o resumo que convida, com ⚠ na busca e no botão. As outras fichas do mesmo guia também perdem meses e “o que fazer”. É feito no JS, com os dados do dia: ficha que ganhar `al` já passa o aviso ao guia.
- **Fotos no foco:** `gerar_guias.py` guarda o foco também quando a foto já está no corpo do guia.

**Câmera (defeitos achados e consertados)**
1. `evCam` prendia a latitude em 76°: Thank God Harbor (81,6° N) ficava fora da tela.
2. `restrPlano` contava a altura inteira do mapa, mesmo com o card cobrindo a metade de baixo. Agora conta a parte livre.
3. Um toque no meio de um voo encerrava o voo antigo ainda de longe; esse fim abria a visão mundial por cima do voo novo (Pinzón). O começo de um voo novo não troca mais de mapa (vale só para voos; os botões de zoom seguem como na v98). O defeito já existia na v98, com menos ocasiões de aparecer.
4. Quem deu a volta ao mundo ficava com o ponto aberto em outra cópia do mundo.
5. No polo, o zoom do mapa plano fica limitado; muito de perto, o ponto saía da tela.

**Aplicar**
1. Enviar ao GitHub os arquivos da tabela, `ferramentas/mapa/`, `ferramentas/mapa-exploradores/` e os workflows `mapa-guias.yml` e `mapa-exploradores.yml`.
2. Rodar “Mapa: guias” e depois “Mapa: exploradores”. A primeira põe as fotos do lote 1 nos cards.
3. Esperar o Worker responder 200 em `mapa-aventura-v99.js`, `mapa-vulcoes-v4.json`, `mapa-cumes-v3.json`, `i18n/dados-v2-en.json`, `exploradores/exploradores-2-pt.json`, `exploradores/exploradores-vida-2-pt.json` e `guias/fotos/pt-0.json`.
4. No rodapé da página do Mapa da aventura (id `6b072e4ec1da4130bfc80325`), trocar só `mapa-aventura-v98.js` por `mapa-aventura-v99.js`. Publicar e olhar uma vez em cada tema.

**Desfazer:** voltar a linha para `v98`. Nenhum arquivo que a v98 lê mudou de nome ou de formato. Atenção: a v98 volta a mostrar as fichas antigas de vulcões e cumes, sem os avisos novos.

**Testes (24 e 25/12/2026):** Playwright, Chromium simulado, página de teste com os mesmos ids da de verdade, satélite trocado por cor lisa. Scripts e capturas em `/home/claude/w75/mapa99/` (não vão ao repo).
- Exploradores, lugares, teses, fotos (`t2.py`): 6 combinações nas 4 línguas, claro e escuro, 360, 390 e 1440, sem falha na última rodada de cada uma.
- Cards dos 255 exploradores (`t1.py`): francês 360 claro e inglês 1440 escuro, 518 de 518. Português e espanhol em 360 não foram rodados até o fim.
- Avisos nos 9 guias (`av9.py`): 558 de 558. Vulcões e cumes (`v4.py`): 740 de 741; a falha é do teste, que abriu outro lugar ao buscar “Aso”.
- Lugares e teses perto dos polos: 273 de 273. Toque no meio de um voo: 10 de 10 (antes, 6 de 10).
- O que já existia na v98 (`reg.py`): círculos, busca, flor, card, links, globo e falha de arquivo.
- **Não visto:** celular de verdade, satélite de verdade e o menu do site por cima.

---

# Mapa da aventura: v98, camada Exploradores (24/12/2026)

Pedido do Alberto: cada explorador na cidade em que nasceu. **Nada foi aplicado nem publicado.** A v98 contém a v96 e a v97: aplicar só a v98.

| Peça | O que faz |
|---|---|
| `ferramentas/mapa/versao_98.py` | Gera `mapa-aventura-v98.js` a partir da v97. Mexeu numa anterior? Rodar 96, 97 e 98, nesta ordem |
| `v1/mapa-aventura/exploradores/exploradores-1-{pt,en,es,fr}.json` | 255 pessoas no mapa e 15 sem ponto. Gerados por `ferramentas/mapa-exploradores/gerar_exploradores.py` |

- **Letra da camada:** `I`. Cada pessoa é um lugar próprio na conta dos círculos. O texto do círculo diz “5 lugares e 7 exploradores”.
- **Card:** foto, categoria escrita, anos, “Nasceu em…”, aviso de ponto aproximado, de região ou disputado, link do perfil na língua da página e quem mais nasceu ali. No celular, a foto em pé aparece inteira.
- **Anel tracejado:** região ou lugar disputado. Ponto aproximado de cidade certa (`p:"a"`) tem anel normal, e o card avisa.
- **Quando carrega:** depois que o mapa apareceu. Se o arquivo falhar, a linha sai do painel e o resto segue igual.
- **Busca:** quem tem a palavra no nome vem antes de quem só nasceu naquele lugar.
- **Vindo do perfil** (`/explorers/...`), o mapa abre no ponto da pessoa.
- **Mapa de uma categoria:** `?f=exploradores&cat=pol` (códigos em `cores.json`; o nome na língua da página também vale). Numa página própria: `<script>window.WAS_MAPA={f:'exploradores',cat:'pol'}</script>` antes do script do mapa. Ainda carrega o mapa inteiro, com as áreas protegidas; falta a versão leve.

**Aplicar**
1. Os 24 perfis novos precisam estar no ar; senão o link do card dá 404. Se algum não estiver, rodar “Mapa: exploradores”, que tira do mapa quem não está publicado.
2. Enviar ao GitHub e esperar o Worker responder 200 em `mapa-aventura-v98.js` e em `exploradores/exploradores-1-pt.json`.
3. No rodapé da página do Mapa da aventura (id `6b072e4ec1da4130bfc80325`), trocar só `mapa-aventura-v95.js` por `mapa-aventura-v98.js`. Publicar e olhar uma vez em cada tema.

**Desfazer:** voltar a linha para `v97` (sem exploradores) ou `v95` (como antes).

---

# Mapa da aventura: v96 (círculos para tudo, mapa mais leve) e v97 (roseta), 24/12/2026

Pedidos do Alberto (24/12/2026, 13h08 e 13h43). **Nada foi aplicado nem publicado.** A v97 contém a v96: aplicar só a v97. A v96 fica como volta curta.

| Peça | O que faz |
|---|---|
| `ferramentas/mapa/versao_96.py` | Gera `v1/mapa-aventura/mapa-aventura-v96.js` a partir da v95. O CSS continua o v11 |
| `ferramentas/mapa/versao_97.py` | Gera `mapa-aventura-v97.js` a partir da v96. Mexeu no 96? Rodar os dois, nesta ordem |

**Círculos (v96)**
- Todas as camadas de fichas entram no mesmo grupo (`agrupa`). O número é o total de **lugares** das camadas ligadas. Lugar = guia + fichas ligadas a ele + fichas de mesmo nome a menos de 60 km (`mkLugares`, campo `f.lu`); conta uma vez.
- Dois círculos ficam sempre a 46 px ou mais (34 px do zoom 8 em diante; 58 px no globo de longe). O maior círculo tem 46 px.
- O grupo depende do zoom (degraus de meio) e das camadas, nunca da posição: ao arrastar, nada é refeito. O MapLibre desenha só os blocos da tela; a visão mundial descarta o que está fora.
- O lugar aberto sai do círculo e aparece com o próprio ícone; o círculo que ficaria por baixo dele vai para o lado.
- **Áreas protegidas (10,5 mil):** só pontinhos, sem número, de longe e de perto. Com número, haveria quatro conjuntos de círculos coloridos (um por tipo) por cima dos vermelhos. O pontinho maior ainda junta várias áreas, e o toque aproxima.
- Leitor de tela e teclado: `#mk-tela`, lista invisível do que está na tela (até 80), nas 4 línguas; Tab entra, setas andam.

**Desempenho (v96)**
- Visão mundial: ao arrastar, o fundo (imagem, pontinhos, rotas e nomes) é desenhado uma vez com margem e só desliza. `visMover` = mudou a posição; `visPedir` = mudou o conteúdo.
- Os números das áreas eram elementos HTML reposicionados a cada quadro; saíram.
- **Modo leve:** liga sozinho com pouca memória declarada (até 2 GB, ou até 4 GB com até 4 núcleos) ou quando metade dos quadros de um arrasto passa de 50 ms. Baixa a nitidez para 1,25, tira a sombra das rotas, não carrega a imagem de 4096 px (só quando ligado desde a abertura) e, na pinça, estica a imagem pronta. O iPhone não declara memória: lá só os quadros medidos decidem. Para comparar no mesmo aparelho: `?leve=1` liga, `?leve=0` desliga.

**Roseta (v97)**
- Do zoom 8 em diante, o toque no círculo abre as pétalas: até 8, uma volta; de 9 a 20, duas; acima de 20, a lista no card. De longe, o círculo aproxima; se os lugares estão no mesmo ponto, aproxima e já abre.
- Genérica: `rosAbre([lng,lat], [{rotulo, sub, icone, retrato, cor, abrir}])`. `icone` = canvas ou endereço; `retrato` = foto, cortada em círculo; sem os dois, a inicial. Para testes: `window.__wasRoseta.abre(...)`.
- Se o nome não couber embaixo da pétala (10 ou mais no celular), aparece com o mouse ou com o teclado, e o leitor de tela sempre lê.

**Aplicar**
1. Enviar ao GitHub `ferramentas/mapa/`, `mapa-aventura-v96.js` e `mapa-aventura-v97.js`; esperar o Worker responder 200 nos dois.
2. No rodapé da página do Mapa da aventura (id `6b072e4ec1da4130bfc80325`), trocar só `mapa-aventura-v95.js` por `mapa-aventura-v97.js`. Se a linha ainda for de outra versão, trocar o número dela. O resto da linha não muda.
3. Publicar e olhar uma vez em cada tema.

**Desfazer:** voltar a linha para `mapa-aventura-v96.js` (sem a roseta) ou `mapa-aventura-v95.js` (como antes). Nenhum dado mudou.

**Testes (24/12/2026):** Playwright, mapa simulado sem satélite, 4 línguas, claro e escuro, 390 e 1440. v97: círculos, busca e card, 492 de 492; flor, 99 de 99; globo, links e falhas de arquivo, sem erro. Não visto: celular de verdade.

---

# Mapa da aventura: guias de destino no mapa (v94, 24/12/2026)

Pedido do Alberto (24/12/2026): o mapa reflete o portal todo, se atualiza sozinho, e o clique num lugar abre o card dele. Esta é a ETAPA 1 (guias). **Nada foi aplicado nem publicado.**

## Como funciona
| Peça | O que faz |
|---|---|
| `ferramentas/mapa/gerar_guias.py` | Lê os guias publicados nas 4 línguas (API do CMS, 22 chamadas, nenhuma página aberta) e grava `v1/mapa-aventura/guias/guias-1-{pt,en,es,fr}.json` (cerca de 96 KB cada, comprimido) |
| `.github/workflows/mapa-guias.yml` | Roda todo dia às 5h50 de Brasília, depois de cada “Guias: totais” e à mão. Só grava se mudou |
| `v1/mapa-aventura/mapa-aventura-v94.js` | Cópia do v93 com a camada “Guias de destino”, o card, o filtro por categoria, os grupos e os avisos. O CSS continua o v11 |
| `ferramentas/mapa/aviso_fichas.py` | Gerou as versões novas dos JSONs feitos à mão, com o aviso oficial em 20 fichas |
| `ferramentas/mapa/guias-log.txt` | Resultado da última rodada: guias fora do mapa, pontos a conferir e todas as ligações ficha → guia |
| `ferramentas/mapa/paises-50m.json.gz` | Contorno dos países (Natural Earth 1:50m, domínio público). O `v1/mapa-base-natural-earth.json` tem terra e fronteiras, mas não diz qual país é qual |

- **Coordenada:** a que o próprio guia traz nos dados para o Google (`geo`); na falta, a do mini mapa (`data-mm`). O programa confere se cai no país do guia. Se não cair, o guia fica fora do mapa e vai para o log. Dez lugares (ilhas pequenas, mar aberto, Bering, Saara Ocidental) foram conferidos à mão e estão em `CONFERIDO`.
- **Mesmo lugar, um ponto só:** a ficha antiga e o guia são ligados no gerador por nome e distância. A ficha ganha o botão do guia, e o pino do guia só aparece se a camada da ficha for desligada. As exceções conferidas à mão estão em `A_MAO`. A tabela `LUGPAG` do código ficou só de reserva.
- **Alerta:** `a:2` é “não viaje” (lista `FORA` de `servicos/quando/coleta.py`, ou guia que abre dizendo para não ir); `a:1` é cautela (lista `ESCONDE`, ou alerta máximo no país). O card mostra o aviso, sem resumo e sem meses, e o botão diz “Ler a situação e os avisos”. O texto sai do guia e de `v1/alerta/alertas.json`, relidos todo dia. Toda ficha antiga ligada a um guia com alerta perde “o que fazer” e meses sozinha.
- **Cache:** nome fixo, como `v1/guias` e `v1/quando`. O Worker entrega com `max-age=0, must-revalidate` e ETag: o navegador pergunta se mudou e, se não mudou, recebe só um 304. Não precisa de número novo nem de `?v=`. Se o **formato** mudar, subir `N` no gerador e o nome no mapa.
- **Se o arquivo de guias falhar:** o mapa abre como antes, sem a camada, e as 20 fichas continuam com o aviso.
- **Link direto:** `/world/adventure-map?f=guias` abre só os guias. Quem vem da página de um guia cai no ponto dele.

## Como aplicar (nesta ordem)
1. Enviar ao GitHub: `ferramentas/mapa/`, `.github/workflows/mapa-guias.yml`, `v1/mapa-aventura/guias/`, `mapa-aventura-v94.js` e os 9 JSONs novos (`cumes-v2`, `destaques-v2`, `mergulho-trekking-v2`, `camadas2-v2`, `vulcoes-v3`, `fauna-ativ-v2`, `castelos-v3`, `cavernas-v4`, `naufragios-v2`).
2. **Rodar “Mapa: guias” uma vez antes de trocar a página.** O arquivo atual foi feito com cópias locais do CMS (textos das 9h45 de 24/12): em parte dos guias o resumo é a descrição para o Google, e faltam alguns continentes.
3. Esperar o Worker responder 200 em `v1/mapa-aventura/mapa-aventura-v94.js` e em `guias/guias-1-pt.json`.
4. No rodapé da página do Mapa da aventura (id `6b072e4ec1da4130bfc80325`), trocar **só** esta linha:
```html
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-aventura-v93.js"></script>
```
por:
```html
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-aventura-v94.js"></script>
```
O tutorial continua **antes** dela. As outras linhas não mudam.
5. Publicar e olhar uma vez em cada tema.

**Desfazer:** voltar a linha para `mapa-aventura-v93.js`. Os JSONs antigos não foram tocados. Para parar a rotina, apagar `mapa-guias.yml`.

## Ao cadastrar
- Guia novo entra sozinho no dia seguinte (ou na hora, rodando “Mapa: guias”). Precisa de `geo` nos dados para o Google e de país.
- Guia que virar “não vá”: pôr em `FORA`, em `coleta.py`. O mapa lê a mesma lista.
- Categoria nova do CMS vira filtro sozinha.

## Testes (24/12/2026)
Playwright, com o mesmo HTML e os mesmos scripts da página, 4 línguas, claro e escuro, 390 e 1440: 456 verificações certas (pt 120, en 112, es 112, fr 112), mais 9 à parte (grupos, globo, link, volta do guia, cronológico, falta do arquivo). Abertura igual à do v93 dentro da variação da máquina. **Não visto:** satélite da NASA e da EOX (trocado por uma cor lisa), celular de verdade, e o menu do site por cima do mapa.

## ETAPA 2 (plano, nada feito)
1. **Camadas alimentadas pelo cadastro.** Hoje são 496 fichas em 9 JSONs à mão. Primeiro, um gerador por coleção do CMS que já exista, no molde deste. O que não tem coleção (naufrágios, cavernas, castelos, cumes) precisa de uma: decisão do Alberto, porque ocupa itens do CMS. A alternativa é um arquivo único no repositório.
2. **Um cadastro, várias etiquetas.** Ficha única `{id, nome, x, y, etiquetas:[…]}`; a camada é um filtro de etiqueta. A baleia entra em “mamíferos aquáticos” e em “migrações” sem repetir a ficha.
3. **Camada de migrações:** aves, mamíferos terrestres, baleias, raias-manta oceânicas e tartarugas. Cada ficha com rota, meses por trecho e fonte. Reaproveita os 44 pontos de baleias e as linhas de `mapa-rotas.json`. Pesquisa e segunda leitura antes de entrar.
4. **Página própria por tema, com mapa só dele.** O mesmo script, aberto por filtro. Falta aceitar categoria no link (hoje só `?f=guias`) e uma versão leve, sem as 10,5 mil áreas protegidas. Começar pelas 12 categorias dos guias, que já têm página.
5. “Animais gigantes” foi só exemplo do Alberto: não criar sem ele decidir.
