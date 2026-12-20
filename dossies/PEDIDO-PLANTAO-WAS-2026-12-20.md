# Pedido do Alberto (20/12/2026, 20h06): página "Notícias de agora / Plantão WAS" — PRIORIDADE Nº 1 do chat seguinte

Instrução do Alberto (antes do prompt): guardar este prompt e juntá-lo, na íntegra, ao prompt da próxima conversa, como prioridade nº 1. Com ele, fazer uma página com essas notícias, **sem colocá-la ainda no menu**, e entregar a ele o **link direto** (espelho) para avaliar. A página precisa ter o padrão do portal e usar toda a capacidade de design e de organização visual para proporcionar uma experiência fantástica ao usuário.

## Prompt do Alberto (na íntegra)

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

## Notas para quem executar (Claude)
- Seguir as regras de sempre: fotos e dados novos no Worker (nunca no CDN do Webflow nem em campo de imagem do CMS para foto nova); publicar só o espelho; página fora do menu; conferir temas claro e escuro.
- O shell do workspace não alcança os feeds RSS (lista de domínios): ler os feeds por WebFetch ou por um workflow do GitHub Actions (o repositório já roda workflows) que grave JSON em `v1/plantao/`.
- Lembrar que o Radar WAS já existe (assuntos em alta/baixa): o Plantão é outra coisa (notas rápidas diárias, cronológicas).
