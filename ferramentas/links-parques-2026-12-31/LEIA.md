# Links dos parques (31/12/2026)
**APLICADA e no OFICIAL desde 31/12/2026, 13h23 (Conta 2).**
**Defeito:** 35 páginas (30 guias, 1 explorador, 4 aventureiros), nas 4 línguas, ligavam para `/world/<parque>`. Essas páginas foram apagadas quando os parques viraram guias; o link caía em "Este caminho não está no mapa". São 248 links.
**Conserto:** trocar por `/destinations/<parque>`. Os 29 guias de destino existem e estão no ar.
**Filas:** `ferramentas/cms/fila/links-parques-{destinos,exploradores,aventureiros}-1.json`, feitas por `monta.py` (lê cópias particulares, fora do repositório). Seis perfis fora do ar têm o mesmo defeito e não foram mexidos: gravar os poria "prontos" para publicar.
**Desfazer:** gravar de volta a cópia `backup-webflow/cms-gravar/links-parques-*-HHMM.json.gz` da gravação.
