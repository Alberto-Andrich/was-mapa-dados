# Um mapa só no perfil de Roy Rudnick e Michelle Weiss (14/12/2026, 13h25)

Pedido do Alberto às 12h21. Regra: cada aventureiro e cada expedição tem só um mapa interativo da WAS, com tudo daquele perfil.

- `v1/mini/mini-mapa-v71.js` (gerado por `ferramentas/mini/gerar_v71.py` a partir da v70): a config "roy-rudnick-e-michelle-weiss" passa a usar o mapa completo da reportagem Mundo por Terra (duas voltas, trechos por navio/balsa, Latitude 70, Expedição Patagônia) + os pontos dos mapas antigos do perfil; o mapa "Latitude 70" sai da página. Seletor: Todas, 1ª volta, 2ª volta, Latitude 70, Expedição Patagônia. Legenda do mapa trocada pela config (campo cap, nas 4 línguas).
- Template Aventureiros, rodapé: v70 -> v71 (o texto de antes está no LEIA de backup-webflow/pandiani-mapa-unico-2026-12-14, com a linha do perfil-livros acima).
- Conferido no espelho (PT, 1440 px): um mapa, seletor com 5 opções, Patagônia abre a ficha da rota.

Desfazer: no rodapé do template Aventureiros, trocar mini-mapa-v71.js por mini-mapa-v70.js e publicar só o espelho.
