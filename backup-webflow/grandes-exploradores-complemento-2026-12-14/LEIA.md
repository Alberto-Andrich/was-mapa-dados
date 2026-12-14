# Grandes exploradores: complemento pela Cloudflare (14/12/2026, 10h00)

Página /mundo-was/grandes-exploradores guarda os perfis em 2 listas escondidas do Webflow (#gp-src, 100 + 94 = 194). Passando de 200, os novos não entrariam.
- Worker: a rota /v1/cms/exploradores-home-1.json agora traz também país (p), ordem (o) e data de publicação (d); chave de cache c=3. Backup: worker-index-antes.js.
- Script v1/exploradores/gp-complemento-1.0.1.js (1.0.1 roda de novo também o "Últimos publicados") (script de página "gpcomplemento"): só age quando todas as listas #gp-src estão cheias; acrescenta os que faltam e roda de novo os scripts da página que leem #gp-src. Teste: ?gpteste=1.
Desfazer: tirar o script "gpcomplemento" da página e publicar só o espelho.
