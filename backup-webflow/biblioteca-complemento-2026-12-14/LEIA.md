# Biblioteca: complemento pela Cloudflare (14/12/2026, 09h30)

Alberto escolheu a opção "Complemento" (manter as listas do Webflow).
- Worker: rota /v1/cms/livros-bib-1.json?l= (todos os livros publicados, com estante, autor, ano, selo, crédito, link e ordem). Backup do Worker anterior: worker-index-antes.js.
- Script v1/biblioteca/bib-complemento-1.0.0.js (script de página "bibcomplemento" na Biblioteca): só age quando uma estante chega a 100 cards; acrescenta no fim da estante os livros que ficaram de fora e reaplica mosaico e selos de idioma. Teste: ?bibteste=1.
- Situação em 14/12: Ciência e natureza com 99 (nenhuma estante em 100). Verificação semanal agendada (segundas 10h17) avisa quando chegar perto.
Desfazer: tirar o script "bibcomplemento" da página e publicar só o espelho.
