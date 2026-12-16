
## 1.0.1 (16/12/2026, 13h20)
- verificar-contraste-1.0.1.js = 1.0.0 + ignora texto só para leitores de tela (1x1 px, clip rect 0, clip-path inset 50%) + espera 1,5 s após trocar o tema (transição dava falso positivo).
- Motivo: o span .wmm-sr do mini mapa (alt do mapa para leitores de tela, clip rect 0, 1x1 px) aparecia como erro no tema claro em todos os perfis. Conferido: é invisível na tela, não há o que corrigir no mapa.
- Desfazer: voltar a usar a 1.0.0 (nada no site carrega este arquivo; só os testes).
