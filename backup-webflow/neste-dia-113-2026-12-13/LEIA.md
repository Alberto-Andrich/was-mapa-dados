# Neste dia na aventura: +108 fatos (13/12, Alberto 18h02)

- Entraram 108 dos 113 candidatos de `backup-webflow/neste-dia-cobertura-2026-12-13.md`: 52 pesquisados (status ok/verificado) + 56 atalhos da Linha do tempo. Ficaram fora os 5 marcados "conferir" (Callahan 05/02, Tschiffely 23/04, Pedra de Roseta 15/07, morte de J. Piccard 01/11, Slocum 14/11).
- Textos em PT/EN/ES em `v1/neste-dia/neste-dia-dados.json` e FR em `v1/neste-dia/neste-dia-fr.json` (chave FNV-1a do texto PT). Fonte dos 52: `ferramentas/neste-dia/novos-2026-12-13.json`.
- 18h25: por ordem do Alberto (fato sem imagem ou sem contexto não entra), os 108 novos e 21 antigos sem foto saíram: ficam 759. Lista: PENDENTES-SEM-FOTO.md.
- Os sites leem os dados pelo Worker (WAS_ND_DADOS), sem mudar nenhuma página.

## Como desfazer
Copiar `neste-dia-dados.json` e `neste-dia-fr.json` desta pasta de volta para `v1/neste-dia/`, commit e push.
