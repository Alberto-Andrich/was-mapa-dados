# Resgate do Tegetthoff no cabo Britvin e Bellingshausen em 27 jan. 1820 (27/12/2026)
Nada foi publicado. Trocas pedidas em `ferramentas/tribunal/perfis-antartica/PROXIMA-VERSAO-MAPA.md`.

| Arquivo | O que faz |
|---|---|
| `gerar.py` | rotas v4, paradas v3, mapa v112, globo 1.8.8, linha 1.10.4 e os textos trocados no lugar. Rodar de novo não muda nada |
| `prova.py <cópias de antes>` + `linhas.js` | só mudou o combinado; a linha não cruza terra |
| `tela.py`, `tela_mini.py` | capturas no Chromium local |
| `somas.json` | sha384 dos arquivos novos |

Mini-mapas (v148, destinos v92, aventureiros v8): `ferramentas/tribunal/perfis-antartica/gerar_minis.py`.

## Decisões
- **Ficha do explorador: sem versão nova.** O "2" de `exploradores-2-*` e `exploradores-vida-2-*` é formato: a rotina "Mapa: exploradores" regrava os arquivos todo dia às 6h20. Uma cópia "3" pararia de receber perfis novos. Mudou só a fonte (`fichas/fichas.json` e `fichas/vida.json`); a rotina leva ao ar.
- **Globo e linha do tempo:** a rota muda ao carregar, não no `.json`. Se o dado mudasse, a 1.8.7 no ar erraria o lugar das paradas.
- **n53 (27/01/1820):** título "Os russos encontram muito gelo perto da Antártida"; no texto longo, "Muitos historiadores identificam esse gelo como uma plataforma presa ao continente antártico". 4 línguas.
- **Cabo Britvin:** 72,713 N 52,405 E, só no índice Open Polar. O resumo de Barr (Polar Record) confirma o lugar, logo ao sul do estreito de Matochkin, mas não dá coordenada. Continua "posição aproximada".

## Desfazer
Voltar os números nos rodapés. Os textos do n53, `rotas-paradas.json`, `fichas.json` e `vida.json`: voltar pelo histórico.
