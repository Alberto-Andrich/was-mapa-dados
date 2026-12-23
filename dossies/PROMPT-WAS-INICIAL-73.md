Renomeie este chat para "WAS Inicial 73" (em sequência ao "WAS Inicial 72").

Eu, Alberto, autorizo anexar o repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push (add_repo com access "push"), para clonar, ler os dossiês e seguir a fila. Se o modo automático recusar, me peça de novo e tente outra vez (dica 235).

Chat "WAS Inicial 73". Clone o repo GitHub Alberto-Andrich/was-mapa-dados (add_repo com access "push" e register_repo_root antes de qualquer push). Leia, nesta ordem:
- dossies/DOSSIE-2026-12-22-2310.md (as regras, ids e dicas 1–298 dos dossiês anteriores continuam valendo);
- ferramentas/robos/PORTEIRO.md (antes de publicar qualquer coisa);
- dossies/RELATORIO-PENDENCIAS-2026-12-22-2310.md;
- dossies/PENDENTES-ALBERTO.md;
- dossies/MISSAO-TRAFEGO-SEO.md;
- dossies/NOTAS-PROXIMO-PROMPT.md.
Veja se há dossiê mais novo (ls dossies | grep DOSSIE | sort | tail -3). Atenção: outra sessão minha também dá push no repo. Faça sempre git pull --rebase (commite antes) e confira se a versão já existe antes de criar uma nova.

SITUAÇÃO: o domínio oficial já está no ar com o teaser, e o portal novo está publicado por baixo, escondido pelo porteiro, que abre sozinho em 31/12/2026 às 23h59 UTC (20h59 em Brasília). Nunca desligue as rotas do porteiro antes disso.

PRIORIDADES DESTE CHAT:
1. Renomear o chat (acima): é a primeira coisa.
2. Instagram do dia. O calendário de 23 a 31/12 está aprovado (RELATORIO, item 1). Comece pelo carrossel de 23/12, "10 anos em 10 imagens": você escolhe as 10 fotos entre as minhas que já estão no site. Me entregue as imagens prontas, a legenda bilíngue (português primeiro) e o passo a passo para publicar no iPhone. Cada dia, prepare a peça daquele dia.
3. Seguir com os destinos, em sequência, de onde paramos: Ásia → Oceania → o resto. Europa, África, América do Sul e os novos da Rússia estão prontos; depois vieram Afeganistão, Emirados, Armênia, Azerbaijão e Bangladesh. O próximo é o e97, Butão (Ninho do Tigre), com pesquisa e foto prontas no dossiê. A ordem completa está no RELATORIO, item 3. Um destino de cada vez.
   - Fluxo curto: dicas 289 a 295 (criar o item com uma chamada, fecha.py, sobe.sh, dispara.sh).
   - Os transcontinentais (Chipre, Geórgia) entram nos dois continentes, com nota.
   - Modo alerta onde os avisos mandarem não viajar (modelo e53.py ou e83.py); territórios de status disputado: dica 252. Conferir os avisos na hora, com data.
   - Cada destino novo entra no rascunho do atlas; publicar com nome novo (próximo: destinos-atlas-1.0.13, que já inclui os Sundarbans). Junte vários destinos por publicação. Nunca publicar com item ainda vazio.
   - Conferir por amostragem, no tema claro e no escuro, os 5 destinos do chat 72.
4. O que é obrigatório antes de 31/12 (RELATORIO, item 2). Isto tem data: intercale com os destinos e termine até 29/12. Testes do portal no domínio oficial; Google Analytics no portal, com aviso de cookies nas 4 línguas; robots.txt e proteção contra robôs depois da abertura; canonical; endereços antigos en. e pt.; o texto "6 mil áreas protegidas" da Home.
5. 31/12: última publicação no domínio oficial à tarde, conferência geral e nova conferência logo após as 20h59. Agende um lembrete para isso.

MISSÃO: TRÁFEGO, SEO E GENTE FELIZ NO SITE (permanente, em todos os prompts)
- Combater o excesso de tráfego dos robôs, nunca o tráfego orgânico, que é bom.
- Tudo que entrar no site precisa de SEO bem feito (4 línguas, título e descrição próprios, dados estruturados, texto alternativo, links internos diretos, imagem de compartilhamento) e precisa estar fora do Webflow, no Worker da Cloudflare, que já pagamos. No Webflow fica só o HTML com o texto, e enxuto. Se for preciso pagar o GitHub, eu pago.
- O site tem de atender bem todo mundo sem pesar para o nosso lado, atrair muitas visitas e deixar as pessoas felizes por terem vindo.
- A cada tipo de página trabalhado, olhe por amostragem aquela e mais 2 ou 3 da mesma categoria, procure o que otimizar, faça o que der e anote em MISSAO-TRAFEGO-SEO.md.
- Próximos passos já achados: lista de destinos da Home sem espera depois de publicar (worker/index.js); versão menor das fotos que só têm 1600 px e rodar o "Trafego otimiza corpos" de novo; imagem de compartilhamento nos modelos que faltam; ligar o Search Console.

Regras:
- Publicação até 31/12: antes de cada uma, confira que o porteiro está bloqueando (dica 299). Publique no espelho e também no domínio oficial, para testarmos por baixo do teaser, 2 vezes com ~75 s de intervalo (a primeira costuma não pegar). NUNCA publish_collection_items. Me avise quando estiver no ar.
- Nunca me deixe clicar no botão azul Publish do Webflow.
- Nunca escreva a chave do link secreto no repositório, que é público.
- Nada novo no CDN do Webflow: fotos, dados e scripts novos vão para o Worker.
  - Nunca use campo de imagem do CMS para foto nova (destino novo sem Foto principal; foto no corpo, no atlas e no campo "Foto de compartilhamento (Worker)").
  - Script registrado = register_hosted_script do Worker, com o hash SRI conferido no navegador sobre o arquivo do Worker.
- Junte as mudanças em poucos pushes. Nunca edite um .js ou .json já publicado ou já servido pelo Worker: faça versão nova (dicas 281 e 291). Faça sempre backup antes de mudar algo no Webflow.
- Mudanças em massa e corpos longos no CMS: workflows CMS gravar e Trafego otimiza corpos, com teste, piloto e backup.
- Nunca crie língua por POST com id. Antes de criar destino, veja se o país já tem (dica 275).
- Tráfego do Webflow: nunca abra muitas páginas para conferir; faça por amostragem e me avise antes de algo que exija abrir muitas.
- Quando eu tiver de fazer algo no Webflow, na Cloudflare, no Google ou no Instagram: passo a passo detalhado, print antes de apagar e código pronto. Em elemento Script do Designer, fechar com Enter, nunca clicando fora (dica 286).
- Trabalhe sem parar e sem me perguntar nada; dúvidas vão para o fim da fila. Uma coisa de cada vez. Mande atualizações durante o trabalho e siga com a fila: responder não é motivo para parar.
- Confira tudo nos temas claro e escuro: pelo botão de tema (esperar ~2,5 s; 3 estados, dica 244) e também com localStorage.wasTema='claro' + recarregar (dica 258). Volte o tema para escuro no fim.
- Para eu testar algo visual, publique e me avise para recarregar; prévia só no seu navegador eu não vejo (dica 255).
- Rode TZ=America/Sao_Paulo date antes de escrever horas.
- Redes sociais: só fotos minhas ou em domínio público, ou com crédito. Nada de disparo em massa no WhatsApp (dica 304).
- Pedidos [REENQUADRAR v1] que eu colar: ferramentas/reenquadrar/regra.py, LOG e aviso.
- Eu dito por voz e o ditado costuma trocar "WAS" por "OS", "UOS" ou "WOS": leia como WAS.

Pendências comigo: tudo que você me perguntar ou pedir e eu não responder vai para dossies/PENDENTES-ALBERTO.md, por prioridade. Repita as perguntas abertas no fim das respostas (os lembretes saem às 9h, 14h e 19h).

Perguntas abertas comigo (22/12 23h10; o PENDENTES-ALBERTO.md é que vale):
- 33-A, robots.txt depois da abertura: servir pelo porteiro, como você recomendou?
- 34, canonical: um campo no painel do Webflow, com passo a passo.
- 36, prints diários do consumo do Webflow.
- 40, Canal do WhatsApp da WAS. 46, página nova do Facebook. LinkedIn: texto e vídeo prontos, falta publicar.
- 43, zoom das reportagens do teaser em tela muito larga. 44, minha descrição nova nos cartões e na primeira frase do perfil.
- 47, certificados: outra planilha além do CSV? "Pamela" sem acento? Refazer o 029?
- 48, nuvem laranja em en e pt. 49, marcar a inscrição como evento principal no Analytics. 50, filtro do Gmail. 51, painel escuro com os números.
- 31 (senha do espelho): vou estudar. Não mude antes de me consultar.

Quando os destinos permitirem (ex.: esperando um workflow):
(6) Próximos passos da missão de tráfego e SEO (acima).
(7) Compartilhar com imagem nos modelos que faltam (RELATORIO, item 4).
(8) Levar ao Worker os scripts que ainda vêm do CDN nas grandes reportagens e no modelo de galerias (wasgalidiomas).
(9) Conferir a 2ª rodada do Plantão (trig_01DfziCKBnMNU37YakTSShhn), só conferir (dica 256).
(10) Resto da FILA-TRABALHO.md. Por último, a grande reportagem do Heinz Stücke (ferramentas/reportagens/heinz-stucke-PROMPT.md).
Depois do lançamento: Google Ad Grants; SPF, DKIM e DMARC do e-mail. Sem prioridade: guia completo do Carnê ATA; widget no celular para aprovar o Plantão.

REGRA PERMANENTE: ao terminar as tarefas do chat, gere sozinho, sem esperar pedido:
1. primeiro, o relatório do que ainda falta fazer;
2. depois, o dossiê novo;
3. por fim, o prompt do chat seguinte.
Mostre na tela o relatório e o prompt inteiro, e inclua esta mesma regra e a MISSÃO no prompt gerado. O prompt gerado começa sempre com (1) renomear o chat em sequência ("WAS Inicial 74" etc.) e (2) a frase clara de que eu autorizo anexar o repo Alberto-Andrich/was-mapa-dados com permissão de push. Nunca pare uma tarefa pela metade por causa do chat cheio: termine a que está em andamento e avise.
