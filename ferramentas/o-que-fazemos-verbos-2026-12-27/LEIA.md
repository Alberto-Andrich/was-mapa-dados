# "O que fazemos" em cinco verbos

## 1.1.2 (31/12/2026): WAS Bases ligada. APLICADA
Texto aprovado pelo Alberto às 15h29, com a etiqueta "Em construção". No espelho às 15h34 e no oficial às 15h37 e 15h39. O rodapé da página `64deae254b5dc28b318042a2` chama `o-que-fazemos-1.1.2.js` (não se cola HTML). **Desfazer:** voltar a linha para a 1.1.1 (`backup-webflow/o-que-fazemos-2026-12-31/rodape-antes.html`) e publicar.

## 1.1.0 (27/12/2026, 16h32): nomes separados e WAS Sentinel. PRONTA, não aplicada
`v1/site/o-que-fazemos-1.1.0.js`, no lugar da 1.0.1. A folha é a mesma, `o-que-fazemos-1.0.0.css`.
- WASlives, WASculture e WASconservation viram **WAS Lives, WAS Culture, WAS Conservation** (e WAS Bases, desligado).
- "Segurança na aventura" vira **WAS Sentinel**, com o mesmo nome nas 4 línguas, ainda "Em construção". A linha que explica: "O programa de segurança da WAS, para prevenir acidentes: preparar-se melhor e voltar bem para casa." O aviso de que a WAS não faz resgate continua igual. A chave em `programas-ligados.json` passou a ser `sentinel`.
- `gerar.py` agora grava também o `.js` (a versão está em `VERSAO`). Nada mais mudou em relação à 1.0.1 (comparado língua por língua).

**Aplicar:** (1) subir o arquivo e ver se abre; (2) no rodapé da página `64deae254b5dc28b318042a2`, trocar `o-que-fazemos-1.0.1.js` por `o-que-fazemos-1.1.0.js`; (3) publicar o espelho e conferir pt e fr, claro e escuro; (4) oficial; (5) reler a busca de `/about/what-we-do`. O SEO não muda.
**Desfazer:** voltar a linha do rodapé para a 1.0.1 e publicar.

**Conferido** em Chromium local, página simulada: pt e fr em 1440 e 390, claro e escuro, mais en em 820, es em 320 e dois casos com o `tema-1.1.45.js`. Menor contraste 7,1, sem rolagem lateral, sem erro. Não conferido: a página real.

Daqui para baixo, o registro da 1.0.0.

---

PROPOSTA. Nada foi aplicado no Webflow. Página `64deae254b5dc28b318042a2` (`/about/what-we-do`).
O sim do Alberto (27/12, 12h56) vale para os cinco verbos e para os cinco programas de 2027. Os textos e os itens marcados abaixo ainda esperam.

## Como fica
Abertura de duas frases, um índice dos cinco verbos e cinco blocos. Só HTML e CSS: não há `.js`.

| Verbo | Programas | Situação |
|---|---|---|
| Encontrar | Adventure Crossroads (com Bate-Papo e Café em "Como são os encontros") | já está na página |
| | WASlives, "Em construção" | um dos cinco de 2027 |
| | Embaixadores WAS | um dos cinco de 2027 |
| Explorar | Expedições oficiais da WAS (Uyuni 2017, jubartes 2020, Brejões 2021 e 2023) | existe |
| | Expedições parceiras | existe no portal |
| | WASbases | **[ESPERA O SIM]**, escrito e DESLIGADO |
| Conhecer | WAS History | um dos cinco de 2027 |
| | WASculture | existe |
| Ensinar | WAS na Escola, "Em construção" | **[ESPERA O SIM]** |
| | WAS Science, "Em construção" | **[ESPERA O SIM]** |
| Cuidar | WAS Aventura Segura, "Em construção", com o aviso do 193 | um dos cinco de 2027; o nome **[ESPERA O SIM]** |
| | WASconservation (novo mutirão em preparo, sem data) | um dos cinco de 2027 |

Fora, por decisão: WAScamp, WAScampus, WASchampions, WASbrothers e o nome WASrescue. Mais Verde Que Nunca também não aparece.
WASbases está desligado porque quem lê "base" pode ir até lá, e falta confirmar se a de Socorro continua.

## Arquivos
- `v1/site/o-que-fazemos-1.0.0.css`: estilo e ícones. Depois de publicado, não editar: versão nova.
- `programas-ligados.json`: a lista simples. `true` mostra, `false` esconde. Depois: `python3 -B gerar.py`, e colar de novo o HTML no Webflow.
- `textos.py`: todos os textos, nas 4 línguas.
- `gerar.py`: monta os HTML. Para se achar travessão, endereço fora do índice da busca, título ou descrição longos demais, ou embed com mais de 50.000 caracteres.
- `html-pt.html`, `html-en.html`, `html-es.html`, `html-fr.html`: um embed por língua.
- `html-4-linguas.html`: um embed só, com as 4 línguas; o CSS mostra a da página.

Se todos os programas de um verbo forem desligados, o verbo mostra no lugar uma ligação para o que já existe no portal.

## Aplicar
1. Subir o CSS e conferir se abre: `https://was-mapa-dados.albertoandrich.workers.dev/v1/site/o-que-fazemos-1.0.0.css`. Só depois mexer na página.
2. Guardar uma leitura nova da página (textos e visibilidade, 4 línguas) em `backup-webflow/`.
3. Criar o HTML Embed logo depois da seção "Nosso trabalho" e antes de "Nossos programas". Escolher um caminho:
   - **A, recomendado (melhor para busca):** quatro embeds, cada um visível só na sua língua. No Designer: escolher a língua em Locale, clicar no embed, Element settings > Visibility. A ajuda do Webflow descreve a visibilidade por língua no Designer; não conferi se a API também faz.
   - **B, mais rápido:** um embed só, com `html-4-linguas.html`. Já se fez assim no total de guias. O ponto fraco: cada página leva o texto das 4 línguas no código.
4. Esconder (Visibility: off), sem apagar. Os números são dos textos; o que se esconde é a seção que os contém:
   - seção "Nosso trabalho": título `7f180d1c-57f6-32ab-6f74-48c3665f04f4`, texto `37a2eacf-b885-667d-4478-1372b513b81d`, frase das línguas `cb7135d8-a2be-8d17-f889-791dd2cdca4c`;
   - seção "Nossos programas": título `a9ea0886-d0b2-cb49-6092-e240d407f9c8` e todas as caixas (Crossroads `1d0568dc-ae91-f30e-229b-0a27bf48ba14`, Bate-Papo `ec4d1a24-7a7a-8565-ba8c-ff48a7aa610d`, Café `75e5fedd-96d9-87c3-1bd9-a92e4eb49f13` e as 13 que já estão escondidas).
   - **Ficam:** menu, título "O que fazemos" (`fb713687-cae5-d674-77d2-f7223b5f6870`), a linha de ligações do fim (Conhecendo a WAS, Onde estamos, Quem somos...) e o rodapé. Se o título estiver dentro da seção "Nosso trabalho", esconder só o que está listado, e não a seção.
5. SEO nas 4 línguas (abaixo).
6. Publicar o espelho. Conferir nas 4 línguas, claro e escuro, 1440 e 390: uma língua só por página, nenhum bloco antigo, um H1.
7. Oficial. Depois, reler o índice da busca para `/about/what-we-do`.

## Desfazer
Esconder (ou apagar) o embed novo e religar as seções "Nosso trabalho" e "Nossos programas". As 13 caixas continuam escondidas, como hoje. Voltar título e descrição pela leitura do passo 2. O CSS pode ficar.

## SEO
| | Título (até 65) | Descrição (até 160) |
|---|---|---|
| pt | O que fazemos: os programas da World Adventure Society | Encontros, expedições, história, educação e cuidado com a natureza: os programas da World Adventure Society, organizados em cinco verbos. |
| en | What we do: World Adventure Society programmes | Talks, expeditions, history, education and care for nature: the programmes of the World Adventure Society, organised around five verbs. |
| es | Qué hacemos: los programas de la World Adventure Society | Encuentros, expediciones, historia, educación y cuidado de la naturaleza: los programas de la World Adventure Society, en cinco verbos. |
| fr | Ce que nous faisons : les programmes de la WAS | Rencontres, expéditions, histoire, éducation et respect de la nature : les programmes de la World Adventure Society, en cinq verbes. |

O inglês é britânico (programmes, organised). A página atual usa "programs".

## O que sai da página de hoje
**Do texto longo de "Nosso trabalho":**
- "oferecemos treinamentos especializados";
- "proporcionamos experiências e vivências únicas" e "participamos de exposições relevantes" (fica a exposição do metrô, com ano e número);
- "networking entre associados e parceiros" e "expertise de nossos membros";
- o convite "Junte-se a nós e faça parte";
- os títulos "Nosso trabalho" e "Nossos programas".

**Do Crossroads, Bate-Papo e Café:** o sorteio de brindes, a comparação com um happy hour e as frases que explicam a importância do programa. O resto continua: primeira edição, formato, tempo das palestras, sentido do nome, os três dias de 2018, quem já participou.

**Continua, em outro lugar:** conteúdo próprio nas 4 línguas (no verbo Conhecer).

## Conferido
Chromium local, com a página simulada (não a do Webflow): 1440, 820, 390 e 320, claro e escuro, 4 línguas por amostra, e o embed das 4 línguas. Quatro casos com o `tema-1.1.44.js` de verdade. Menor contraste: 7,1. Alvos de toque com 44 px ou mais, sem rolagem lateral, sem id repetido. Endereços conferidos no índice da busca, menos `/#linha-do-tempo`, que é uma seção da home.
**Não conferido:** a página real no Webflow, com o CSS dela; leitor de tela; leitura do en, es e fr por outra pessoa.

## Perguntas ao Alberto
1. Os textos podem ir ao ar? (sim/não)
2. O nome fica "WAS Aventura Segura"? (sim/outro). Já existe um programa brasileiro de turismo chamado Aventura Segura.
3. WAS na Escola e WAS Science aparecem já, com "Em construção"? (sim/não)
4. A base de Socorro continua? Se sim, ligo WASbases. (sim/não)
5. As jubartes de 2020 entram como expedição oficial? Hoje o mapa do portal só chama de oficiais Uyuni e Brejões. (sim/não)
6. "Ambassadors Program" vira "Embaixadores WAS", com o nome traduzido em cada língua? (sim/não)
7. Em inglês, "WAS History" pode soar como "já era". Pus "World Adventure Society History". Fica? (sim/não)
8. Pode sair o "Junte-se a nós" do texto antigo? (sim/não)
