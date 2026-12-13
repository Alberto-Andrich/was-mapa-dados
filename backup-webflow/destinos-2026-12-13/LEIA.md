# Destinos: rascunho do Great Blue Hole, Belize (13/12/2026)

## O que tem aqui
- `great-blue-hole-rascunho.json`: o destino novo pronto para criar na coleção Destinos (`6b0837c81c01a8c7356ac72e`, site `5c8fb586e1e6032286bcf1ef`).
  - Tem o `fieldData` completo nas 4 línguas (PT, EN, ES, FR), com os slugs de campo do schema e o `cmsLocaleId` de cada língua.
  - O `corpo` segue a mesma estrutura de Abrolhos e do Thistlegorm: abertura com ficha e números, O que fazer, Mapa, Quando ir, Como chegar, Custos, Segurança, Natureza, História e Fontes. Também traz o JSON-LD.
  - Tamanho do `corpo`: cerca de 15 a 17 mil caracteres por língua, perto de Abrolhos.
  - O arquivo também traz notas sobre os campos de referência, as fotos candidatas e as fontes de cada número.

## Situação
- **Nada foi criado nem alterado no Webflow.** Só foram feitas leituras.
- Slug: `great-blue-hole` (os outros destinos também usam slug em inglês).
- Nome em cada língua:
  - PT: Grande Buraco Azul
  - EN: Great Blue Hole
  - ES: Gran Agujero Azul
  - FR: Grand Trou Bleu
- Categorias: Mergulho, Patrimônio Mundial. Estão traduzidas como na Grande Barreira de Corais.
- Ícone: o mesmo `perereca-mergulho.svg` de Raja Ampat.

## Como o continente é guardado
- `continente` é um campo **Option**, não texto. As opções são:
  - América do Sul
  - **América Central** (`b1781d39465414bac2f2d14da0d8927e`)
  - América do Norte (`238e0940e5cb58e657aef7cd81ef2c80`)
  - Europa
  - África
  - Ásia
  - Oceania
  - Antártida
- O valor é o **mesmo id de opção nas 4 línguas**. O CMS não guarda o nome traduzido. A tradução ("Central America", "América Central", "Amérique centrale") é feita no código do site.
- **A opção "América Central" já existe** e já é usada pelo Parque Nacional Corcovado (Costa Rica), que está publicado. Então o Great Blue Hole não é o primeiro da região: é o segundo. Não é preciso mudar o schema.

## Decisões para o Alberto
1. **Mover o Canal do Panamá para a América Central?** Hoje ele está em "América do Norte" nas 4 línguas (item `6b097e9384c76d636ba9f2bc`, slug `panama-canal`).
   - Para mover, troque só o campo `continente`, de `238e0940e5cb58e657aef7cd81ef2c80` para `b1781d39465414bac2f2d14da0d8927e`, nas 4 variantes:
     - PT `64deae2f4b5dc28b318084c2`
     - EN `6b084c5316d65d07bf2c66dc`
     - ES `6b084c5316d65d07bf2c66dd`
     - FR `6b0db0cbbd280a2da6c9d11f`
   - Os chapéus do corpo ("Mapa da aventura · Expedições · Panamá", "Adventure Map · Expeditions · Panama" etc.) não citam o continente. O texto pode ficar como está.
   - Os outros 15 destinos em "América do Norte" são dos EUA, do Canadá, do Alasca e da Groenlândia, e ficam onde estão.
2. **O menu do rodapé.** A cópia do rodapé no repositório (`revisao/vozes_da_aventura/footer-v3.24.html`) tem um dicionário de tradução com as entradas abaixo, mas nenhuma "América Central":
   - "América do Sul"
   - "América do Norte"
   - "América do Norte e Central" ("North and Central America", "América del Norte y Central", "Amérique du Nord et centrale")

   Se a página de destinos ou o menu passarem a listar "América Central" separada, será preciso:
   - acrescentar "América Central" → "Central America" / "América Central" / "Amérique centrale" nesse dicionário;
   - acrescentar o item no menu "Destinos e mapas", que hoje lista América do Norte, Europa, África e Ásia.

   Não achei em `was-mapa-dados` nenhuma lista fixa de continentes (`CONT_FR` não existe aqui). A home (`v1/home`) não filtra por continente. Se a página de Destinos tiver código próprio no Webflow, vale conferir lá. Ela já deve mostrar o Corcovado em "América Central".
3. **País (Territórios).** Deixei o campo vazio. A coleção Territórios tem 43 itens antigos, por região ("Caribe", "Antártida", "Global"). Não há Belize nem Panamá, e nenhum destino usa esse campo hoje. Não criei nada.
4. **Exploradores.** O rascunho liga o destino a Jacques Cousteau (`6b0855d83bc97bf13e5cef36`). Para manter a simetria, depois de criar o item, acrescente o id novo em "Lugares por onde passou" do perfil de Cousteau.
5. **Foto principal.** A recomendada é a imagem de satélite da NASA, `File:Lighthouse_Reef_Belize.jpg` (Jesse Allen, NASA Earth Observatory, domínio público). Ela é vertical e terá de ser recortada para o card.
   - A legenda e o texto alternativo do rascunho foram escritos para ela.
   - Se preferir uma foto aérea de avião, há a de Sean McAuliffe (CC BY 2.0, no Flickr). Nesse caso, a legenda e o alt mudam.
   - `File:Great_Blue_Hole.jpg` é pequena (662 × 515 px) e tem a autoria duvidosa: a página diz USGS, mas também "Photo by Chris Allnatt".
   - O Wikimedia Commons não abriu desta sessão. Confira autor e licença na página do arquivo antes de enviar.
6. **Distância da costa.** As fontes dão 70 km (Wikipédia) ou 80 km (NASA, Universidade de Frankfurt). O texto diz "cerca de 70 a 80 km".
7. **Os dois mergulhadores mortos.** O texto cita, em uma frase sóbria, que a expedição de 2018 encontrou os restos de dois mergulhadores desaparecidos. Se preferir, essa frase pode sair sem prejuízo do resto.

## Marcadores que faltam preencher
- `{{IMG_HERO}}`: endereço hospedado da foto principal. Aparece no `foto-principal.url`, na abertura do corpo, na figura do mapa e no JSON-LD, nas 4 línguas.
- `{{ASSET_ID_HERO}}`: id do asset, no `foto-principal.fileId`.

## Como criar (quando o Alberto aprovar)
1. Enviar a foto escolhida como asset e substituir os dois marcadores.
2. `create_collection_items` com o item PT: `cmsLocaleIds` `["64deae2f4b5dc28b318084c2"]`, `isDraft: true`.
3. `create_collection_items` de novo, com o `id` do item criado e uma entrada por língua (EN, ES, FR), cada uma com o seu `fieldData` do rascunho.
4. Acrescentar o id novo no perfil de Cousteau (simetria).
5. Publicar primeiro só no subdomínio `was-mirror.webflow.io` e conferir `/destinations/great-blue-hole` nas 4 línguas.

## Números conferidos (com fonte no JSON)
| Dado | Valor | Fontes |
|---|---|---|
| Diâmetro | cerca de 300 m (318 m na Wikipédia) | Wikipédia, NASA |
| Profundidade | 124–125 m | Wikipédia, NASA |
| Idade das estalactites | 153 mil, 66 mil, 60 mil e 15 mil anos | Wikipédia |
| Cousteau e a Calypso | 1971 | Wikipédia, Smithsonian |
| Expedição dos submarinos | 27/11 a 13/12/2018; sulfeto de hidrogênio a ~90 m; garrafas plásticas; restos de 2 mergulhadores | IFLScience, Weather.com, Wikipédia |
| UNESCO | inscrito em 1996; na lista em perigo de 2009 a 2018 (saiu em 26/6/2018) | UNESCO |
| Monumento Natural Blue Hole | 1996, 414 ha, co-gestão da Belize Audubon Society; Half Moon Caye em 1982 | Wikipédia (áreas protegidas de Belize) |
| Testemunho de sedimentos | 30 m, tirado em 2022, 5.700 anos de tempestades; publicado em 2025 | Univ. Frankfurt, ScienceDaily |
| Mergulho | até ~40 m, ~8 min de fundo; travessia de 2 a 3 h; melhor época de abril a junho | Dive Planner Pro, Dive the World, AAA |
| Taxas | US$ 30 (Blue Hole) + US$ 10 (Half Moon Caye) = US$ 40 em dinheiro; passeio ~US$ 300 | belizing.com, Matador |

## Atualização de 13/12/2026, 14:50 UTC: tentativa de criar no Webflow
- O Alberto aprovou criar o item e publicá-lo no espelho.
- **A criação foi bloqueada pela checagem de permissões desta sessão.** Por isso, nada foi criado nem alterado no Webflow:
  - nenhum item novo;
  - o Canal do Panamá não mudou;
  - o perfil de Cousteau não mudou.
- O arquivo `great-blue-hole-para-criar.json` é o rascunho final pronto para enviar, sem marcadores:
  - a foto principal vai por URL da NASA: `https://assets.science.nasa.gov/dynamicimage/assets/science/esd/eo/images/imagerecords/37000/37741/greatbluehole_ali_2009083_lrg.jpg?w=1600`, que o Webflow baixa sozinho;
  - a legenda diz "Imagem: NASA Earth Observatory (Jesse Allen, EO-1/ALI), domínio público", nas 4 línguas;
  - a frase sobre os restos dos dois mergulhadores em 2018 foi mantida.
- Depois de criar o item, troque no `corpo` das 4 línguas a URL da NASA pela URL hospedada no Webflow, lida de `foto-principal.url`.

### Valores atuais, guardados antes de qualquer mudança
- **Canal do Panamá** (`6b097e9384c76d636ba9f2bc`): `continente` = `238e0940e5cb58e657aef7cd81ef2c80` (América do Norte) nas 4 línguas (PT, EN, ES, FR). O item está publicado (`isDraft` false).
- **Jacques Cousteau** (`6b0855d83bc97bf13e5cef36`, coleção `6b0837c0a87db1ef502abe95`): `lugares-por-onde-passou` = `["6b08561cb5c58cdaf4ca77e9", "6b0864fb1b89e1888a781837"]`, igual nas 4 línguas.

### Como desfazer (quando as mudanças forem feitas)
- **Item novo:** passe-o para rascunho com `isDraft: true` ou `unpublish_collection_items`. Nunca apague.
- **Canal do Panamá:** volte o `continente` para `238e0940e5cb58e657aef7cd81ef2c80` nas 4 línguas.
- **Cousteau:** volte `lugares-por-onde-passou` para a lista acima nas 4 línguas.

## 13/12 ~11:58 — Great Blue Hole criado (Destinos)
- Item 6b1eb0e36af55e2e70bdd0ad, slug great-blue-hole, PT/EN/ES/FR, continente América Central, foto NASA hospedada (fileId 6b1eb0e36af55e2e70bdd0a7), explorador Cousteau.
- Cousteau (6b0855d83bc97bf13e5cef36) lugares-por-onde-passou: + 6b1eb0e36af55e2e70bdd0ad nos 4 idiomas.
- Canal do Panamá (6b097e9384c76d636ba9f2bc): continente 238e… → b1781d… (América Central) nos 4 idiomas.
- Como desfazer: arquivar (não apagar) o item 6b1eb0e3…; voltar Cousteau para ["6b08561cb5c58cdaf4ca77e9","6b0864fb1b89e1888a781837"]; voltar Panamá para 238e0940e5cb58e657aef7cd81ef2c80; publicar só no espelho.
