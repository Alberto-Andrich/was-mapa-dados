# Heroínas: forma feminina no "Por que…" (13/12/2026)

## O que mudou
- `ferramentas/herois/render.py`: novo dicionário PORQF; quando `H['fem']=True`, o h3 sai no feminino nos 4 idiomas
  (PT "uma heroína invisível", EN "counts her", ES "una heroína invisible", FR "la compte"). Padrão continua masculino.
- `h_baret.py`, `h_janefranklin.py`, `h_malinche.py`, `h_merian.py`, `h_sacagawea.py`: `'fem':True`.
- CMS (Grandes exploradores, item 6b1eee6af4971897ea729fa6, Sacagawea, só locale PT): corpo com
  "Por que é um herói invisível" → "Por que é uma heroína invisível". Publicado só no espelho (was-mirror.webflow.io).
- Conferido no espelho: Sacagawea PT corrigida; Jane Franklin e Jeanne Baret FR já estavam "la compte";
  Merian já estava correta nos 4 idiomas. Malinche ainda não publicada (404) — quando for gerada, o render já sai no feminino.

## Como desfazer
1. CMS: reaplicar o `corpo` de `sacagawea-pt-antes.json` no item 6b1eee6af4971897ea729fa6, cmsLocaleId 64deae2f4b5dc28b318084c2
   (data_cms_tool update_collection_items).
2. Código: `git revert <hash deste commit>`.
3. Publicar só o espelho: publish_site com customDomains [] e publishToWebflowSubdomain true.
