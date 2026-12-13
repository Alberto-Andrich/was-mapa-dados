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

## Continuação do lote A3 (13/12/2026, 15h20–15h50)

O que foi feito:
- **William Bligh criado nas 4 línguas.** Item `6b1ee618dcd4bf0df8cb4b1c`, slug `william-bligh`.
  - A foto 2 passou a ser "Mutiny HMS Bounty.jpg" (Robert Dodd, 1790, domínio público).
  - O ícone do cabeçalho é a bússola.
  - "Lugares por onde passou": tahiti e torres-strait.
- **"Lugares por onde passou" preenchido nas 4 línguas**, com o campo simétrico "exploradores-que-passaram-por-aqui" nos destinos:
  - Dejnev → bering-strait
  - Frederick Cook → denali-national-park-and-preserve e antarctic-peninsula
  - Bligh → tahiti e torres-strait
  - O estado anterior está em `lugares-antes/destinos.json` e `lugares-antes/exploradores.json`.
- **Reportagem /mundo-was/continentes:** o rodapé da página carrega `v1/continentes/links-exploradores-1.0.1.js`, que põe um link para o perfil de Dejnev na primeira menção. Isso vale nas 4 línguas.
  - A 1.0.0 incluía Bransfield e Palmer, mas esses perfis ainda não existem, por isso foi trocada pela 1.0.1.
  - O rodapé anterior está em `continentes/footer-antes.html`.
- **Espelho publicado:** tarefas db73829b e e87dc250.

Preparado, mas ainda não criado no CMS:
- **Perfis prontos:** Mikhail Lazarev, Edward Bransfield e Nathaniel Palmer, com textos em `ferramentas/exploradores/lote-a3/lazarev.py`, `bransfield.py` e `palmer.py`.
  - O fieldData das 4 línguas está em `<slug>-<lg>.json` nesta pasta, já com o ícone polo.
  - Rodar `montar.py` de novo só se os .py mudarem.
- **Capas:** já estão no repositório, em v1/leves-h (Lazarev_MP_by_Schwede, a foto do selo soviético de 1970, Nathaniel_Palmer, Hope_Bay Depot e Arena, Bransfield Strait Iceberg).
- **Ao criar:**
  - ligar Bransfield e Palmer → antarctic-peninsula, com simetria;
  - publicar links-exploradores-1.0.2 com os três nomes;
  - pôr um link para Lazarev no texto de Bellingshausen.

Como desfazer:
- **Bligh:** marcar isDraft true nas 4 línguas.
- **Lugares:** voltar as listas dos arquivos em `lugares-antes/`.
- **Reportagem:** colar `continentes/footer-antes.html` no rodapé da página 6b1ec11f324727c95a950283.
- **Depois de qualquer um deles:** publicar só o espelho.

## Lazarev criado (13/12/2026, 15h47–15h50)
- **Mikhail Lazarev** foi criado nas 4 línguas, com isDraft false. Item `6b1ee824308ef738e3e937c3`.
  - Foto principal: fileId 6b1ee824308ef738e3e937b4 (Webflow CDN).
  - Ícone de polo: fileId 6b0c6be3a39f7805db18bf2a.
- Bransfield e Palmer ainda **não** foram criados. Os JSON prontos estão nesta pasta. O custo é de cerca de 40 mil tokens por perfil, então o melhor é um agente por perfil.
- Ainda falta:
  - ligar Bransfield e Palmer à antarctic-peninsula;
  - pôr o link para Lazarev em Bellingshausen;
  - publicar links-exploradores-1.0.2.
- Como desfazer: marcar `6b1ee824308ef738e3e937c3` como isDraft true nas 4 línguas e publicar só o espelho.
