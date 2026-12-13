# Neste dia na aventura: +108 fatos (13/12, Alberto 18h02)

- Entraram 108 dos 113 candidatos de `backup-webflow/neste-dia-cobertura-2026-12-13.md`: 52 pesquisados (status ok/verificado) + 56 atalhos da Linha do tempo. Ficaram fora os 5 marcados "conferir" (Callahan 05/02, Tschiffely 23/04, Pedra de Roseta 15/07, morte de J. Piccard 01/11, Slocum 14/11).
- Textos em PT/EN/ES em `v1/neste-dia/neste-dia-dados.json` e FR em `v1/neste-dia/neste-dia-fr.json` (chave FNV-1a do texto PT). Fonte dos 52: `ferramentas/neste-dia/novos-2026-12-13.json`.
- 18h25: por ordem do Alberto (fato sem imagem ou sem contexto não entra), os 108 novos e 21 antigos sem foto saíram: ficam 759. Lista: PENDENTES-SEM-FOTO.md.
- Os sites leem os dados pelo Worker (WAS_ND_DADOS), sem mudar nenhuma página.

## Como desfazer
Copiar `neste-dia-dados.json` e `neste-dia-fr.json` desta pasta de volta para `v1/neste-dia/`, commit e push.

## Lote 1 (13/12, ~19h): +34 fatos com foto e texto completo (760 → 794)
- Os 14 dias fracos (28/06 e 23/11 sem fato; 01/01, 23/01, 30/01, 20/02, 03/03, 26/03, 23/04, 17/06, 07/07, 10/07, 15/08 e 31/12 com 1) agora têm 3 fatos cada.
- Voltaram com foto 17 dos 21 antigos (faltam Erden Eruç 10/07/2007, Jacques Mayol 23/11/1976, MS Explorer 23/11/2007, Tori Murden 03/12/1999: sem foto livre boa) e 5 dos pesquisados (Weddell, Gago Coutinho, Tham Luang, Poon Lim, Ellsworth; textos de Weddell, Tham Luang, Poon Lim e Ellsworth reescritos com contexto).
- 12 novos: Ceres 1801, Pioneer 10 2003, Cook a 71°10′ S 1774, Apollo 9 1969, Explorer 3 1958, morte de Hamelin 1839, naufrágio do Norge 1904, Solar Impulse 2010, Vale da Morte 56,7 °C 1913, Nansen na Groenlândia 1888, Tu-144 1968, rinoceronte-de-sumatra Iman 2019.
- Todas as fotos conferidas no Commons (existem, licença livre). FR no neste-dia-fr.json.
- Como desfazer: copiar `antes-lote1-dados.json` e `antes-lote1-fr.json` desta pasta para `v1/neste-dia/neste-dia-dados.json` e `neste-dia-fr.json`; commit e push.
- 13/12 18h55: datas conferidas em fonte: Nansen inicia a travessia da Groenlândia em 15/08/1888 (RSGS, Spectator 1891); Solar Impulse decola para o primeiro voo noturno em 07/07/2010 (swissinfo, AFP).
