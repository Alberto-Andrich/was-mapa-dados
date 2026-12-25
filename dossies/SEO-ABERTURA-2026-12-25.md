# SEO para a abertura de 31/12/2026, 23h59 UTC (20h59 em Brasília)
Feito em 25/12/2026. Nada foi aplicado: este arquivo só propõe.

## Resumo
A base está boa: cada página tem endereço próprio nas 4 línguas, título próprio e canonical. Não achei nada que impeça a abertura. O que mais ajuda antes do dia 31:
1. Ligar o Search Console (o dono, no computador).
2. Uma troca pequena em `worker/porteiro.js`: 52 endereços do site antigo que cairiam em erro, imagem de compartilhamento padrão, mapa do site limpo e a ferramenta de teste do Google.
3. Conferir no Webflow e pelo link secreto o que não dá para ver daqui: hreflang.

## O que foi e o que não foi conferido
**Conferido:** o índice da busca inteiro (1.955 páginas, 7.811 leituras nas 4 línguas, gerado em 25/12, 23h07 UTC); `worker/porteiro.js` e `worker/robots.js`, com a data da abertura simulada; os 637 endereços do mapa do site antigo contra as páginas de hoje e as 829 regras de redirecionamento da leva 5; o menu 3.59; no domínio oficial, o robots.txt e o mapa do site de hoje (4 endereços) e o desvio de en. e pt.

**NÃO conferido:** nenhuma página do espelho. As 2 tentativas foram recusadas pelo robots.txt do espelho e não contornei. Por isso continuam sem prova direta: hreflang no HTML, o mapa do site novo como o Webflow entrega, dados estruturados no ar, texto alternativo no ar e o H1 já corrigido pelo porteiro. Também não vi o painel do Webflow, da Cloudflare, do Search Console nem do Analytics.

## Raio X por tema
Os números de título e descrição contam cada língua como uma página. O índice tira o final " | WAS" dos títulos: alguns são um pouco mais longos do que a conta mostra.

| Tema | Resultado |
|---|---|
| Título faltando | Nenhum nas 7.811 leituras. Faltam ler as versões en, es e fr de 3 histórias que voltaram hoje (9 leituras) |
| Título repetido | 2 pares por língua: o livro A Queda do Céu (2 fichas) e Marco Brotto (2 fichas da equipe) |
| Título longo | 1.616 acima de 60 letras; 764 acima de 70. Piores: Histórico de atividades (118 de 124 acima de 70), livros (313), destinos (275) |
| Descrição faltando | 672: 158 fichas da equipe e 10 de parceiros, nas 4 línguas. Outras 18 páginas (9 histórias, 9 do Histórico) não têm descrição de verdade; o índice usou o 1º parágrafo |
| Descrição repetida | Nenhuma igual. As 43 páginas de países usam a mesma frase e só trocam o nome |
| Descrição longa | 2.519 acima de 160 letras; 252 acima de 320 (120 de galerias, 97 de livros, 31 de autores, 4 de histórias). O Google corta; não é erro |
| Descrição na língua errada | 3: uma página do Histórico (primeira base, Socorro) em en, es e fr |
| H1 | 257 páginas sem H1 no HTML do espelho: equipe 159, países 43, galerias 30, autores 18, expedições 2, outras 5. O porteiro resolve autores e 3 das outras. Seguem sem H1 cerca de 236: equipe, países, galerias, O Salto (2) e mais 2 |
| Canonical | O porteiro põe em toda página, no endereço com www e na língua certa, sem os parâmetros. Se o Webflow já trouxer um, vale o do Webflow |
| hreflang | O porteiro NÃO põe. Depende do Webflow, que pode pôr na página e no mapa do site. Conferir (item A2) |
| robots.txt da abertura | Certo: Google, Bing e buscas livres; busca interna e endereços com "?" fechados; 22 robôs de cópia e de SEO fechados; aponta o mapa do site |
| Dados estruturados | Os geradores escrevem Article e TouristAttraction nos destinos, Article e Person nos exploradores, Article nas séries; o site tem Organization e WebSite. Livros, galerias, filmes e autores: não achei no repositório |
| Imagem de compartilhamento | 254 páginas sem foto nenhuma e 127 em que o índice não achou a etiqueta. Dessas 127, 75 são destinos e podem ser alarme falso: o índice lê a etiqueta vazia do Webflow antes da nossa |
| Texto alternativo | O porteiro corrige pelo Worker (`worker/alts.js`, `worker/alts-destinos.js`). Os 273 destinos sem alt no CMS têm texto pronto nas 4 línguas. Não vi no ar |
| Links internos com desvio | Pelo menos 18 links do menu 3.59 usam o endereço antigo em português e passam por um 301 |
| Páginas fracas | 158 fichas da equipe só com o nome; 43 países com uma frase padrão; 10 parceiros sem descrição |
| Quase iguais | A Queda do Céu (2), Marco Brotto (2), Sérgio Franco (2), Beto Pandiani e Igor Bely (cada um em Aventureiros e em Exploradores) |

**Mapa do site novo:** cerca de 7.820 endereços esperados (1.955 x 4), em 4 línguas. É estimativa pelo índice. Podem vir a mais 296 endereços de departamentos e especialidades da equipe, que o índice marca como fora do Google, e páginas de sistema (o mapa antigo listava /checkout). O porteiro já tira temas, apoio, textos gerais, Huni Kuin, roteiros e as 3 histórias retidas.

## O que pode dar errado na virada
| Risco | O que acontece | Cuidado |
|---|---|---|
| O Google mostra o teaser por alguns dias | Normal: ele troca quando relê as 4 entradas | Pedir a indexação de /, /en, /es e /fr logo após a abertura |
| Aviso "noindex" escondido | O espelho manda os buscadores não indexarem. Se o mesmo aviso vier no domínio oficial, só aparece DEPOIS da abertura, porque o link secreto põe o aviso dele por cima | Às 21h05, conferir que a resposta das páginas não traz `x-robots-tag` nem `noindex`. É a conferência mais importante da noite |
| hreflang com o endereço do espelho | O Webflow deixa escolher o endereço de base. Se for o do espelho, as línguas não se ligam | Item A2 |
| Endereços antigos | Dos 637: 489 têm a mesma página, 13 chegam por um desvio, 42 são tratados pelo porteiro, 93 não têm página nem regra. Desses 93, 3 (histórias retidas) já são desviados; sobram 90 | Item A1 resolve 52. Os outros 38 (loja de teste, planos, elementos, blog, estilos) podem dar "não encontrada": é o certo para o que acabou |
| en. e pt. | Visto hoje: os dois levam ao domínio oficial. As páginas de dentro só chegam ao lugar certo depois da abertura | Testar 2 endereços internos às 21h10. Não apagar esses registros do DNS |
| Entrada sem escolha de língua | Hoje, no teaser, / escolhe a língua pelo país. Depois da abertura o porteiro não faz isso: quem digita o endereço vê português, em qualquer país | Decisão do Alberto. Não copiar a regra do teaser às pressas: quem clicasse em "PT" fora do Brasil voltaria para o inglês, porque o menu 3.59 não grava a escolha |
| 29 textos gerais desviados para a entrada | O Google pode tratar desvio para a página inicial como página que não existe | Aceitável por pouco tempo. Decidir em janeiro |
| Temas antigos (90) | Vão para a busca, que o robots.txt fecha: aparecem como "bloqueada" no Search Console | Esperado. Não é defeito |
| Filtro dos guias ("firme") | Esconderia 503 guias em 4 línguas, 2.012 endereços: cerca de 1 em cada 4 do site | Abrir com `GUIAS = 'desligado'`, como está |

---
# 1. Consertos por ordem de impacto

## A. Antes de 31/12, sem mexer no Designer
**A0. Ligar o Search Console** (o dono, 15 minutos). Passo a passo na parte 3. Fazer já: a coleta de dados começa quando a propriedade é criada.

**A1. `worker/porteiro.js`: quatro trocas.** Testadas numa cópia em /tmp, com o miniflare (motor do Worker):
- as mudanças fazem o esperado em 17 endereços de prova;
- `teste_antes_depois.mjs`: 25.440 respostas iguais e 0 diferenças nas páginas que existem (esse teste não vê o HTML);
- `copia_teste.mjs`: 14 de 14;
- `h1_teste.mjs`: 97 certos e 5 falhas. **O arquivo atual, sem as trocas, dá o mesmo resultado (97 e 5)**: a falha já existia (o teste espera que /library e /es/about/activity-history não mudem). Ver isso antes de subir.

*Troca 1, endereços antigos (52 deixam de dar erro).* Logo antes de `const caminho = u =>`:
```js
const VELHOS = [
  [/^\/(?:videos|galerias-de-videos|waslives|canal-was)(?:\/|$)/, '/content/film-library'],
  [/^\/(?:conteudo|content)\/(?:canal-was|was-channel)$/, '/content/film-library'],
  [/^\/(?:conteudo|content)\/(?:autores|authors)$/, '/world/one-photo-one-story'],
  [/^\/aventureiros-e-exploradores\/marlon-macarini$/, '/autores/marlon-macarini'],
  [/^\/aventureiros-e-exploradores\/(?:bruno-vargas|sabrina-marmirolli-paschoal|thiago-salles|tiago-santa-ritta|vicente-albanez)$/, '/world/explorers-and-adventurers'],
  [/^\/galerias\/(?:al-andrich-a-beleza-oculta-da-natureza|al-andrich-santorini)$/, '/content/photo-galleries'],
];
const semVelhos = p => { const m = p.match(/^(\/(?:en|es|fr))?(\/.*?)\/*$/); if (!m) return null; const v = VELHOS.find(x => x[0].test(m[2])); return v ? vai((m[1] || '') + v[1], 302, { 'cache-control': 'public, max-age=3600' }) : null; };
```
E pôr `|| semVelhos(p)` depois de `semVazia(p)` nas 2 linhas de `porteiro` que o usam (a da abertura e a do link secreto). É 302 de propósito: não está decidido se os 6 aventureiros voltam. O que for definitivo vira 301 em janeiro. Antes de subir, abrir pelo link secreto /videos/7k e /waslives/observando-baleias-parte-1: se a página existir, tirar da lista.

*Troca 2, imagem de compartilhamento padrão.* Página sem foto passa a mostrar a capa do mapa no WhatsApp e no Facebook. Na função `completa`:
- `let tem = false;` vira `let tem = false, foto = false;`
- `.on('meta[property="og:image"]', VAZIO)` vira `.on('meta[property="og:image"]', { element(e) { if ((e.getAttribute('content') || '').trim()) foto = true; else e.remove(); } })`
- antes de `f.before('<script defer src="' + MEDICAO`, pôr: `if (!foto) f.before('<meta property="og:image" content="https://was-mapa-dados.albertoandrich.workers.dev/v1/home/mapa-capa-v2-og-1200.jpg">', { html: true });`

*Troca 3, mapa do site sem páginas que não deviam estar.* Antes de `const caminho = u =>`:
```js
const SEM_MAPA = /^(?:\/(?:en|es|fr))?\/(?:departamentos|especialidades-do-staff|site-styles|product|checkout|order-confirmation|paypal-checkout|search|reframe|photo-sheet-internal|places-data|401|404)(?:\/|$)/;
```
E em `limpaSitemap`, `return VAZIA.test(p) ||` vira `return SEM_MAPA.test(p) || VAZIA.test(p) ||`. Se o Alberto disser sim à pergunta 16 (fichas da equipe), acrescentar `staff` na lista tira as fichas do mapa do site; para esconder do Google é preciso também o aviso noindex.

*Troca 4, teste do Google.* Na linha `const ROBO = /bot\b|...`, começar com `Google-InspectionTool|GoogleOther|ChatGPT-User|`. Hoje a ferramenta de inspeção do Search Console, vinda dos Estados Unidos, seria mandada de / para /en durante o teaser. O Googlebot de verdade não é afetado.

Subir num envio só, até 29/12, e olhar pelo link secreto 1 destino, 1 autor, 1 ficha da equipe e /videos/7k. Desfazer: voltar o arquivo anterior.

**A2. Conferir o hreflang** (quem tem acesso ao Webflow e ao link secreto; sem mudar arquivo).
1. Webflow, painel Localize, aba SEO: ver se a geração automática de hreflang está ligada e se o endereço de base é `https://www.worldadventuresociety.org`, nunca o espelho.
2. Pelo link secreto, no código de /en/destinations/ephesus, procurar `hreflang`: devem aparecer pt, en, es e fr com o domínio oficial.
3. Pelo link secreto, abrir /sitemap.xml: antes da abertura ele vem do Webflow sem a limpeza do porteiro. Contar os endereços e ver o domínio.
Se faltar na página mas houver no mapa do site, basta. Se faltar nos dois, avisar: o porteiro pode pôr.

**A3. Reler as 3 histórias que voltaram** (De Volta às Origens da Terra, Onça-pintada, Nos Trilhos da Vida). No índice, elas só têm português. Rodar o workflow `busca-indice.yml` com o campo `forcar` = `/historias` (10 páginas, pouco tráfego). Se en, es e fr continuarem vazias, elas não estão publicadas nessas línguas.

**A4. Descrições que faltam, pela fila do CMS** (`ferramentas/cms/fila/`, arquivo novo, em modo teste antes): 9 histórias e 9 itens do Histórico com frase própria de 120 a 155 letras nas 4 línguas; e a tradução da descrição da primeira base (Socorro) em en, es e fr. Os textos precisam de revisão de quem não os escreveu. Se não der tempo, fica para janeiro sem prejuízo.

**A5. Na noite do dia 31** (acrescentar em `dossies/CHECKLIST-ATE-31-12.md`, item 14):
- 21h05: `noindex` e `x-robots-tag` ausentes em /, /en, 1 destino e 1 explorador; canonical e hreflang certos.
- 21h10: /robots.txt é o novo; /sitemap.xml tem milhares de endereços, todos com www e nenhum do espelho; 2 endereços internos em en. e pt.
- 21h15 em diante: enviar o mapa do site (parte 3). Antes disso pode ainda vir o mapa do teaser, que fica guardado até 10 minutos.

## B. Janeiro
1. **Equipe (158 fichas só com o nome):** completar ou tirar do Google. Recomendo tirar até ter conteúdo (pergunta 16 já feita ao Alberto).
2. **Países (43):** escrever um parágrafo próprio e H1, ou tirar do Google até lá.
3. **Livros (506):** encurtar 313 títulos acima de 70 letras (o final "Literatura recomendada da WAS" ocupa 30) e escrever descrições próprias; juntar as 2 fichas de A Queda do Céu com desvio 301.
4. **Destinos:** 275 títulos acima de 70 letras. Começar pelos que o Search Console mostrar com muitas exibições e poucos cliques.
5. **Galerias e autores:** resumo curto no CMS (hoje a descrição de galeria tem em média 1.500 letras) e H1 nas 30 galerias.
6. **Fichas duplas:** Marco Brotto, Sérgio Franco, Beto Pandiani e Igor Bely. Escolher uma página principal para cada um. Conferir antes se os dois Sérgio Franco são a mesma pessoa.
7. **Menu e links internos** com o endereço final em inglês, junto com a saída da "ponte" do tema.
8. **Língua na entrada:** o menu grava a escolha e só então a regra por país pode valer. Outra opção é uma faixa discreta "Ver em inglês", sem desvio.
9. **Dados estruturados** que faltam (Book, Movie, ImageGallery, ProfilePage) e endereços antigos dentro dos atuais: `ferramentas/exploradores/gerar.py`, linha 86, usa /mundo-was/grandes-exploradores.
10. **301 definitivos:** decidir os 29 textos gerais e os endereços da troca 1.
11. **x-default:** a ajuda do Webflow não fala dele. O teaser tem; ver se o portal perde.

---
# 2. Acompanhamento em linguagem simples
Os limites abaixo são julgamento meu para um site novo, não regra do Google. O Analytics só conta quem aceita os cookies: compare uma semana com a outra, não use como total. O total de visitas aparece na Cloudflare.

## 1ª semana (1 a 7 de janeiro): 5 minutos por dia
| Onde | O que olhar | Sinal de alerta | O que fazer |
|---|---|---|---|
| Search Console > Sitemaps | Situação "Processado" e milhares de páginas | "Não foi possível buscar" por mais de 3 dias; só 4 páginas | Só 4: enviar de novo. Se continuar, avisar o Claude |
| Search Console > Inspeção de URL | /, /en, /es, /fr e 2 destinos | "Excluída pela tag noindex" | Avisar na hora: é o único alarme de emergência |
| Search Console > Indexação > Páginas | Só se o número começa a subir | "Erro do servidor (5xx)" em mais de 20 páginas | Print para o Claude |
| Bing > Sitemaps | Mapa recebido | Erro de leitura | Enviar de novo |
| Analytics > Tempo real | Gente entrando depois da abertura | Zero o dia inteiro | Ver se o aviso de cookies aparece no site |

Não se assuste com posições subindo e descendo, nem com "Detectada, mas não indexada no momento" em milhares de páginas. O Google lê um site grande aos poucos.

## 1º mês: uma vez por semana, segunda-feira
| Onde | O que olhar | Sinal de alerta | O que fazer |
|---|---|---|---|
| Search Console > Páginas | Indexadas crescendo toda semana | Parou 2 semanas seguidas ou caiu mais de 20% | Exportar a lista de motivos e mandar ao Claude |
| O mesmo, "Não encontrada (404)" | Endereços antigos | Endereço que existia e tinha visitas | Criar desvio para a página parecida |
| O mesmo, "Rastreada, mas não indexada" | Que tipo de página aparece | Muitas do mesmo tipo (equipe, países, livros) | Melhorar ou tirar do Google; não pedir indexação uma a uma |
| O mesmo, "Google escolheu outra canônica" | Pares de páginas | Páginas em inglês trocadas por português | Conferir hreflang e tradução |
| Search Console > Desempenho | Palavras, países, páginas | Muitas exibições e quase nenhum clique | Melhorar título e descrição dessas páginas primeiro |
| Analytics > Aquisição | De onde vêm: busca, redes, direto | Busca em zero depois de 4 semanas | Voltar ao relatório de Páginas |
| Webflow > consumo | Banda do ciclo que começa em 4/1 | Mais de 1,6 GB por dia | Ver na Cloudflare se são robôs ou visitantes. Se for gente, ótimo |

## Todo mês, depois disso
1. Cliques e exibições contra o mês anterior. Alerta: queda de mais de 30% sem explicação (feriado, estação).
2. As 20 páginas mais vistas: a informação ainda está certa? Segurança e preço primeiro.
3. As 20 com mais exibições e poucos cliques: reescrever título e descrição.
4. Erros 404 novos e avisos de segurança ou "ações manuais" (alerta máximo, no mesmo dia).
5. Principais métricas da Web no celular: alerta quando houver páginas "ruins".
6. Bing: a mesma olhada, 5 minutos.
7. Anotar no diário de tráfego (`dossies/MISSAO-TRAFEGO-SEO.md`) 4 números: indexadas, cliques, exibições, consumo do Webflow.

Mudança de título leva semanas para aparecer. Mexer num grupo de páginas por vez e esperar um mês antes de julgar.

---
# 3. Passo a passo para o dono (no computador)
**Já foi feito?** Não há registro de que tenha sido. As notas de 22/12 dizem "falta ligar o Search Console" e não há menção ao Bing Webmaster. Há uma pista: a cópia do DNS (`ferramentas/robos/zona-dns-was.txt`) tem 2 registros CNAME que terminam em `dv.googlehosted.com`, o formato que o Google usa para confirmar o dono do domínio. Podem ser do e-mail Google da WAS ou de um Search Console antigo. **Não apague esses dois.** Se o domínio já aparecer confirmado no passo 4, pule para a parte C.

## A. Google Search Console (pode ser hoje)
1. Abra https://search.google.com/search-console e entre com a mesma conta Google do Analytics da WAS.
2. Clique em **Adicionar propriedade**. Se perguntar o tipo, escolha site e depois **Domínio** (não "Prefixo do URL").
3. Escreva só `worldadventuresociety.org`, sem www e sem https. Clique em **Continuar**.
4. O Google mostra um texto que começa com `google-site-verification=`. Em tipo de registro, deixe **TXT**. Clique em **Copiar**. Não feche essa aba.
5. Em outra aba, abra https://dash.cloudflare.com, clique em `worldadventuresociety.org` e depois em **DNS > Records** (Registros).
6. Clique em **Add record** e preencha:
   - Type: **TXT**
   - Name: **@**
   - Content: cole o texto do Google
   - TTL: deixe Auto
7. Clique em **Save**. Não mexa em nenhuma outra linha.
8. Volte à aba do Google e clique em **Verificar**. Se falhar, espere uma hora e tente de novo; o Google avisa que pode levar até 2 ou 3 dias.
9. Deixe o registro no DNS para sempre: se ele sair, o acesso cai.
10. Em **Configurações > Usuários e permissões**, inclua um segundo proprietário de confiança.

## B. Bing Webmaster (logo depois do Google)
1. Abra https://www.bing.com/webmasters e entre (serve conta Google ou Microsoft).
2. Em **My Sites**, clique em **Import** (importar do Google Search Console).
3. Entre com a conta do Search Console e clique em **Permitir**. Isso deixa o Bing ver a lista de sites confirmados e os mapas do site.
4. Marque `worldadventuresociety.org` e clique em **Import**. Os números podem levar até 48 horas.
5. Se não quiser dar essa permissão: adicione o site à mão, escolha **CNAME** e copie o nome e o destino que o Bing mostrar. Na Cloudflare: Add record, Type **CNAME**, cole os dois, deixe a **nuvem cinza** (DNS only), Save. Volte ao Bing e clique em Verify.

## C. No dia da abertura, a partir das 21h15 de Brasília
1. Abra https://www.worldadventuresociety.org/sitemap.xml. Deve haver uma lista muito longa. Se houver só 4 endereços, espere 15 minutos.
2. Search Console > **Sitemaps**. Em "Adicionar um novo sitemap", cole `https://www.worldadventuresociety.org/sitemap.xml` e clique em **Enviar**.
3. "Não foi possível buscar" nos primeiros dias costuma ser só espera. Olhe de novo no dia seguinte.
4. Na barra do alto (**Inspecionar qualquer URL**), cole um por vez e clique em **Solicitar indexação**:
   - https://www.worldadventuresociety.org/
   - https://www.worldadventuresociety.org/en
   - https://www.worldadventuresociety.org/es
   - https://www.worldadventuresociety.org/fr
5. Bing > **Sitemaps > Submit sitemap**: cole o mesmo endereço.
6. Mande ao Claude um print da página Sitemaps do Google e outro da do Bing.

Não é preciso enviar as outras páginas uma a uma, nem usar "Mudança de endereço": o domínio é o mesmo. Os nomes dos botões podem mudar um pouco conforme a língua da conta.

## Fontes oficiais consultadas em 25/12/2026
- Adicionar propriedade: https://support.google.com/webmasters/answer/34592
- Confirmar o dono: https://support.google.com/webmasters/answer/9008080
- Relatório de mapas do site: https://support.google.com/webmasters/answer/7451001
- Redirecionamentos: https://developers.google.com/search/docs/crawling-indexing/301-redirects (só o resumo da busca)
- Erros de rastreamento e desvio para a página inicial: https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors (só o resumo da busca)
- Robôs do Google: https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers
- Bing, importar do Search Console: https://blogs.bing.com/webmaster/2019/9/Import-sites-from-Search-Console-to-Bing-Webmaster-Tools/
- Cloudflare, registros DNS: https://developers.cloudflare.com/dns/manage-dns-records/how-to/create-dns-records/ (só o resumo da busca)
- Webflow, línguas e hreflang: https://help.webflow.com/hc/en-us/articles/33961235675155-Localized-SEO-and-locale-routing

A página de ajuda do Bing sobre confirmação não abriu sem navegador: o passo B5 vem do blog oficial do Bing e dos resumos da busca. Os passos B1, C4 e C5 não foram testados nos painéis.
