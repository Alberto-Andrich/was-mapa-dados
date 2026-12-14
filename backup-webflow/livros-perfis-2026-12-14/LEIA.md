# Livros x perfis (14/12/2026)

Levantamento: rota só leitura `/v1/cms/cruzamento-livros-1.json` no Worker (194 perfis, 462 livros).

## Antes (campo livros-para-ler, ids)
- igor-bely (6b1ef28b324727c95a9bd9ca): []
- joshua-slocum (6b1ee6060c40ff8c33c537a9): []
- lincoln-ellsworth (6b1ee40460a1d8f8ab33cf42): []
- theodore-roosevelt (6b1ee3ebb4379c287c356202): []
- beto-pandiani (6b1ef1d1308ef738e3eb5076): []
- peter-wilhelm-lund (6b0ee826d0163682e4abc635): [6b0a47e8e377098aa980bc9c, 6b1675564b69e5480aa95e21, 6b1675564b69e5480aa95e26, 6b1675564b69e5480aa95e2b]
- reinhold-messner (6b085617e3b88aa27655d351): [6b08f1dc82d1b844b062d19b, 6b1646883d7daba106716ec4, 6b1646883d7daba106716ec9, 6b1646883d7daba106716ece]
- roald-amundsen (6b08555bee972e8c3d5d72fa): [6b08f184bf58867388dbfa42, 6b08f184bf58867388dbfa52, 6b0a48e5c9436c3d37c3560e, 6b0a5079b81631e268d52de3]

## Feito
- igor-bely + rota-polar (6b094a85ca36de6a16e09a76), atlantico-travessias (6b08f258d77963cbf4c77171)
- joshua-slocum + sozinho-ao-redor-do-mundo (6b08f184bf58867388dbfa6a)
- lincoln-ellsworth + first-crossing-of-the-polar-sea (6b15d50b92dc793d132d665f)
- theodore-roosevelt + through-the-brazilian-wilderness (6b08f1dc82d1b844b062d1cf)

Desfazer: voltar o campo livros-para-ler de cada perfil para a lista "Antes" e publicar só o espelho.
Relatório: dev/livros-perfis-2026-12-14.md

## 14/12 10h45–11h00
- beto-pandiani + 9 livros dele (antes: []).
- peter-wilhelm-lund + lagoa-santa-warming; reinhold-messner + walter-bonatti...; roald-amundsen + first-crossing-of-the-polar-sea (antes: listas acima).
- Henri Guillaumet: nada a fazer; Terra dos homens (dedicado a ele, cap. II conta o acidente nos Andes) já estava ligado.

## 14/12 19h15 — Livros do Langsdorff na Biblioteca
- Criados 6 livros (4 idiomas), ids em langsdorff-livros-ids.json: Bemerkungen (de* en, inclui a edição inglesa), Plantes recueillies, Os diários de Langsdorff, Viajando com Langsdorff, Expedição Langsdorff ao Brasil (iconografia), Komissarov 1975. Gerador: ferramentas/livros/langsdorff_livros.py.
- Explorador barao-de-langsdorff (6b204fcd4e42b160c252e5f1): livros-para-ler = 6 novos + Florence (6b16e519629c143627b3f33b), 4 idiomas. Antes estava vazio.
- Publicado só o subdomínio. A seção "Para ler" do perfil mostra 4 dos 7 (limite do modelo).
- Desfazer: pôr os 6 livros em rascunho (isDraft) e limpar livros-para-ler; publicar o subdomínio. Não apagar.
