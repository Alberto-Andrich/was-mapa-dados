# Passo a passo: robots.txt do domínio oficial (item 33-A, 21/12/2026)

Arquivo para colar: `ferramentas/robos/robots-2026-12-21.txt`.

## O que ele faz
- **Bloqueia** os robôs que só copiam conteúdo para treinar IA (GPTBot, ClaudeBot, CCBot, Google-Extended, Applebot-Extended, Bytespider, Meta, Amazon e outros) e as ferramentas comerciais de SEO (Ahrefs, Semrush e outras).
- **Libera** o Google, o Bing e os outros buscadores, e também as buscas de IA que citam e mandam visitantes ao site (OAI-SearchBot e ChatGPT-User, Claude-SearchBot e Claude-User, Perplexity). Esses não aparecem no arquivo, e por isso ficam liberados.
- Para todos os robôs, bloqueia endereços com "?" (filtros e paginação, que multiplicam páginas repetidas) e a busca interna (/search). As páginas de conteúdo continuam todas liberadas e no sitemap.
- Bloquear o Google-Extended não tira o site do Google Search: só impede o uso do conteúdo no treino do Gemini.

## Onde colar (painel do Webflow, não o Designer)
1. Abra webflow.com → Dashboard → o site **World Adventure Society** → ícone de engrenagem (**Site settings**).
2. No menu da esquerda, clique em **SEO**.
3. Desça até **Indexing**. **Não mexa** em "Disable Webflow subdomain indexing": já está ligado e deve continuar assim, porque é o que fecha o espelho.
4. No campo **robots.txt**, tire um print do que está lá (hoje deve ter só a linha Sitemap).
5. Apague o conteúdo e cole o arquivo inteiro.
6. Se houver uma opção para recusar robôs de IA ("AI bots" ou parecida), pode deixá-la como está: o arquivo já faz isso.
7. Clique em **Save changes**, no canto de cima.
8. **Não publique.** O arquivo só passa a valer no domínio oficial na próxima publicação dele, que é decisão sua: ela leva junto todo o trabalho que está só no espelho.

## Conferir depois da publicação oficial
- Abrir https://worldadventuresociety.org/robots.txt: tem que aparecer o texto novo.
- O espelho continua mostrando "Disallow: /" (fechado).

## 21/12 21h38
O campo do painel já tinha as regras de 19/12, salvas mas nunca publicadas no domínio oficial. A versão nova junta as duas: mantém o `Crawl-delay: 10` de 19/12 e acrescenta Timpibot, BLEXBot, `Disallow: /*?` e `/search`.
