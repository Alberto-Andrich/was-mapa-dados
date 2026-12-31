# Backup antes de mudar a abertura dos guias e das expedições (lido do Webflow em 30/12/2026, cerca de 23h30, Brasília)
Só leitura. Site 5c8fb586e1e6032286bcf1ef.
- `destinos-*`: página-modelo Destinos (6b0837c91c01a8c7356ac753): head, footer, scripts, árvore de elementos e códigos embutidos.
- `expedicoes-*`: página-modelo Expedições históricas (6b1914422cd4eee437582df8): head, footer, scripts, árvore. O código embutido é só o `<style>body{padding-top:70px...` igual ao `destinos-embed-topo`.
- `site-*`, `registrados.json`: código e scripts do site. `classes-dw-ds-avex.json`: valores das classes dw-, ds- e pg-avex.
- Corpos dos itens (4 línguas, todos os campos) NÃO estão no repositório: /home/claude/backup-particular/destinos-itens-4-linguas-2026-12-31.json.gz (2.052 variantes; 512 guias publicados + 4 arquivados) e expedicoes-historicas-itens-4-linguas-2026-12-31.json.gz (160 = 40 x 4).
- Não cobre: componentes de menu e rodapé, demais classes e os arquivos das imagens. A mudança não toca neles.
Restaurar: gravar o head inteiro com set_page_freeform_code (location head) e publicar.
