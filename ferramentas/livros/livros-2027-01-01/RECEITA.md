# Receita das fichas de livro (levantada em 1/1/2027)
Coleção `64deae254b5dc28b318043cb`. Modelos: `ferramentas/livros/livros_lancamento_2026_12_24.py` (20 livros, já no ar) e `ferramentas/exploradores-serpa-capelo-ivens-2026-12-28/livros/` (3 fichas prontas que **não** estão no índice).
`w78-livros.json` e `w78-guidon-livros.json` não criam livros: só ligam 3 livros à exploradora Niède Guidon.

## Línguas (cmsLocaleId)
pt `64deae2f4b5dc28b318084c2` · en `6b084c5316d65d07bf2c66dc` · es `6b084c5316d65d07bf2c66dd` · fr `6b0db0cbbd280a2da6c9d11f`

## Campos de uma ficha nova (slugs da API)
| Campo | O que leva |
|---|---|
| name, slug | título original, igual nas 4 línguas; slug sem acento |
| publicar | true |
| nome-completo | título com subtítulo |
| autor-es, ano | autor; ano da 1ª edição, em texto |
| indicado-por | "WAS" |
| estante | id (tabela abaixo) |
| por-que-ler | 1 ou 2 frases, até 200 sinais; serve de descrição de busca |
| edicao-em-portugues | línguas em que existe edição; `*` marca a original. Ex.: `en* pt es fr` |
| editora-no-brasil | editora brasileira, só se houver |
| analise | HTML `<p>`. Leva de 24/12: 393 a 598 sinais (média 480), um parágrafo |
| atividades | traduzido (navegação, expedição, expedição polar, montanhismo, trekking); opcional |
| exploradores-ligados, link-do-card | opcionais: ids de exploradores; caminho interno sem prefixo de língua |
| ordem-na-estante | próxima ordem livre, a ler na API na hora de gravar |
| tem-capa-do-livro | false |
| foto-de-compartilhamento-worker, creditos-do-mosaico, credito-da-foto-do-card | foto livre servida pelo Worker, legenda e crédito |

ISBN e número de páginas **não têm campo** na coleção. O ISBN fica só na ferramenta, como conferência, e nas fontes.

## Estantes
Oceanos e navegação f0cf54daa593a122924fa1bde9d51f39 · Polos e gelo da2960730b78536beeea6994a04f43df · Montanhas b8aa2b5a1c74195e8f365637c432619e · Sertão e povos indígenas 9f21f68aefa99a1f2322fd7c8468c6b6 · Ciência e natureza 9061f0b28f49b7c76d8cc55fe1f12d42 · Desertos e grandes travessias cbc2c6ded2213135bd532655de6e64ca · Aviação 15c8e8d3e6624434e2e811519e37e284 · Autores da casa c42b7d7eccdca26bf7b78515294b40d2

## Capas e fotos
- Regra escrita da leva de 24/12: **nunca a capa**; foto livre do Wikimedia Commons (autor, lugar ou objeto), com autor e licença no crédito, servida fora do Webflow por `v1/leves-h` (workflow Fotos leves).
- Muitos livros antigos têm capa no site, mas não há no repositório registro de licença delas (`ferramentas/livros/povo-de-luzia/LEIA.md` diz isso de uma). O direito não está claro.
- Por isso, nestas 14 fichas a **capa fica pendente** e sugerimos foto livre. Livro com foto do Worker que ganhar capa depois precisa ter esse campo esvaziado.

## Passos para gravar
Os mesmos de `LEIA-lancamento-2026-12-24.md` (criar-pt, criar-linguas) e `FOTOS-FORA-DO-WEBFLOW.md` (passo 7).

## Avisos desta leva
- `wasidiomas-1.0.3.js` não conhece o código `ja` (Oku no Hosomichi): o selo sai "JA" sem o nome "japonês". Acrescentar a língua numa versão nova ou aceitar.
- `foto-de-compartilhamento-worker` com `FOTO:` no lugar do endereço: a foto ainda não está em `v1/leves-h` (Cabo Horn, Uluru, Fitz Roy) ou não foi achada (Relato de un náufrago, The Right Stuff).
- `ORDEM` e `ID:` devem ser trocados antes de gravar. Id já conhecido: edgard-roquette-pinto `6b3174602485a790e2958ed2`.
- A estante Ciência e natureza já passou de 100 livros; o script `bib-complemento` cuida dos que passam.
