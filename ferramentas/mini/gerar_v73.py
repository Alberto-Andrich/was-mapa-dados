"""Gera v1/mini/mini-mapa-v73.js a partir da v72 (14/12/2026, 18h40): o perfil de aventureiro de Igor Bely mudou de slug
(igor-belly -> igor-bely, pedido do Alberto). A configuração passa a valer nos dois slugs. Código igual ao da v72."""
import json
src = open('v1/mini/mini-mapa-v72.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
CFG['igor-bely'] = CFG['igor-belly']
head = src[:a].replace('/* WAS · mini mapa interativo · v72 (14/12/2026)', '/* WAS · mini mapa interativo · v73 (14/12/2026): = v72 + mapa de Igor Bely também no slug igor-bely. v72 (14/12/2026)', 1)
open('v1/mini/mini-mapa-v73.js', 'w', encoding='utf8').write(head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:])
