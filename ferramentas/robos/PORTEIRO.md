# Porteiro do domínio oficial (22/12/2026, autorizado pelo Alberto às 11h49 para PREPARAR, sem ligar)
**Estado: LIGADO desde 22/12/2026, ~19h58** (ordem do Alberto às 19h49), pelas `routes` do wrangler.jsonc. Desligar: tirar `routes` e subir NÃO apaga as rotas já criadas; apagar em Workers Routes no painel do domínio.
**O portal novo está publicado no domínio oficial desde 22/12, 20h02**, escondido. NUNCA desligar as rotas antes da abertura: exporia o site. Site antigo: 400 páginas em backup-webflow/oficial-antigo-2026-12-22/ e backup do Webflow 6b2afef5dc48ca3d7e01bee1.
**Publicar daqui em diante (até nova ordem):** espelho sempre; oficial (customDomains 69f8963bf7ee04af9b3b503c e 69f8963bf7ee04af9b3b501c) para os testes da semana e, sem falta, no dia 31 à tarde.
**Idioma da entrada (/):** pelo país (request.cf.country), listas em worker/porteiro.js; fora delas, inglês; BE, CH, LU, CA, Magrebe etc.: francês só se o aparelho estiver em francês; escolha nos botões fica 30 dias (cookie was_lg); robôs não são desviados. Ensaiar: workers.dev/?pais=FR.

## O que faz até 31/12/2026 23h59 UTC (20h59 em Brasília)
- `/`, `/en`, `/es`, `/fr`: teaser 3.1.1 servido inteiro pelo Worker. **Zero tráfego do Webflow e não exige publicar o site no domínio oficial.** Com SEO nas 4 línguas (título, descrição, canonical, hreflang, og, dados estruturados).
- Qualquer outra página: 302 para o teaser na mesma língua. Sem www: 301 para www. robots.txt e sitemap.xml próprios (só as 4 páginas).
- Varredura de robô (/wp-login.php, /.env…): 404 na borda, antes e depois da abertura.
- `/.well-known/` passa sempre (certificado do Webflow).
- Link secreto `/porta/<chave>`: grava cookie de 14 dias e mostra o que estiver publicado no Webflow oficial (hoje, o site ANTIGO). `/porta/sair` volta a ver o teaser. No repositório só há o SHA-256 da chave (`HASH` em worker/porteiro.js); a chave foi dada ao Alberto no chat.
- Na hora: passa a entregar o Webflow oficial sozinho, e quem está com o teaser aberto recarrega em até 40 s. **O site novo tem de estar publicado no domínio oficial antes disso**, senão aparece o antigo.

## Arquivos
worker/porteiro.js (regras), worker/teaser-html.js (gerado), ferramentas/teaser/porteiro_html.mjs (`node ferramentas/teaser/porteiro_html.mjs <versão>` a cada teaser novo), ferramentas/teaser/porteiro_teste.mjs (`node ... <chave>`: 20 testes).
Ensaio, fora do Google: https://was-mapa-dados.albertoandrich.workers.dev/ (e /en, /es, /fr).

## Ligar (depois de o Cloudflare mostrar "Active")
1. SSL/TLS: modo Full.
2. DNS: nuvem LARANJA só em `worldadventuresociety.org` (A) e `www`. O resto continua cinza. Esperar o certificado ficar ativo; conferir que o site antigo abre.
3. Workers & Pages > was-mapa-dados > Settings > Domains & Routes > Add > Route: `www.worldadventuresociety.org/*` e depois `worldadventuresociety.org/*`, zona worldadventuresociety.org, falha "Fail open".
4. Conferir: 4 línguas, uma página interna, sem www, link secreto, formulário com reCAPTCHA (envio real), e-mail.
Desligar: apagar as duas rotas (segundos). Plano gratuito do Workers: 100 mil pedidos por dia; medir, e decidir antes da abertura se a rota fica.
Pendente: teste da passagem Cloudflare > Webflow com nuvem laranja; pt. e en. (Weglot antigo) seguem fora do porteiro.

## Medição (LIGADA em 22/12/2026, 20h35: G-XGVYVG8CFB, já fixo no gerador; não precisa mais de WAS_GA)
Conta GA "WAS Site", propriedade e fluxo "Site WAS", login (conta Gmail da WAS). Só mede no domínio oficial, não no ensaio.
`WAS_GA=G-XXXX node ferramentas/teaser/porteiro_html.mjs 3.1.1` inclui GA4 + aviso de cookies nas 4 línguas. O Google só é chamado depois do "Aceitar"; "Cookies" no fim da página reabre a escolha. Eventos: `generate_lead` (inscrição enviada com sucesso; marcar como evento principal no GA4, servirá ao Ad Grants) e `share`. Testado em 22/12 com código falso. Sem WAS_GA nada entra: **a cada teaser novo, repetir o comando com o código.** Conta só quem aceita; o total de pessoas fica no Cloudflare.

## 23/12/2026 (chat 73): o que o porteiro passou a fazer
- **Páginas do portal** (link secreto e depois da abertura): `completa()` acrescenta, com HTMLRewriter, o **canonical** (se a página não tiver) e a **medição** `/v1/site/medicao-1.0.0.js` (GA4 só depois do Aceitar, 4 línguas, temas claro e escuro, botão "Cookies" no rodapé). Nada disso foi posto no Webflow. No link secreto as visitas vão como grupo "ensaio", traffic_type internal.
- **Depois da abertura:** `/robots.txt` vem de worker/robots.js (fonte: ferramentas/robos/robots-2026-12-23.txt; prévias de WhatsApp, Facebook, LinkedIn e X liberadas); robôs de cópia para IA e de SEO (lista `COPIA`) levam 403 na borda.
- **en. e pt.worldadventuresociety.org:** desvio 301 e rotas prontos; só valem quando a nuvem dos dois ficar laranja (item 48).
- Testes: porteiro_teste.mjs (41) + simulador miniflare@4 (16 casos, compatibilidade 2026-08-01). Mudou a medição? Arquivo com nome novo e trocar `MEDICAO` em porteiro.js.
- Desfazer: tirar `completa(...)` das duas chamadas e subir.

## Trocar o CSS ou o JS do teaser ou de qualquer página do Worker (lição de 23/12/2026, 08h50)
Durante cerca de 1 minuto a Cloudflare serve a página nova num ponto e ainda não tem o arquivo novo em outro: a página aparece sem estilo. Fazer sempre em **dois envios**: primeiro só os arquivos novos em `v1/`; esperar o endereço novo responder 200; depois o HTML (`worker/teaser-html.js`) que aponta para eles. Vale para o dia 31.

## Cópia das páginas na borda (23/12/2026)
- Função `pagina` em worker/porteiro.js. Depois da abertura, cada página HTML fica guardada na Cloudflare: 10 minutos valendo, e até 7 dias como socorro se o Webflow cair ou recusar por excesso de tráfego.
- Consequência: uma mudança publicada pode levar até 10 minutos para aparecer a todos.
- Não guarda: busca, formulários, endereços com outros parâmetros, respostas diferentes de 200. Marcas de campanha (utm_, fbclid etc.) usam a mesma cópia.
- Ensaio antes da abertura: com o cookie do link secreto, abrir uma página com `?ensaio-cache=1` e ver o cabeçalho `x-was-copia` (nova, guardada, socorro).
- Teste: `node ferramentas/robos/copia_teste.mjs` (14). Desfazer: trocar `pagina(req, url, ctx)` por `fetch(req)` nas 2 linhas de `porteiro`.

## Cópia única para o mundo inteiro (porteiro 41, 1/1/2027)
- Antes, cada cidade da Cloudflare tinha a sua cópia e buscava tudo de novo no Webflow. Agora a ordem é: cópia da cidade, cópia do mundo (`worker/cofre-paginas.js`, objeto "paginas" da ligação CONTAS, separado da contagem), Webflow.
- Gente: continua com 10 minutos (até 1 hora para quem chega primeiro depois disso, como antes). Google e Bing, 6 horas; outros robôs, 24 horas.
- Navegador suspeito (regra do painel de visitas): até 6 horas. Rede apressada (40 páginas diferentes em 5 minutos do mesmo provedor na mesma cidade, ou 120 da mesma cidade): até 24 horas. Ninguém é bloqueado, e nenhum IP é usado nem guardado.
- Mapa do site: guardado por até 1 hora; o corte das páginas escondidas é feito a cada entrega.
- `x-was-copia: mundo` = veio da cópia única.
- Testes: `node ferramentas/robos/copia_unica_teste.mjs` e `node ferramentas/robos/copia_teste.mjs`.
- Desfazer: `LIGADA = false` no começo de `worker/cofre-paginas.js` e subir.

## Arquivos do Webflow pelo nosso domínio (porteiro 41, 1/1/2027)
- CSS, JS e imagens do menu e do rodapé saem por `/v1/wf/...` (`worker/arquivos-wf.js`): o Worker busca cada um uma vez em cdn.prod.website-files.com e guarda na cidade; CSS e JS, também na cópia do mundo. Endereço original: trocar `/v1/wf/` por `https://cdn.prod.website-files.com/` e `~` por `%2F`.
- Publicação nova: o nome do arquivo muda e o novo entra sozinho. Falhou a busca: 302 para o original.
- Não passam por aqui: fotos das páginas, fontes e imagens citadas dentro do CSS, e scripts que outro script carrega pelo endereço inteiro.
- Testes: `MF=/tmp/mf node ferramentas/robos/arquivos_wf_teste.mjs`.
- Desligar: `TROCA = false` em `worker/arquivos-wf.js` e subir.
