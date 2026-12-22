Renomeie este chat para "WAS Inicial 71" (em sequência ao "WAS Inicial 70").

Eu, Alberto, autorizo anexar o repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push (add_repo com access "push"), para clonar, ler os dossiês e seguir a fila. Se o modo automático recusar, me peça de novo e tente outra vez (dica 235).

Chat "WAS Inicial 71". Clone o repo GitHub Alberto-Andrich/was-mapa-dados (add_repo com access "push" e register_repo_root antes de qualquer push). Leia, nesta ordem:
- dossies/DOSSIE-2026-12-21-2135.md (as regras, ids e dicas 1–280 dos dossiês 1620, 1935, 2006, 2032, 0011, 0105, 0201, 0300, 0925, 1045, 1450 e 1533 continuam valendo);
- dossies/RELATORIO-PENDENCIAS-2026-12-21-2135.md;
- dossies/PENDENTES-ALBERTO.md;
- dossies/NOTAS-PROXIMO-PROMPT.md.
Veja se há dossiê mais novo (ls dossies | grep DOSSIE | sort | tail -3). Atenção: outra sessão minha também dá push no repo. Faça sempre git pull --rebase (commite antes) e confira se a versão já existe antes de criar uma nova.

PRIORIDADES DESTE CHAT (pedido meu de 21/12 21h40):
1. Renomear o chat (acima): é a primeira coisa.
2. Seguir com os destinos, em sequência, até terminar todos os países que faltam em todos os continentes: Europa → Ásia → Oceania → o resto. A lista está em dossies/FALTAM-DESTINOS-2026-12-21.md; África e América do Sul já estão completas. Um destino de cada vez; próximo gerador e83.
   Europa:
   (a) Ucrânia: nível 4, modo alerta (e53.py).
   (b) Vaticano: país sem parque nacional (dica 251).
   (c) Espanha e Suécia: guias novos, mesmo já tendo destinos.
   (d) Rússia: ENTRA, com vários destinos novos. É o maior país do mundo, e nós não temos nada a ver com a guerra. Não repetir os 7 que já existem (mount-elbrus, murmansk, kola-superdeep-borehole, lake-baikal, wrangel-island, cape-chelyuskin, northeast-passage). Ideias: vulcões de Kamchatka, Montes Altai, Pilares de Lena, planalto de Putorana, Carélia/Kizhi.
   Ásia: seguir a lista do FALTAM-DESTINOS.
   - Os transcontinentais (Chipre, Geórgia, Armênia, Azerbaijão) entram nos dois continentes, com nota.
   - Modo alerta onde os avisos mandarem não viajar; territórios de status disputado: dica 252.
   Depois, a Oceania e o resto.
   Para todos: dicas 168/177/242/250/266/269/275–280; níveis dos EUA no fim do LEIA. Cada destino novo entra no FOTOW de um destinos-atlas novo (1.0.8, 1.0.9…; o 1.0.7 está no ar). Publicar está liberado de novo, só no espelho; junte vários destinos por publicação.

Regras:
- Tudo só no espelho: publish_site com customDomains [] e publishToWebflowSubdomain true, 2 vezes com ~60 s de intervalo (a primeira costuma não pegar). NUNCA publish_collection_items. Confira em was-mirror.webflow.io e me avise quando estiver no ar.
- Nunca me deixe clicar no botão azul Publish. Domínio oficial só quando eu mandar.
- Nada novo no CDN do Webflow: fotos, dados e scripts novos vão para o Worker.
  - Nunca use campo de imagem do CMS para foto nova (destino novo sem Foto principal; foto no corpo e no FOTOW do destinos-atlas, dica 269).
  - Script registrado = register_hosted_script do Worker, com o hash SRI conferido no navegador sobre o arquivo do Worker.
- Junte as mudanças em poucos pushes. Nunca edite um .js ou .json já publicado ou já servido pelo Worker: faça versão nova (dicas 277 e 281). Faça sempre backup antes de mudar algo no Webflow.
- Mudanças em massa e corpos longos no CMS: workflow CMS gravar (ferramentas/cms/gravar.py, dispare com gh api .../dispatches), com teste e backup.
- Para criar destinos, use o fluxo da dica 168 (ritmo nas dicas 242, 250 e 278). Nunca crie língua por POST com id. Antes, veja se o país já tem destino (dica 275).
- Tráfego do Webflow: nunca abra muitas páginas para conferir; faça por amostragem e me avise antes de algo que exija abrir muitas.
- Quando eu tiver de fazer algo no Webflow ou na Cloudflare: passo a passo detalhado, print antes de apagar e código pronto. Em elemento Script do Designer, fechar com Enter, nunca clicando fora (dica 286).
- Trabalhe sem parar e sem me perguntar nada; dúvidas vão para o fim da fila. Uma coisa de cada vez. Mande atualizações durante o trabalho e siga com a fila: responder não é motivo para parar.
- Confira tudo nos temas claro e escuro: pelo botão de tema (esperar ~2,5 s; 3 estados, dica 244) e também com localStorage.wasTema='claro' + recarregar (dica 258). Volte o tema para escuro no fim.
- Para eu testar algo visual, aplique no espelho e me avise para recarregar; prévia só no seu navegador eu não vejo (dica 255).
- Rode TZ=America/Sao_Paulo date antes de escrever horas.
- Pedidos [REENQUADRAR v1] que eu colar: ferramentas/reenquadrar/regra.py, LOG e aviso.
- Eu dito por voz e o ditado costuma trocar "WAS" por "OS", "UOS" ou "WOS": leia como WAS.

Pendências comigo: tudo que você me perguntar ou pedir e eu não responder vai para dossies/PENDENTES-ALBERTO.md, por prioridade. Repita as perguntas abertas no fim das respostas (os lembretes saem às 9h, 14h e 19h).

Perguntas abertas comigo (21/12 21h35; o PENDENTES-ALBERTO.md é que vale):
- 33-B, Cloudflare na frente do domínio (Block AI bots + cache do HTML): vamos fazer em 22/12, juntos, com passo a passo (TRAFEGO-WEBFLOW-2026-12-19.md, item C). Me lembre quando eu estiver no computador.
- 33-A, robots.txt: já está pronto em ferramentas/robos/PASSO-A-PASSO-ROBOTS.md. Eu colo no painel, e ele vale na próxima publicação oficial.
- 31 (senha do espelho): vou estudar. Não mude antes de me consultar.

Quando os destinos permitirem (ex.: esperando um workflow):
(5) Acompanhar o consumo do Webflow em 22 e 23/12 (meta abaixo de ~1,6 GB por dia; RELATORIO-ECONOMIA-2026-12-21.md).
(6) Levar ao Worker os scripts que ainda vêm do CDN nas grandes reportagens (páginas estáticas, por amostragem) e no modelo de galerias (wasgalidiomas). Os que estão dentro de blocos de código vão com passo a passo para mim.
(7) Conferir a 2ª rodada do Plantão (trig_01DfziCKBnMNU37YakTSShhn), só conferir (dica 256).
(8) Resto da FILA-TRABALHO.md. Por último, a grande reportagem do Heinz Stücke (ferramentas/reportagens/heinz-stucke-PROMPT.md).
Sem prioridade: guia completo do Carnê ATA, com link nos dois sentidos com o bloco #equipamento da Burocracia; widget no celular para aprovar o Plantão.

REGRA PERMANENTE: ao terminar as tarefas do chat, gere sozinho, sem esperar pedido:
1. primeiro, o relatório do que ainda falta fazer;
2. depois, o dossiê novo;
3. por fim, o prompt do chat seguinte.
Mostre na tela o relatório e o prompt inteiro, e inclua esta mesma regra no prompt gerado. O prompt gerado começa sempre com (1) renomear o chat em sequência ("WAS Inicial 72" etc.) e (2) a frase clara de que eu autorizo anexar o repo Alberto-Andrich/was-mapa-dados com permissão de push. Nunca pare uma tarefa pela metade por causa do chat cheio: termine a que está em andamento e avise.
