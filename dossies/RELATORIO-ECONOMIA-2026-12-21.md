# Relatório de economia de tráfego do Webflow (21/12/2026, chat 70)

Medido no espelho (was-mirror.webflow.io), com a página rolada até o fim. As medidas são do que **deixa de sair do Webflow** por visita.

| Página | Antes (Webflow) | Agora (Webflow) | Quem serve agora |
|---|---|---|---|
| Galerias de Fotos (índice, 30 capas) | ~7,4 MB de fotos | 0 | Worker: 0,9 MB (tela comum) ou 3,1 MB (tela retina) |
| Home: fotos (galerias, capa, mosaico) | ~2,4 MB | ~45 KB (logos e ícones) | Worker |
| Home: HTML | 80 KB | 22 KB | — |
| Expedições históricas: script do mapa | 307 KB | 0 | Worker |
| Toda página: 11 scripts pequenos | ~19 KB, 11 pedidos | 0 | Worker (1 arquivo) |
| Modelos (destinos, exploradores, aventureiros, históricas, filmes, livros) | 15–45 KB de scripts | 0 | Worker |
| HTML de destinos, exploradores e reportagens | 28–40 KB | 14–31 KB | — |
| Galerias (páginas de cada galeria) | já estava no Worker | — | Worker (grade e foto ampliada de 1600 px) |

O que ainda sai do Webflow:
- CSS e JS próprios do Webflow (não dá para mudar).
- Logos e ícones (pelo Designer).
- A linha do mosaico da Home (item 32 do Alberto, 47 KB).
- Scripts dentro dos blocos de código (assinatura, idiomas, âncoras, idade).
- Scripts das páginas de grandes reportagens.
