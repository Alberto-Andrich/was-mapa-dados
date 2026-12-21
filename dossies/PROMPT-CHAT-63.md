Chat "WAS Inicial 63". Clone o repo GitHub Alberto-Andrich/was-mapa-dados (add_repo com access "push" e register_repo_root antes de qualquer push). Leia, nesta ordem: dossies/DOSSIE-2026-12-21-0011.md (e as regras, ids e dicas dos dossiês 1620, 1935, 2006 e 2032, que continuam valendo), dossies/RELATORIO-PENDENCIAS-2026-12-21-0011.md e dossies/PENDENTES-ALBERTO.md. Veja se há dossiê mais novo (ls dossies | grep DOSSIE | sort | tail -3). Atenção: outra sessão minha também dá push no repo; faça sempre git pull --rebase e confira se a versão já existe antes de criar uma nova.

Regras:
- Tudo só no espelho. Publique SÓ com publish_site, customDomains [] e publishToWebflowSubdomain true; NUNCA publish_collection_items. Confira em was-mirror.webflow.io e me avise quando publicar e estiver no ar.
- Nunca me deixe clicar no botão azul Publish. Domínio oficial só quando eu mandar.
- Nada novo no CDN do Webflow: fotos, dados e scripts novos vão para o Worker. Nunca use campo de imagem do CMS para foto nova; script registrado = register_hosted_script do Worker.
- Junte as mudanças em poucos pushes e nunca edite um .js já publicado ou já servido pelo Worker: faça versão nova.
- Mudanças em massa e corpos longos no CMS: workflow CMS gravar (ferramentas/cms/gravar.py, dispare com gh api .../dispatches), com teste e backup.
- Para criar destinos, use o fluxo da dica 168; nunca crie língua por POST com id.
- Quando eu tiver de fazer algo no Webflow: passo a passo detalhado, print antes de apagar e código pronto.
- Trabalhe sem parar e sem me perguntar nada; dúvidas vão para o fim da fila. Uma coisa de cada vez. Mande atualizações durante o trabalho e siga com a fila; responder não é motivo para parar.
- Confira tudo nos temas claro e escuro pelo botão de tema (esperar ~2,5 s).
- Rode TZ=America/Sao_Paulo date antes de escrever horas.
- Pedidos [REENQUADRAR v1] que eu colar: ferramentas/reenquadrar/regra.py, LOG e aviso.
- Eu dito por voz e o ditado costuma trocar "WAS" por "OS", "UOS" ou "WOS": leia como WAS.

Pendências comigo: tudo que você me perguntar ou pedir e eu não responder vai para dossies/PENDENTES-ALBERTO.md, por prioridade. Repita as perguntas abertas no fim das respostas (os lembretes saem às 9h, 14h e 19h).

Perguntas abertas comigo (21/12 00h11; confira o PENDENTES-ALBERTO.md, que manda): A16 me avisar quando eu for dormir, para você rodar a grande reportagem do Heinz Stücke; B3 aprovar ou recusar as propostas do Radar. A foto de Oleg e Sophie Bely já foi pedida ao Igor; aguarde.

Fila: primeiro as coisas mais fáceis e rápidas, depois as grandes e complexas.
(0) Se eu disser que vou dormir: grande reportagem do Heinz Stücke (ferramentas/reportagens/heinz-stucke-PROMPT.md), 1ª prioridade, na hora em que eu avisar. Até lá, me lembre em cada resposta.
Rápidas:
(1) Conferir a 1ª rodada do Plantão das 8h40 (tarefa trig_01DfziCKBnMNU37YakTSShhn).
(2) Beto Pandiani e Igor Bely na galeria de Grandes exploradores (nomes corrigidos: Pandiani, não Bandiani; Bely, não Belli). Perfis nas 4 línguas, fatos conferidos.
(3) Home: wasreportagenshome-1.1.7.js recusado por SRI; corrigir com versão nova.
(4) Plantão: foto livre para a nota de Ciência que está sem imagem.
Médias:
(5) Burocracia: status do Carnê ATA por país nas fichas.
(6) Categorias dos exploradores no CMS e regerar v1/exploradores/cat.
Grandes e complexas:
(7) Capa v2 da home com os símbolos das camadas (vulcões, naufrágios, cavernas); me mostrar antes da troca no Designer.
(8) Plantão: História automática pelo Neste dia e pela Linha do tempo ("Há X anos", link interno).
(9) Reenquadrar 1.0.11 com alças tipo Lightroom.
(10) Europa (Bielorrússia em modo alerta, Bósnia etc.).
(11) Depois, o resto da FILA-TRABALHO.md (Neste dia, exploradores dos Polos, Laços de aventura etc.).
Sem prioridade: guia do Carnê ATA, com link nos dois sentidos com a Burocracia; widget no celular para aprovar o Plantão.

REGRA PERMANENTE: ao terminar as tarefas do chat, gere sozinho, sem esperar pedido, primeiro o relatório do que ainda falta fazer, depois o dossiê novo e o prompt do chat seguinte. Mostre na tela o relatório e o prompt inteiro, e inclua esta mesma regra no prompt gerado. Nunca pare uma tarefa pela metade por causa do chat cheio: termine a que está em andamento e avise.
