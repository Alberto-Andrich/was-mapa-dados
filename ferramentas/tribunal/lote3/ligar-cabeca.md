# Lote 3: ligar de volta (27/12/2026)
**Nada daqui foi aplicado.** Só entra com os 2 casos no ar. Escrito por `ligar.py confere`, que prova que cada trecho existe uma vez na cópia do repositório. A fila tem trava: se o texto do CMS mudou, nada é gravado.

- Perfis e guias: `python3 -B ferramentas/tribunal/lote3/ligar.py filas` grava `lig-lote3-perfis.json` (8 trocas) e `lig-lote3-guias.json` (8 trocas) em `ferramentas/cms/fila/`.
- Casos do Tribunal: `python3 -B ferramentas/tribunal/lote3/ligar.py casos` mexe em `casos/vinland.py` e `casos/brasil.py`; depois rodar `monta.py` e `fila.py ids` só com os dois (comandos no `LEIA.md`).
- Monte Verde: a ligação sai na correção da página, com `gera.py gera com-caso` ou, se a correção já tiver sido gravada, `gera.py ligacao` (pasta `monte-verde/`).
- Os casos novos já ligam para estas páginas, dentro do texto ou em "Para ir mais longe". O mapa de Vinland liga também para o caso dos nórdicos.
- Também cabe, sem pressa: /destinations/bering-strait, /destinations/lund-route-lagoa-santa, /destinations/peruacu-caves e o livro first-peoples-in-a-new-world (primeiros humanos); o livro the-vinland-sagas (mapa).
