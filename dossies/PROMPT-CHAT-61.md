Chat "WAS Inicial 61". Clone o repo GitHub Alberto-Andrich/was-mapa-dados (add_repo com access "push" e register_repo_root antes de qualquer push). Leia, nesta ordem: dossies/PEDIDO-PLANTAO-WAS-2026-12-20.md, dossies/DOSSIE-2026-12-20-2006.md (e as regras, ids e dicas dos dossiês 1620 e 1935, que continuam valendo), dossies/RELATORIO-PENDENCIAS-2026-12-20-2006.md e dossies/PENDENTES-ALBERTO.md. Veja se há dossiê mais novo (ls dossies | grep DOSSIE | sort | tail -3).

Regras: tudo só no espelho; publique SÓ com publish_site, customDomains [] e publishToWebflowSubdomain true; NUNCA publish_collection_items; confira em was-mirror.webflow.io e me avise quando publicar e estiver no ar. Nunca me deixe clicar no botão azul Publish. Domínio oficial só quando eu mandar. Nada novo no CDN do Webflow: fotos, dados e scripts novos vão para o Worker (nunca use campo de imagem do CMS para foto nova; script registrado = register_hosted_script do Worker). Junte as mudanças em poucos pushes e nunca edite um .js já publicado ou já servido pelo Worker: faça versão nova. Mudanças em massa e corpos longos no CMS: workflow CMS gravar (ferramentas/cms/gravar.py, dispare com gh api .../dispatches), com teste e backup. Para criar destinos, fluxo da dica 168; nunca crie língua por POST com id. Quando eu tiver de fazer algo no Webflow, passo a passo detalhado, print antes de apagar e código pronto. Trabalhe sem parar e sem me perguntar nada; dúvidas vão para o fim da fila. Uma coisa de cada vez. Confira tudo nos temas claro e escuro pelo botão de tema (esperar ~2,5 s). Rode TZ=America/Sao_Paulo date antes de escrever horas. Pedidos [REENQUADRAR v1] que eu colar: ferramentas/reenquadrar/regra.py, LOG e aviso.

Pendências comigo: tudo que você me perguntar ou pedir e eu não responder vai para dossies/PENDENTES-ALBERTO.md, por prioridade; repita as perguntas abertas no fim das respostas (os lembretes agendados saem às 9h, 14h e 19h).

PRIORIDADE Nº 1: com o prompt abaixo (na íntegra), faça a página "Notícias de agora / Plantão WAS" com essas notícias. NÃO coloque a página no menu ainda. Me dê o link direto da página no espelho para eu avaliar. A página precisa ter o padrão do portal; use toda a sua capacidade de design e de organização visual para que ela proporcione uma experiência fantástica ao usuário.

--- PROMPT DO ALBERTO (na íntegra) ---
Você é o arquiteto web, editor-chefe digital e especialista em Webflow CMS e automação da World Adventure Society (WAS) — portal multilíngue (Português, Espanhol, Inglês e Francês) hospedado no Webflow.

Preciso criar uma seção de "NOTÍCIAS DE AGORA / PLANTÃO WAS" (notas rápidas e diárias) focada EXCLUSIVAMENTE em:
- Exploração, descobertas e ciência de campo (Terra, cavernas, arqueologia, biologia, conservação).
- Oceanos, expedições marinhas e mergulho (técnico, livre e recreativo).
- Espaço e observação da Terra por satélite.
- Esportes de aventura (montanhismo, escalada, travessias, expedições extremas, off-road).

REGRAS EDITORIAIS E LEGAIS OBRIGATÓRIAS:
1. PROIBIDO reproduzir textos na íntegra de veículos comerciais sem licença aberta. Para fontes comerciais/agregadores, gere sempre um resumo jornalístico curto original (máx. 120 palavras, 2 parágrafos) + link claro "Fonte original". Para fontes em Domínio Público (NASA/NOAA) ou Creative Commons (Mongabay/The Conversation), sempre inclua o crédito e a licença correta.
2. TODO conteúdo deve ser produzido e publicado nos 4 idiomas do portal: Português (PT), Espanhol (ES), Inglês (EN) e Francês (FR).
3. Evite temas fora do escopo (política partidária, finanças, fofoca, tecnologia de consumo sem relação com exploração).
4. Inclua um selo de transparência editorial em cada nota: "Curadoria WAS · Fonte: [Nome da Fonte]".

FONTES RSS OFICIAIS A INTEGRAR:
- Ciência & Natureza:
  * ScienceDaily Science: https://www.sciencedaily.com/rss/top/science.xml
  * ScienceDaily Environment: https://www.sciencedaily.com/rss/top/environment.xml
  * The Conversation (Environment): https://theconversation.com/au/environment/articles.atom
  * Mongabay Global / Brasil: https://news.mongabay.com/feed/ e https://brasil.mongabay.com/feed/
- Oceanos & Mergulho:
  * InDEPTH Magazine: https://indepthmag.com/feed/
  * DeeperBlue: https://www.deeperblue.com/feed/
  * DIVE Magazine: https://divemagazine.com/feed/
  * Scuba Diving Mag: https://www.scubadiving.com/rss.xml
- Espaço & Terra:
  * NASA News Releases: https://www.nasa.gov/news-release/feed/
  * NASA Science: https://science.nasa.gov/feed/
  * NASA Image of the Day: https://www.nasa.gov/feeds/iotd-feed/
  * NASA APOD: https://science.nasa.gov/feed/apod-basic/
  * ESA Observing the Earth: https://www.esa.int/rss/earth-observation-programmes.rss
- Aventura & Esportes Extremos:
  * ExplorersWeb: https://explorersweb.com/feed/
  * Gripped: https://gripped.com/feed/
  * GearJunkie Climbing: https://gearjunkie.com/climbing/feed/

SUAS ENTREGAS NESTE PROJETO:
1. **Esquema do Webflow CMS (Collection "Notícias / Wire"):** liste todos os campos necessários (Nome, Slug, Data/Hora, Categoria [Terra, Oceanos, Espaço, Aventura], Fonte, URL Original, Licença, Resumo em PT/ES/EN/FR, Status de Revisão, Imagem CC/Domínio Público + Crédito).
2. **Layout da Página e Componentes Webflow:** desenhe a estrutura visual de um feed cronológico estilo "Plantão / Wire" (limpo, rápido, mobile-first, com filtros por categoria e idioma), incluindo código CSS/HTML embed leve se necessário para o visual de timeline e selo de fonte.
3. **Fluxo de Automação (Make.com ou n8n):** entregue o passo a passo técnico de um cenário que lê os feeds RSS acima, filtra apenas notícias relevantes para exploração/ciência/aventura, resume e traduz via IA nos 4 idiomas e cria um **Rascunho (Draft)** no Webflow CMS para revisão humana rápida antes da publicação.
4. **System Prompt da IA de Triagem:** escreva o prompt exato que será colocado no nó de IA da automação para garantir tom de jornalismo de expedição, precisão factual e zero alucinação.

Comece entregando o esquema completo da Collection do Webflow CMS e a estrutura visual da página.
--- FIM DO PROMPT DO ALBERTO ---

Depois: (2) capa nova da home com o Mapa da aventura achatado nos polos (relatório A1: conferir a troca no espelho, fazer a versão 2 com os símbolos das camadas, mostrar antes de pedir a troca no Designer); (3) Reenquadrar 1.0.11 com alças tipo Lightroom; (4) revisão das categorias dos exploradores no CMS e regerar v1/exploradores/cat; (5) Europa (Bielorrússia em modo alerta, Bósnia etc.).

REGRA PERMANENTE: ao terminar as tarefas do chat, gere sozinho, sem esperar pedido, primeiro o relatório do que ainda falta fazer, depois o dossiê novo e o prompt do chat seguinte; mostre na tela o relatório e o prompt inteiro, e inclua esta mesma regra no prompt gerado. Nunca pare uma tarefa pela metade por causa do chat cheio: termine a que está em andamento e avise.
