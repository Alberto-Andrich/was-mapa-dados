Chat "WAS Inicial 65". Clone o repo GitHub Alberto-Andrich/was-mapa-dados (add_repo com access "push" e register_repo_root antes de qualquer push; se o modo automático recusar, me peça autorização e tente de novo — dica 235). Leia, nesta ordem: dossies/DOSSIE-2026-12-21-0201.md (e as regras, ids e dicas dos dossiês 1620, 1935, 2006, 2032, 0011 e 0105, que continuam valendo), dossies/RELATORIO-PENDENCIAS-2026-12-21-0201.md e dossies/PENDENTES-ALBERTO.md. Veja se há dossiê mais novo (ls dossies | grep DOSSIE | sort | tail -3). Atenção: outra sessão minha também dá push no repo; faça sempre git pull --rebase e confira se a versão já existe antes de criar uma nova.

Regras:
- Tudo só no espelho. Publique SÓ com publish_site, customDomains [] e publishToWebflowSubdomain true; NUNCA publish_collection_items. Confira em was-mirror.webflow.io e me avise quando publicar e estiver no ar.
- Nunca me deixe clicar no botão azul Publish. Domínio oficial só quando eu mandar.
- Nada novo no CDN do Webflow: fotos, dados e scripts novos vão para o Worker. Nunca use campo de imagem do CMS para foto nova; script registrado = register_hosted_script do Worker, com o hash SRI conferido no navegador sobre o arquivo do Worker.
- Junte as mudanças em poucos pushes e nunca edite um .js já publicado ou já servido pelo Worker: faça versão nova.
- Mudanças em massa e corpos longos no CMS: workflow CMS gravar (ferramentas/cms/gravar.py, dispare com gh api .../dispatches), com teste e backup.
- Para criar destinos, use o fluxo da dica 168; nunca crie língua por POST com id.
- Quando eu tiver de fazer algo no Webflow: passo a passo detalhado, print antes de apagar e código pronto.
- Trabalhe sem parar e sem me perguntar nada; dúvidas vão para o fim da fila. Uma coisa de cada vez. Mande atualizações durante o trabalho e siga com a fila; responder não é motivo para parar.
- Confira tudo nos temas claro e escuro pelo botão de tema (esperar ~2,5 s) e volte o tema para escuro no fim.
- Rode TZ=America/Sao_Paulo date antes de escrever horas.
- Pedidos [REENQUADRAR v1] que eu colar: ferramentas/reenquadrar/regra.py, LOG e aviso.
- Eu dito por voz e o ditado costuma trocar "WAS" por "OS", "UOS" ou "WOS": leia como WAS.

Pendências comigo: tudo que você me perguntar ou pedir e eu não responder vai para dossies/PENDENTES-ALBERTO.md, por prioridade. Repita as perguntas abertas no fim das respostas (os lembretes saem às 9h, 14h e 19h).

Perguntas abertas comigo (21/12 02h01; confira o PENDENTES-ALBERTO.md, que manda): B20 fazer no Designer a troca da capa (Image → Code Embed; passo a passo em backup-webflow/capa-v2-2026-12-21/PASSO-A-PASSO-DESIGNER.md, print antes de apagar, sem Publish); B3 aprovar ou recusar as propostas do Radar; C18 tirar o script wasreportagenshome da home (a faixa dele fica escondida atrás do rodízio das capas) ou deixar. A foto de Oleg e Sophie Bely já foi pedida ao Igor; aguarde.

Fila: primeiro as coisas mais fáceis e rápidas, depois as grandes e complexas. A grande reportagem do Heinz Stücke fica para DEPOIS das outras tarefas (pedido meu de 21/12 00h22).
Rápidas:
(1) Se já passou das 8h40 de 21/12: conferir a 1ª rodada do Plantão das 8h40 (tarefa trig_01DfziCKBnMNU37YakTSShhn): rodou? pediu aprovação? quantas notas? E se a nota automática de História do dia continua lá. Se ainda não passou, deixe para depois das grandes.
(2) Se eu avisar que fiz a troca da capa no Designer: conferir meu print, publicar só o espelho, tirar o script wascapamapaw da home e conferir a capa nas 4 línguas e nos 2 temas.
Grandes e complexas:
(3) Europa: Bielorrússia em modo alerta (modelo e48.py; avisos já levantados no relatório 0201), depois Bósnia e Herzegovina, Bulgária etc., um destino de cada vez (dicas 168/177). Conferir no espelho também Andorra e Bélgica (gravados sem conferência).
(4) Depois, o resto da FILA-TRABALHO.md (Neste dia, exploradores dos Polos, Laços de aventura, Destaque do dia na home etc.).
(5) Por último: grande reportagem do Heinz Stücke (ferramentas/reportagens/heinz-stucke-PROMPT.md).
Sem prioridade: guia completo do Carnê ATA, com link nos dois sentidos com o bloco #equipamento da Burocracia; widget no celular para aprovar o Plantão.

REGRA PERMANENTE: ao terminar as tarefas do chat, gere sozinho, sem esperar pedido, primeiro o relatório do que ainda falta fazer, depois o dossiê novo e o prompt do chat seguinte. Mostre na tela o relatório e o prompt inteiro, e inclua esta mesma regra no prompt gerado. Nunca pare uma tarefa pela metade por causa do chat cheio: termine a que está em andamento e avise.
