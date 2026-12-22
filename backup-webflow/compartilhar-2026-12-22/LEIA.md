# Imagem própria ao compartilhar (22/12/2026, chat 72, pedido do Alberto 09h39)
- Causa: páginas sem og:image saíam com o logo; as notas do Plantão são âncoras de uma página só (o # não chega ao WhatsApp).
- Notas do Plantão: rota `/v1/c/<id>?l=&e=1` no Worker (worker/index.js, notaCompartilhada) + plantao-1.0.23.js. `e=1` volta ao espelho; sem ele, vai ao domínio oficial.
- Modelos: linha og:image no head livre, com campo de imagem: aventureiros (`foto`), galerias (`thumb`), livros (`img-thumb-1x1-600x600`). No head livre a API aceita `"type":"ImageRef"`; em openGraph.imageUrl ela recusa.
- Páginas fixas: Plantão, Alerta, Burocracia (e 10 países), Jornais, Áudios, Guias de destino (head livre) e Expedições históricas (configuração, 4 línguas). Imagens em v1/teaser/og/.
- Heads antes: aventureiros só o <style> do marrakech; galerias só o <style> maisdoautor; os outros vazios. Desfazer: tirar a linha og:image. Plantão: plantao-1.0.22.js.
- Falta: destaque do dia, histórico de atividades, staff, autores, vídeos; compartilhar da Linha do tempo e do Neste dia por fato. Quando o domínio oficial estiver no Cloudflare, trocar workers.dev por worldadventuresociety.org/c/.
