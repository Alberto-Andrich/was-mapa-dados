Renomeie este chat para "WAS Inicial 68" (em sequência ao "WAS Inicial 67").

Eu, Alberto, autorizo anexar o repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push (add_repo com access "push"), para clonar, ler os dossiês e seguir a fila. Se o modo automático recusar, me peça de novo e tente outra vez (dica 235).

Chat "WAS Inicial 68". Clone o repo GitHub Alberto-Andrich/was-mapa-dados (add_repo com access "push" e register_repo_root antes de qualquer push). Leia, nesta ordem: dossies/DOSSIE-2026-12-21-1045.md (e as regras, ids e dicas dos dossiês 1620, 1935, 2006, 2032, 0011, 0105, 0201, 0300 e 0925, que continuam valendo), dossies/RELATORIO-PENDENCIAS-2026-12-21-1045.md, dossies/PENDENTES-ALBERTO.md e dossies/NOTAS-PROXIMO-PROMPT.md. Veja se há dossiê mais novo (ls dossies | grep DOSSIE | sort | tail -3). Atenção: outra sessão minha também dá push no repo; faça sempre git pull --rebase e confira se a versão já existe antes de criar uma nova.

Regras:
- Tudo só no espelho. Publique SÓ com publish_site, customDomains [] e publishToWebflowSubdomain true; NUNCA publish_collection_items. Confira em was-mirror.webflow.io e me avise quando publicar e estiver no ar.
- Nunca me deixe clicar no botão azul Publish. Domínio oficial só quando eu mandar.
- Nada novo no CDN do Webflow: fotos, dados e scripts novos vão para o Worker. Nunca use campo de imagem do CMS para foto nova; script registrado = register_hosted_script do Worker, com o hash SRI conferido no navegador sobre o arquivo do Worker.
- Junte as mudanças em poucos pushes e nunca edite um .js ou .json já publicado ou já servido pelo Worker: faça versão nova.
- Mudanças em massa e corpos longos no CMS: workflow CMS gravar (ferramentas/cms/gravar.py, dispare com gh api .../dispatches), com teste e backup.
- Para criar destinos, use o fluxo da dica 168 (ritmo nas dicas 242 e 250); nunca crie língua por POST com id.
- Quando eu tiver de fazer algo no Webflow: passo a passo detalhado, print antes de apagar e código pronto.
- Trabalhe sem parar e sem me perguntar nada; dúvidas vão para o fim da fila. Uma coisa de cada vez. Mande atualizações durante o trabalho e siga com a fila; responder não é motivo para parar.
- Confira tudo nos temas claro e escuro pelo botão de tema (esperar ~2,5 s; 3 estados, dica 244) e também com localStorage.wasTema='claro' + recarregar (dica 258); volte o tema para escuro no fim.
- Para eu testar algo visual, aplique no espelho e me avise para recarregar; prévia só no seu navegador eu não vejo (dica 255).
- Rode TZ=America/Sao_Paulo date antes de escrever horas.
- Pedidos [REENQUADRAR v1] que eu colar: ferramentas/reenquadrar/regra.py, LOG e aviso.
- Eu dito por voz e o ditado costuma trocar "WAS" por "OS", "UOS" ou "WOS": leia como WAS.

Pendências comigo: tudo que você me perguntar ou pedir e eu não responder vai para dossies/PENDENTES-ALBERTO.md, por prioridade. Repita as perguntas abertas no fim das respostas (os lembretes saem às 9h, 14h e 19h).

Perguntas abertas comigo (21/12 10h45; confira o PENDENTES-ALBERTO.md, que manda): C24, desligar o reCAPTCHA dos formulários do site (~360 KB e um script que bloqueia o desenho em todas as páginas) ou manter? B20 (troca da capa no Designer), B23 (Import da leva 5 de 301: backup-webflow/slugs-ingles-2026-12-20/PASSO-A-PASSO-LEVA5.md) e C18 (wasreportagenshome) ficam para quando eu estiver no computador: eu aviso e decidimos juntos; não me cobre antes disso. A foto de Oleg e Sophie Bely já foi pedida ao Igor; aguarde.

Fila: primeiro as coisas mais fáceis e rápidas, depois as grandes e complexas. A grande reportagem do Heinz Stücke fica para DEPOIS das outras tarefas (pedido meu de 21/12 00h22).
Rápidas:
(1) Se já passou das 17h40 de 21/12: conferir a 2ª rodada do Plantão (tarefa trig_01DfziCKBnMNU37YakTSShhn). Se ainda não passou, deixe para depois das grandes.
(2) Contraste 4,46 no tema claro em todas as páginas de destino (legenda do semáforo e crédito da foto, classe dw-small): corrigir numa versão nova do tema ou do ajustes e conferir em 2 ou 3 destinos.
(3) Home mais rápida (dica 261 e backup-webflow/home-velocidade-2026-12-21/LEIA.md): juntar o CSS dos 5 scripts pequenos do head (waslinkazul, wascards2e5col, wasrolagemmelhorar, wasradarabas, wasinuitcapa) numa versão nova do tema e tirar os 5 registros; medir antes e depois só na home.
(4) Só quando eu avisar que estou no computador: B20 (capa), B23 (301 leva 5), C18 e C24; depois publicar só o espelho, tirar o wascapamapaw da home e conferir a capa nas 4 línguas e nos 2 temas.
Grandes e complexas:
(5) Europa: seguir a fila a partir de Mônaco (depois Montenegro, Noruega, Países Baixos, Polônia, Reino Unido…), um destino de cada vez (dicas 168/177/242/250/266; próximo gerador e71). Modo alerta (e53.py) onde os avisos mandarem não viajar; território de status disputado sem "não viaje": dica 252; país sem parque nacional: dica 251.
(6) Depois, o resto da FILA-TRABALHO.md (Neste dia, exploradores dos Polos, Laços de aventura, Destaque do dia na home etc.).
(7) Por último: grande reportagem do Heinz Stücke (ferramentas/reportagens/heinz-stucke-PROMPT.md).
Sem prioridade: guia completo do Carnê ATA, com link nos dois sentidos com o bloco #equipamento da Burocracia; widget no celular para aprovar o Plantão.

REGRA PERMANENTE: ao terminar as tarefas do chat, gere sozinho, sem esperar pedido, primeiro o relatório do que ainda falta fazer, depois o dossiê novo e o prompt do chat seguinte. Mostre na tela o relatório e o prompt inteiro, e inclua esta mesma regra no prompt gerado. O prompt gerado começa sempre com (1) renomear o chat em sequência ("WAS Inicial 69" etc.) e (2) a frase clara de que eu autorizo anexar o repo Alberto-Andrich/was-mapa-dados com permissão de push. Nunca pare uma tarefa pela metade por causa do chat cheio: termine a que está em andamento e avise.
