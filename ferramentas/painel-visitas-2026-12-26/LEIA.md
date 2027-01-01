# Painel de visitas do site (26/12/2026, pedido do Alberto às 22h21)
**Estado: PROPOSTA testada no simulador. Nada foi ligado, enviado nem publicado.**

## Decisão
**Contagem própria no porteiro**, guardada num Durable Object do próprio Worker, com o painel em `https://www.worldadventuresociety.org/porta/painel`, fechado por senha que o Alberto cria na própria página. Não precisa de conta nova, token nem painel da Cloudflare. O Google Analytics (já instalado) continua como segunda opinião.

## Caminhos comparados (documentação lida em 26/12/2026)
| Caminho | A favor | Contra | Custo | Privacidade |
|---|---|---|---|---|
| **Contagem no porteiro + Durable Object (escolhido)** | Conta todo mundo, inclusive quem recusa cookies ou bloqueia o Google; separa robôs; ao vivo; nenhum segredo a guardar | Código nosso para cuidar; não sabe quantas pessoas diferentes vieram; trava o Rollback para versões anteriores (ver Riscos) | Incluso no Workers Paid: 1 milhão de pedidos e 50 milhões de linhas gravadas por mês; depois, US$ 0,15 e US$ 1 por milhão ([preços](https://developers.cloudflare.com/durable-objects/platform/pricing/)) | Só somas por hora. Sem IP, cookie ou identificador do visitante |
| Porteiro + Workers Analytics Engine | Gravação que não espera, feita para isso | Ler os números exige um token "Account Analytics Read" ([guia](https://developers.cloudflare.com/analytics/analytics-engine/get-started/)): segredo e passos do Alberto | 10 milhões de registros por mês inclusos; ainda não cobrado ([preços](https://developers.cloudflare.com/analytics/analytics-engine/pricing/)) | Igual, se gravarmos só o mesmo |
| Porteiro + D1 | Banco comum, sem travar o Rollback | O token padrão dos envios automáticos não lista D1 ([permissões](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/)): o envio poderia falhar até ele mudar o token | Parecido | Igual |
| Cloudflare Web Analytics | Poucos cliques para ligar ([guia](https://developers.cloudflare.com/web-analytics/get-started/)) | Script no navegador, que bloqueadores barram; não guarda utm ([perguntas](https://developers.cloudflare.com/web-analytics/faq/)); fica no painel da Cloudflare; sem inscrições | Sem preço na página lida | Boa |
| Cloudflare GraphQL | Mede na borda, já existe | Exige token; mistura robôs; adaptativo por amostra ([limites](https://developers.cloudflare.com/analytics/graphql-api/limits/)) | Sem custo à parte na página lida | Boa |
| GA4 Data API com conta de serviço | Pessoas diferentes, tempo de visita, campanhas | Projeto no Google Cloud, chave secreta e acesso à propriedade: muitos passos. **Só conta quem clica em Aceitar** | Grátis dentro da cota: 200 mil fichas por dia ([cotas](https://developers.google.com/analytics/devguides/reporting/data/v1/quotas)) | Usa cookies, com aviso |
| Looker Studio | Pronto, sem código | Dados com frescor de 1, 4 ou 12 horas ([tabela](https://docs.cloud.google.com/looker/docs/studio/manage-data-freshness)): não serve para a noite do lançamento. Só quem aceita cookies | Versão comum gratuita (não conferido hoje) | Igual ao GA4 |

## O que dá para testar já hoje, sem ligar nada
1. `painel.html` aberto no computador: painel com números de EXEMPLO.
2. Google Analytics > Relatórios > Tempo real: usuários ativos nos últimos 5 e 30 minutos ([ajuda](https://support.google.com/analytics/answer/9271392?hl=pt-BR)). Só quem aceitou os cookies.

## Como funciona
- `worker/index.js` pega a resposta pronta do porteiro e chama `contaVisita`, que não espera nada. Os pedidos de 1 segundo viram um envio só, por trás (`waitUntil`, que [não atrasa a resposta](https://developers.cloudflare.com/workers/runtime-apis/context/)).
- **Visita** = chegada de fora do site. **Página** = cada página aberta. Não há contagem de pessoas únicas: exigiria identificar alguém.
- **Conta:** página (sem parâmetros), língua, país, cidade aproximada (desde 27/12), origem, aparelho, hora. Minuto a minuto só guarda 2 dias, e só dois totais.
- **Fora da conta de gente:** robô declarado; "parece robô" (sem língua no pedido, Chrome sem os sinais normais, ou rede de servidor alugado); equipe (cookie do link secreto); script lendo página; prévia do navegador; erro 404.
- **Inscrições:** o formulário vai direto ao Webflow, sem passar pelo porteiro. A página avisa `/porta/inscrito` depois do "Pronto!", só com a palavra teaser ou portal. A lista do Webflow é a que vale.
- **Se a contagem falhar:** o erro é engolido; após 3 falhas seguidas descansa 1 minuto. As contas perdidas aparecem no fim do painel, quando ele volta.

## Como o painel recebe os números com segurança
- O repositório é público, mas nele só há código e o exemplo. Os números ficam no Durable Object, que não tem endereço na internet.
- `/porta/painel/dados.json` só responde a quem entrou. Sem sessão: 401.
- Criar a senha exige o link secreto, uma única vez. Ela é guardada embaralhada (PBKDF2 com sal); sessão de 30 dias em cookie HttpOnly. Ninguém, nem o Claude, precisa conhecê-la. 20 tentativas a cada 15 minutos.
- Fora do Google (noindex), sem cópia guardada, sem abrir dentro de outro site.
- No modo real, os números de exemplo nunca são usados: sem dados, mostra zero; sem conexão, avisa.

## Como ligar (só com a ordem do Alberto)
1. `sh ferramentas/painel-visitas-2026-12-26/testes/monta.sh` e `node ferramentas/painel-visitas-2026-12-26/testes/teste.mjs` (em /tmp; não envia nada).
2. **1º envio:** `node ferramentas/painel-visitas-2026-12-26/aplicar.mjs .` na raiz; olhar o diff; enviar. Muda `worker/index.js`, `worker/porteiro.js` (só um `export`), `worker/teaser-html.js`, `ferramentas/teaser/porteiro_html.mjs`, `wrangler.jsonc`; cria `worker/contagem.js`, `contagem-cofre.js`, `painel-html.js` e `v1/site/medicao-1.0.1.js`. Se alguma âncora mudou, o script para sem gravar.
3. Conferir que o build passou e o teaser abre nas 4 línguas. `/porta/painel` tem de mostrar "Crie a senha do painel".
4. O Alberto cria a senha logo em seguida (PASSOS-ALBERTO.md).
5. **2º envio**, com `v1/site/medicao-1.0.1.js` já respondendo 200: em `worker/porteiro.js`, `MEDICAO = '/v1/site/medicao-1.0.1.js'`. Sem isso, as inscrições do portal não contam (as do teaser contam).
**Quando:** domingo 27 ou segunda 28/12, para ter dias de prova. Não ligar no dia 31.

**Desligar a contagem:** `LIGADA = false` em `worker/contagem.js`. **Nunca** apagar do `wrangler.jsonc` as linhas `durable_objects` e `migrations`, nem o `export { ContagemWAS }`: a Cloudflare recusaria o envio.
**Esqueceu a senha:** `GERACAO` + 1 em `contagem-cofre.js`. Os números ficam. Quem for criar a nova precisa do link secreto.

## Riscos
1. **Rollback:** depois do 1º envio, o botão Rollback da Cloudflare não volta a versões anteriores a ele ([regra](https://developers.cloudflare.com/workers/configuration/versions-and-deployments/rollbacks/)). Às posteriores, volta. Pelo mesmo motivo, um `git revert` completo do envio falha: desligar pela chave acima.
2. **Primeiro envio não provado na conta real.** O pacote foi montado com `wrangler --dry-run`. O token padrão dos envios lista edição de Workers Scripts, mas a página não cita Durable Objects; espero que baste. Se o envio falhar, a versão atual continua no ar.
3. **Quem tem o link secreto** pode criar a senha antes do Alberto. Por isso ele cria logo após o envio.
4. **Robô bem disfarçado** ainda pode passar por gente, e gente em VPN de servidor alugado pode cair em "parece robô". Os dois números aparecem no painel.
5. **WhatsApp** quase nunca se identifica. Divulgar com `?utm_source=whatsapp` resolve. No Instagram, `?utm_source=instagram`.
6. **Às 20h59**, a página de quem está no teaser recarrega sozinha e pode contar como nova visita.
7. Alguém pode forçar avisos falsos de inscrição; há teto de 60 por minuto, e a lista do Webflow confirma.
8. Não há contagem anterior à ligação: o painel começa do zero.

## Testes de 26/12
28 conferências no simulador, com o Worker inteiro: antes e depois da abertura, senha, cookies, origem, robôs, privacidade, 1.500 páginas em rajada (1.500 contadas) e 4 defeitos de propósito (sem cofre, cofre com erro, cofre travado, erro na contagem): a página saiu com 200 em todos. Diferença de tempo por página dentro da oscilação do simulador (menos de 1 ms). O teste antigo da cópia na borda passou (14). O simulador só aceita a data de compatibilidade 2026-08-01, não a 2026-11-01 do site.
Telas em `telas/`: exemplo (computador, tablet, celular; claro e escuro), entrada e painel real vazio.

## 27/12/2026, 11h55: conserto da criação da senha
- No iPhone, o campo do link era do tipo senha, e o gerador de senhas do aparelho escrevia por cima do link colado (causa provável; o link estava certo). Agora é campo de texto, à vista.
- Aceita o link inteiro, só o código, ou o link no meio de um texto.
- Atalho de um toque: `/porta/painel/entrar/<chave>` reconhece o aparelho e abre o painel já sem o campo do link. A chave nunca vai para o repositório.
- Testes: `atalho.mjs` (7) e `teste.mjs` (28) certos. O `aplicar.mjs` já foi usado: não rodar de novo.

## 27/12/2026: cidades (pedido do Alberto)
- Bloco "Cidades" ao lado de "Países": as 12 mais frequentes do dia. Só visita de gente; robô, "parece robô" e equipe ficam fora.
- Vem do lugar aproximado que a Cloudflare já informa ao Worker (`req.cf`). Guarda só a soma por hora de "Belo Horizonte|MG|BR". Nunca IP, latitude, longitude ou CEP, nem a ligação da cidade com página ou aparelho.
- Até 400 cidades diferentes por hora; o resto soma em "Outras cidades". Visita sem cidade não inventa nome: aparece em "Sem cidade conhecida".
- Os nomes chegam como a Cloudflare manda; os de fora podem vir em inglês ("Lisbon"). O país sai em português.
- O cofre é o mesmo: nenhuma tabela, senha ou número antigo mudou. Dias antes de 27/12 não têm cidade (data fixa em `DIA_CIDADE`, no `painel.html`).
- **Mudar o painel:** editar `painel.html` e rodar `node testes/gera-painel.mjs`. A pasta `proposta/` ficou como estava em 26/12; o código que vale é o de `worker/`.
- **Testes:** `sh testes/monta.sh` (não usa mais o `aplicar.mjs`), depois `teste.mjs` (28), `atalho.mjs` (7) e `cidades.mjs` (19).

## 28/12/2026: ranking de páginas (pedido do Alberto)
- O bloco "Páginas mais vistas" virou "Ranking de páginas", logo depois do gráfico por hora: posição, nome, endereço clicável, aberturas, porcentagem e barra. Mostra 10; "Mostrar mais" vai a 30 e a 50.
- Períodos: o dia escolhido, 7 dias, 30 dias (os dois contam hoje) e desde o início. Tudo sai da tabela `horas` (dim `pagina`): nenhuma tabela nova, nenhum número antigo mudou.
- Custo: os 3 períodos longos são refeitos no máximo a cada 60 s, só com o painel aberto. As horas já fechadas ficam somadas na memória; a cada vez só as últimas 2 horas são lidas de novo. Por isso "Desde o início" pode ficar até 1 minuto atrás de "Hoje".
- A porcentagem é sobre as páginas do portal. A página de espera (`teaser`) e os endereços fora do padrão (`outras`) aparecem numa linha à parte. Robôs e equipe (cookie do link secreto) não entram.
- Antes da abertura (31/12, 20h59) o ranking fica vazio, com uma frase explicando.
- **Nomes:** `v1/painel/nomes-1.0.0.json`, feito por `node testes/gera-nomes.mjs` a partir de `v1/busca/indice.json`. Rodar de novo quando o índice da busca mudar. Página sem nome, ou arquivo fora do ar: aparece o endereço.
- "Línguas" e "Aparelhos" subiram para o lado de "De onde vieram"; "Países" e "Cidades" continuam lado a lado.
- **Testes:** `sh testes/monta.sh`, depois `ranking.mjs` (23), `teste.mjs` (28), `atalho.mjs` (7) e `cidades.mjs` (19).

## 1/1/2027: visita confirmada e nome dos "Outros"
- **Por quê:** na madrugada de 1/1, 617 "visitas de gente" em 1h25 eram quase todas um robô que finge ser navegador.
- **Como:** `v1/site/medicao-1.0.3.js` avisa `/porta/visto` depois de 2 segundos seguidos com a página à vista. Vai só o caminho, o nome do site de origem e a marca da campanha (nunca o código do gclid ou fbclid). Não depende do aceite de cookies: não lê nem grava nada no aparelho e não identifica ninguém.
- **Guarda:** as mesmas somas por hora, com "c-" na frente (`c-pagina`, `c-origem`, `c-pais`, `c-cidade`, `c-aparelho`, `c-lingua`; totais `c-visitas`, `c-paginas`), e a tabela nova `vistos` (minuto a minuto, 2 dias). Nenhum número antigo muda.
- **Fora:** equipe (was_porta), robô declarado, servidor alugado, POST de outro site (403), navegador que se declara automático. Teto de 600 avisos por minuto; o que passar aparece no fim do painel.
- **Painel:** "Só confirmadas" (padrão) e "Todas". Vermelho = confirmada; cinza = sem confirmação ou contagem antiga. O começo da confirmação é gravado sozinho, com o que já havia naquela hora: o que veio antes nunca é chamado de robô.
- **Limites:** quem sai em menos de 2 segundos ou não usa JavaScript fica sem confirmação. Robô com navegador de verdade confirma.
- **"Outros":** guarda o nome curto do robô declarado (até 30 caracteres, 40 nomes por hora, dim `outro`).
- **Testes:** `sh testes/monta.sh`; depois `confirmada.mjs` (42), `teste.mjs` (28), `atalho.mjs` (7), `cidades.mjs` (19), `ranking.mjs` (23) e `barras.mjs` (40 telas). Em 1/1, `teste`, `ranking` e `atalho` deixaram de depender da data: o portal já abriu, e os dois primeiros falhavam só por isso.

## 1/1/2027: tempo de permanência
Bloco novo no painel. Guia, limites, como desfazer e teste: `ferramentas/permanencia-2027-01-01/LEIA.md`.
