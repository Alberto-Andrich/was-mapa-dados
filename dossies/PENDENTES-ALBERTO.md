# Pendências com o Alberto (perguntas, pedidos e ações que dependem dele)

Regra do Alberto (20/12/2026 18h15): nada fica sem resposta. Toda pergunta, dúvida ou pedido que o Claude fizer e o Alberto não responder fica aqui até ele responder. Lembrar por ordem de prioridade; nas muito importantes, lembrar de hora em hora ou a cada dia, quando ele pedir lembrete. Cada chat novo lê este arquivo no começo e o atualiza no fim (o dossiê aponta para cá). Item respondido vai para "Resolvidas", com a resposta e a data; nunca apagar.

Prioridade: A = trava trabalho ou tráfego; B = importante; C = quando puder.

## Abertas

| # | Prior. | Desde | O quê | Ação do Alberto |
|---|---|---|---|---|
| 26 | C | 21/12 15h05 | Rússia na fila da Europa: o site já tem 7 destinos russos (Elbrus, no continente Europa, Murmansk, Kola, Baikal, Wrangel, Chelyuskin, Passagem do Nordeste). O Claude pulou a Rússia (uma página nova em modo alerta acrescentaria pouco). Também: Espanha (3 destinos) e Suécia (Sarek) já têm destino; a Eslovênia (2 cavernas) ganhou o Triglav mesmo assim. | Responder: pular a Rússia (sim/não) e, para países que já têm destino, fazer guia novo ou pular. Sem resposta, o Claude segue fazendo os países que faltam e pula só a Rússia. |
| 25 | A | 21/12 13h15 | O Worker não publica desde 21/12 10h15 (Brasília). Causa provável: acabaram os 3.000 minutos de build por mês do plano gratuito do Workers Builds (2.985 commits desde 1/12, ~2 min cada; os builds com falha terminam em 0 s, sem rodar). Também havia 20.061 arquivos (> 20 mil); isso já foi corrigido às 13h12 (autorizado): backup-webflow e hemeroteca no .assetsignore, 16.922 arquivos. Fotos de Galičica, Dwejra e Orheiul Vechi e o tema 1.1.36 esperam. | 21/12 13h44: vai assinar quando estiver no computador; até lá, seguir a fila SEM publicar. Fazer: dash.cloudflare.com → Workers & Pages → Plans → Workers Paid (US$ 5); depois was-mapa-dados → Settings → Build → Build watch paths (Include: v1/*, i18n/*, worker/*, wrangler.jsonc, _headers, .assetsignore) e avisar o Claude. |
| 20 | B | 21/12 02h00 | Capa v2 já no espelho (script wascapamapaw 1.1.0, preload e og:image trocados). Falta a troca no Designer: elemento Image da capa por Code Embed (passo a passo em backup-webflow/capa-v2-2026-12-21/PASSO-A-PASSO-DESIGNER.md, mostrado no chat 64) | Só no computador (21/12 09h56: está na rua, no celular; ele avisa quando estiver no computador). Fazer o passo a passo (print antes de apagar) e avisar; não clicar em Publish (21/12 09h57: Alberto faz quando estiver no computador e avisa; não lembrar até ele avisar) |
| 23 | C | 21/12 10h01 | Redirecionamento /servicos/burocracia dá 404 (regra genérica da leva 4 pega o /servicos). A API de 301 só funciona no plano Enterprise, então a troca é no painel. CSV pronto: backup-webflow/slugs-ingles-2026-12-20/redirects-2026-12-21-leva5.csv (829 regras). | Quando estiver no computador (junto com a B20): Delete all + Import, passo a passo em backup-webflow/slugs-ingles-2026-12-20/PASSO-A-PASSO-LEVA5.md (Export antes, sem Publish) e avisar o Claude. Não cobrar antes. |
| 18 | C | 21/12 00h35 | Home: o script wasreportagenshome (faixa de Grandes reportagens, de 29/11) foi corrigido (1.1.8), mas a faixa dele fica escondida porque o rodízio das capas 2.x já põe uma Grande reportagem no topo. | Só no computador (21/12 09h56: quer mais detalhes antes; ele avisa). Levar: o que o script faz, quanto pesa, o que muda se sair, como desfazer. Depois responder: tirar ou deixar (21/12 09h57: Alberto faz quando estiver no computador e avisa; não lembrar até ele avisar) |

## Resolvidas

- 24 (21/12 13h12): manter o reCAPTCHA dos formulários. Pediu para desligar só nas páginas sem formulário: no Webflow isso não é possível (é tudo ou nada; pedido antigo na lista de desejos do Webflow, sem previsão). Fica como está.

- 3 (21/12 09h56): o Alberto confirmou que aprovou ontem à noite (20/12, na conversa da rotina do Radar) os 5 assuntos novos: dias grátis nos parques dos EUA, seca de neve nos EUA, Refúgio da Onça-Pintada, Lago Manly e Wiinipaakw. Falta trabalho do Claude: fotos com licença conferida, CMS, espelho e radar-dados.json (ver backup-webflow/radar-rotina-2026-12-20/LEIA.md).
- 22 (21/12, manhã): o Alberto aprovou as notas do Plantão na conversa da tarefa agendada do Plantão.

- 21/12 08h00 (pedido do Alberto): o prompt de cada chat novo começa com (1) renomear o chat em sequência ("WAS Inicial 67" etc.) e (2) a frase clara de que ele autoriza anexar o repo Alberto-Andrich/was-mapa-dados com permissão de push. Guardado em dossies/NOTAS-PROXIMO-PROMPT.md e aplicado no prompt do chat 67.

- 19 (21/12 01h55): "Capa aprovada". Capa v2 registrada no espelho (wascapamapaw 1.1.0), preload da home e og:image (home e report-an-error) para a v2; publicado e conferido 02h00.

- 16 (21/12 00h22): o Alberto foi dormir e pediu que a grande reportagem do Heinz Stücke fique para DEPOIS das outras tarefas da fila (deixa de ser 1ª prioridade). Está no fim da fila do chat 63.

- 7 (20/12 23h51): o Alberto apagou a tarefa agendada antiga do Radar.
- 10 (20/12 23h57): o Alberto pediu ao Igor a foto de Oleg e Sophie Bely (texto do Claude); aguardar a foto chegar.

- 12 (20/12 23h32): capa v2 da home não é decisão dele agora; é tarefa do Claude (terminar com os símbolos das camadas e mostrar). Está na FILA.
| Desde | O quê | Resposta |
|---|---|---|
| 20/12 22h45 | Plantão: rotina de aprovação pelo celular (17) | 22h48: sim, 8h40 e 17h40, até 5 notas por rodada. Criada 22h52: tarefa agendada "Plantão WAS: rodada de notas para aprovar" (trig_01DfziCKBnMNU37YakTSShhn, aprovação automática, notificação no celular); 1ª rodada 21/12 8h40 |
| 20/12 20h32 | Mini-mapa no Plano do Flávio Leão (11) | 22h45: viu faixas em cima e embaixo; corrigido 22h50 (mini-mapa v133 / destinos-v81, para em 83° N/S), espelho publicado |
| 20/12 20h32 | Plantão: arquivo do Worker ou coleção no CMS com IA (14) | 22h41: segue com o arquivo do Worker; quer aprovar as notas pelo celular, com notificação |
| 20/12 20h32 | Plantão: quando e onde entra no menu (13) | 21h42: no menu Serviços. Feito 21h47 (menu 3.36, marcado novo, 4 línguas), espelho |
| 20/12 20h32 | Plantão: frequência e nota sem imagem (15) | 21h14: pode haver nota sem foto, mas sempre dar preferência a notas com foto; nota muito importante entra mesmo sem foto. (Quantidade por dia: não disse) |
| 20/12 20h32 | Plantão: avaliação (parte da 13) | 20h44–21h08: tirar seletor de idioma interno e a caixa de erro; mais imagens; categoria História; cabeçalho só com título + categorias ao lado, ícone de plantão, entrar direto no Ao vivo, largura toda, Compartilhar em cada nota (1.0.4 e 1.0.5). 21h14: painel na home logo abaixo do mapa (2º item): 2 destaques grandes + 5 cards (Terra, Oceanos, Espaço, Aventura, História) sem repetir |
| 20/12 19h25 | Perfil de Flávio Leão (currículo) | 19h27: 540 km e Mucungo 2022 pelo currículo; aprovou as inclusões; ressalvas desnecessárias; vive entre Ouro Branco e Paraty. 19h45: gravado nas 4 línguas e publicado no espelho |
| 20/12 19h01 | Exploradores fora das categorias | 19h30: as 11 páginas de categoria passam a ler o campo Categorias do CMS (script wascatexploradores 1.0.0); Bill Stone em Espaço (19h09) |
| 20/12 18h30 | Fotos dos 2 destinos no CDN do Webflow ou no Worker | 18h57: WORKER (tarefa do Claude) |
| 20/12 16h00 | Imagem nova do Mapa da aventura na home (salvar em Downloads e ler) | 18h57: AUTORIZO (tarefa do Claude) |
| 20/12 18h30 | Importar o CSV de 301 da leva 4 (825 regras) | 18h30: importado; espelho publicado e testado às 18h33 (5 endereços antigos certos: /reenquadrar, área restrita em português e em inglês misto, logo, loja). Obs.: /e-commerce/was-store abre 404 no espelho (página de loja do Webflow) |
| 20/12 16h29 | Fotos dos destinos sem foto (Suíça Saxônica, Hautes Fagnes) | 18h22: "Procure fotos livres" (tarefa do Claude) |
| 20/12 17h36 | Pedido nº 6 do Reenquadrar que não chegou | 18h22: ignorar; ele pede de novo se precisar |
| 20/12 16h16 | Fotos que sumiram em Destinos e Recordes | 18h22: normalizou |
| 20/12 18h10 | Leva 4 de endereços em inglês (21 páginas) | 18h22: fazer agora (tarefa do Claude) |
| 20/12 18h15 | Lembretes | 18h22: 3 por dia; 18h27: corrigido para 9h, 14h e 19h (tarefa agendada "WAS: lembrete das pendências do Alberto") |
| 20/12 18h22 | Fotos da Suíça Saxônica e das Hautes Fagnes | 18h30: as fotos livres já escolhidas na criação (Bastei, de Neuwieser, CC BY-SA 2.0; passarela, de Timothy Cohen, CC BY 4.0) gravadas no campo Foto principal; espelho publicado |
| 20/12 18h10 | Importar o CSV de 301 da leva 3 (749 regras) | 18h14: importado; testado às 18h20 (6 endereços antigos certos) |
| 20/12 (chat 58) | reCAPTCHA da ferramenta Reenquadrar no Chrome (A1.4) | 17h29: caixa some; decidido usar "copiar e colar" (Reenquadrar 1.0.9, sem reCAPTCHA) |
| 20/12 16h36 | Rotina semanal do Radar | 17h00: religar e rodar agora (tarefa nova criada e disparada) |

- Resolvida 21/12 09h41: B21 — Alberto aprovou os mapinhas da Burocracia 1.0.21 ("Agora os mapinhas ficaram corretos").
- Resolvidas 21/12 09h57: B22 (propostas do Plantão) e B3 (Radar) — Alberto: "Plantão e radar estão resolvidos".
- 21/12 09h57: B20 (capa no Designer) e C18 (wasreportagenshome na home) ficam para quando Alberto estiver no computador; ele avisa e decidimos juntos. Não cobrar nos lembretes.
