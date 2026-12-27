# Os 13 exploradores novos, prontos para gravar (27/12/2026)

Nada foi enviado, gravado no Webflow nem publicado. Os textos dos grupos não mudaram: os ajustes (quase só fotos) ficam em `ajustes.py`. Um lote só; Katia e Maurice apontam um para o outro e sobem juntos.

**Já prontos em `v1/`:** 10 recortes (`leves-h/*-recorte-*`), `mini/mini-mapa-v152.js`, `exploradores/cat-8`, `categorias-exploradores-1.0.6.js` e `catgaleria-1.0.6.js`. A `cat-8` traz também a foto nova de Teresa da Baviera.

## O que fazer, em ordem
Na raiz, com `P=ferramentas/exploradores-13-2026-12-27`.

1. **Criar os itens** de `criar-lote.json` em rascunho, nas 4 línguas, na coleção `6b0837c0a87db1ef502abe95`. Guardar em `$P/ids.json`: `{"tom-crean":{"id":"24 letras"}, ...}`.
2. **Pôr os ids:** `python3 -B $P/montar.py ids` e depois `python3 -B $P/conferir_fila.py`. Sai `ferramentas/cms/fila/exploradores-13-1.json` (52 itens). Antes disso ela tem marcador `ID:`. Data e hora estão em `lote.json` (27/12, 20h).
3. **Enviar**, esperar o Worker e gravar: `bash ferramentas/cms/dispara.sh exploradores-13-1.json fim`. A gravação tira do rascunho.
4. **Webflow:** no rodapé do modelo dos exploradores, trocar `mini-mapa-v151` por `mini-mapa-v152`. Se outro mini-mapa entrar antes: `python3 -B $P/gerar_mini.py instalar`.
5. **Guias, mão dupla:** "CMS gravar" em modo teste com `exploradores-13-lugares-ler.json` (60 leituras, 15 guias), trazer o backup, `python3 -B $P/montar.py lugares`, enviar e gravar `exploradores-13-lugares.json`. Nunca gravar o `-ler`.
6. **Publicar no espelho e olhar** claro e escuro, celular e computador, sempre com o mapa. Primeiro Crean (globo polar), Aida (mapa bem de perto), Guaman Poma e Katia (foto menor).
7. **Categorias:** trocar os 2 scripts para 1.0.6. Só com os perfis no ar, porque a `cat-8` já mostra os 13.
8. **Mapa dos exploradores:** `python3 -B $P/mapa_exploradores.py aplicar` e o workflow "Mapa: exploradores".
9. **Linha do tempo e Neste dia**, com os perfis no ar: `python3 -B $P/aplicar-eventos.py mostrar`, depois `aplicar`. São 26 fatos e 7 links em fatos antigos.
10. **Outros nomes**, para o ligador: `python3 -B $P/variantes.py aplicar`.

## Fotos
`fotos-13.txt` traz chave, medida, crédito, página e texto alternativo das 26. Todas foram vistas. Onde o 3:2 não cabia sem cortar a cabeça ou passar do meio das coxas, a foto ficou inteira sobre fundo desfocado, e a legenda diz "com as laterais desfocadas".

## Desfazer
- Perfis: itens de volta a rascunho. Guias: gravar a cópia de `backup-webflow/cms-gravar/`.
- Rodapé: v151. Categorias: scripts 1.0.5 (leem a `cat-7`).
- `mapa_exploradores.py desfazer` e `aplicar-eventos.py desfazer`. Nomes: tirar de `v1/links/grupos.json`. Recortes: ver `recortes.py`.
