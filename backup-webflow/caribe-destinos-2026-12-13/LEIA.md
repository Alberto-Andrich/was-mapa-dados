# Caribe — lote 1 (13/12/2026)

Três destinos novos na região "América Central e Caribe" (opção b1781d39465414bac2f2d14da0d8927e), coleção Destinos 6b0837c81c01a8c7356ac72e, nos 4 idiomas (PT/EN/ES/FR).

| Destino | slug | item id | foto de capa |
|---|---|---|---|
| Zona Colonial de Santo Domingo (Rep. Dominicana) | zona-colonial-santo-domingo | 6b1ed2c7107a4210cddb8ea7 | Alcázar de Colón — Martin Falbisoner, CC BY-SA 4.0 |
| Havana Velha (Cuba) | old-havana | 6b1ed4ab36ec8d43939410e4 | Plaza Vieja — Bryan Ledgard, CC BY 2.0 (troca pedida às 14:32; antes: Eric Marshall, CC BY 3.0, foto HDR) |
| Ilha San Salvador (Bahamas) | san-salvador-island | 6b1ed675de7f5424a6ec0aa2 | Cruz de Long Bay — Rüdiger Stehn, CC BY-SA 2.0 |

## Arquivos
- `gerar.py`, `conteudo.py`, `c_*.py`: textos e gerador do corpo (4 idiomas). `ONLY=<slug> python3 gerar.py`.
- `final.py <slug> <lang> <fileId> <url>`: coloca a foto hospedada no corpo e gera `<slug>-<lang>-final.json`.
- `old-havana-*-antes-troca-foto.json`: payloads de Havana com a foto antiga (backup antes da troca).
- `exploradores-lugares-antes.json`: lista "lugares-por-onde-passou" de cada explorador, por idioma, ANTES desta mudança.

## Exploradores (campo lugares-por-onde-passou, 4 idiomas — só ADICIONADO)
- Colombo 6b0856235f93b80c34cee04c: + Santo Domingo, + Havana, + San Salvador (mantidos Port Royal e Citadelle, de outro fork)
- Balboa 6b0856219a0d28e18dcc23d8: + Santo Domingo
- Drake 6b08561845fad900fcaa257a: + Santo Domingo
- Humboldt 6b0855f60fa0cfdec16a84a3: + Havana
- Hernando de Soto 6b0855ed189f4eeea850797b: + Havana
- Correção: Havana tinha por engano Richard Spruce (6b0855f60fa0cfdec16a8432) no MultiRef; trocado por Humboldt nos 4 idiomas. Spruce não foi alterado.

## Fotos
Capas em `ferramentas/fotos-leves/commons-capas.txt` → Action fotos-capas → Worker `v1/leves-h/<chave>-1600.webp` → Webflow.

## Como desfazer
- Destino: NUNCA apagar. Marque isDraft true (ou unpublish) no item, nos 4 idiomas, e publique só o espelho.
- Foto de Havana: atualize o item 6b1ed4ab36ec8d43939410e4 em cada idioma com `foto-principal` e `corpo` dos arquivos `old-havana-<lang>-antes-troca-foto.json` (fileId antigo 6b1ed4ab36ec8d43939410b9).
- Exploradores: reponha em cada idioma a lista de `exploradores-lugares-antes.json` — mas releia antes do CMS e remova só os ids destes 3 destinos, para não apagar o que outros acrescentaram depois.
- Publicação: só espelho (customDomains [], publishToWebflowSubdomain true). Site oficial: nunca sem ordem do Alberto.

## Troca da foto de Havana (13/12, 15h40, fork da correção das capas)
- **PT, já feito:** `foto-principal` aponta para o asset 6b1ee60398a1ae94007dabce (Plaza Vieja, Bryan Ledgard, CC BY 2.0). O `corpo` trocou a figura de abertura, a imagem do mapa e o JSON-LD.
- **EN/ES/FR, pendente:** os corpos novos já estão prontos em `old-havana-<lang>-corpo-novo.json`, nos campos `corpo` e `alt`. Para aplicar, atualize o item com `corpo` e `foto-principal` {fileId 6b1ee60398a1ae94007dabce, url …6b1ee60398a1ae94007dabce_Plaza_Vieja__Havana__13967173639_-1f480f51-1600.webp, alt}.
- **Como desfazer o PT:** use `old-havana-pt-final.json`, que tem o `corpo` e a `foto-principal` antigos.

## 13/12, 15h45: Havana Velha em EN, ES e FR com a foto da Plaza Vieja
- **O que mudou:** o item `6b1ed4ab36ec8d43939410e4` recebeu, em EN, ES e FR, a `foto-principal` com o fileId `6b1ee60398a1ae94007dabce` e o corpo de `old-havana-{en,es,fr}-corpo-novo.json`. O PT já tinha sido trocado antes.
- **Publicação:** só no espelho. Conferi a foto da Plaza Vieja em ES e FR.
- **Como desfazer:** gravar de volta a `foto-principal` e o `corpo` de `old-havana-{lang}-antes-troca-foto.json` em cada língua e publicar só o espelho.
