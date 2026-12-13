# Grandes exploradores, lote A3 (13/12/2026)

Coleção Grandes exploradores (6b0837c0a87db1ef502abe95). Os perfis foram criados nas 4 línguas, com isDraft false. Só o espelho foi publicado (tarefa 9a4f578b).

| Perfil | slug | item id | Ícone |
|---|---|---|---|
| Edward Wilson | edward-wilson | 6b1ed9fadca1a7fee4c20e18 | polo |
| Frederick Cook | frederick-cook | 6b1edae1be060c3db6cf2fac | polo |
| Steve Fossett | steve-fossett | 6b1edbb0116e8c495b929519 | expedicao |
| Semyon Dejnev | semyon-dezhnev | 6b1edc7a31b70066b736d69d | expedicao |

Arquivos:
- **Dados:** `ferramentas/exploradores/lote-a3/*.py`.
- **Gerador:** `gerar_a3.py`, no padrão de Daniel Boone, com uma seção nova "Fato e debate".
- **Montagem:** `montar.py`. O fieldData de cada língua está nesta pasta, em `<slug>-<lg>.json`.
- **Fotos:** Commons → `commons-capas.txt` → Worker (`v1/leves-h`).

Pendências:
1. **William Bligh:** os textos nas 4 línguas estão prontos (`bligh.py` e `william-bligh-*.json`), mas o perfil não foi criado. Falta também a foto 2: o arquivo "The Mutineers turning Lieut Bligh…" não saiu no Action. A troca sugerida é "Mutiny HMS Bounty.jpg".
2. **Ícone do cabeçalho:** está só em PT. O campo é por língua, e falta pôr o mesmo ícone em EN, ES e FR dos 4 perfis.
3. **Bransfield, Palmer e Lazarev:** não foram feitos.
4. **Sem mapa próprio:** os perfis não têm mapa, ao contrário do de Boone.
5. **"Lugares por onde passou":** o campo não foi preenchido. Sugestões:
   - Dejnev: bering-strait
   - Cook: denali-national-park-and-preserve e antarctic-peninsula
   - Bligh: tahiti e torres-strait

   Lembrar de manter o campo simétrico em "exploradores-que-passaram-por-aqui".
6. **Links nos dados:** ver `backup-webflow/exploradores-links-pendentes.md`.

Como desfazer: marcar cada item como isDraft true, nas 4 línguas, e publicar só o espelho. Não apagar nada.
