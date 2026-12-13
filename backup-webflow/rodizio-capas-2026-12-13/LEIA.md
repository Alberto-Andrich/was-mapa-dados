# Rodízio das capas da home (13/12, Alberto 18h37)
- Antes: capa fixa (joias-vivas) e "segunda" (morcegos) sempre nos mesmos lugares; seções fixas às vezes coladas.
- Agora: `v1/home/rodizio-capas-1.0.0.js`.
- 1.0.1: reaplica a ordem depois que o Radar cria a sua faixa e no carregamento (outros scripts mexiam nas faixas). Desfazer: voltar para 1.0.0 no rodapé da Home. Ordem: [Mapa] · R · Radar · R · Neste dia · R · Destinos · R · Recordes · R · Grandes exploradores · R · Biblioteca · R · Perrengues · R · Descobertas · Galeria · R · [Linha do tempo]. R = grande reportagem sorteada, sem repetir.
- No rodapé da Home, o bloco inline `was-rodizio-home-js` virou `<script src>` deste arquivo.
- Como desfazer: no rodapé da Home, trocar a linha do `rodizio-capas-1.0.0.js` pelo conteúdo de `rodizio-inline-antes.html`; publicar só o espelho.
