# Relatório: crédito "/WAS" (24/12/2026)
Feito sem abrir o site e sem ler o CMS vivo. As contagens vêm dos backups e filas do repo, que não cobrem todos os itens: o número final sai do modo teste do workflow. Nada foi gravado nem publicado.

## O que os backups mostram
- CMS, regra simples: 20 trocas em 8 itens-língua (perfil do Alexandre Socci 16, perfil do Alberto 4).
- CMS, também com PADRONIZAR=sim: 84 trocas em 24 itens-língua, mais as galerias.
- CMS, também com OUTRA=somar: 168 trocas em 32 itens-língua, mais as galerias.
- Galerias: 18 galerias do backup de 15/12 já dizem "Nome / WAS", com espaços, no campo `copyright`. Só mudam com PADRONIZAR=sim.
- Reportagens (/world/polar-route, /world/world-by-land e outras) são páginas fixas do Webflow, fora do CMS. O programa não as alcança.

### Contagem por lugar, classe e pessoa
Um crédito com duas pessoas conta uma vez para cada uma. As classes estão explicadas em `regra.py`.

| onde | classe | por pessoa |
|---|---|---|
| CMS: Destinos | ja-tem | Alberto Andrich: 24 |
| CMS: Destinos | foto-de | Alberto Andrich: 1 |
| CMS: Perfis de aventureiros | somar | Alberto Andrich: 4; Alexandre Socci: 16 |
| CMS: Perfis de aventureiros | ja-tem | Alberto Andrich: 32 |
| CMS: Perfis de aventureiros | ja-tem-outra-forma | Alberto Andrich: 12; Arthur Simões: 16 |
| CMS: Perfis de aventureiros | outra-entidade | Alexandre Socci: 28; Igor Bely: 40; Michelle Weiss: 16; Roy Rudnick: 16 |
| CMS: Perfis de aventureiros | arquivo | Alexandre Socci: 16; Michelle Weiss: 4; Roy Rudnick: 4 |
| CMS: Perfis de aventureiros | imagem | Alberto Andrich: 16 |
| CMS: Perfis de aventureiros | foto-de | Alberto Andrich: 3; Arthur Simões: 3; Michelle Weiss: 3; Roy Rudnick: 3 |
| CMS: Grandes exploradores | ja-tem | Alberto Andrich: 8 |
| CMS: Grandes exploradores | foto-de | Igor Bely: 3 |
| CMS: Livros | foto-de | Alberto Andrich: 1; Alexandre Socci: 1; Igor Bely: 1 |
| CMS: Galerias (backup de 15/12) | ja-tem | Alberto Andrich: 28; Alexandre Socci: 8; Arthur Simões: 8; Michelle Weiss: 12; Roy Rudnick: 12; Ruver Bandeira: 4; Valter Patrial: 12 |
| CMS: Galerias (backup de 15/12) | imagem | Alberto Andrich: 2 |
| v1/legendas/wascredcards-12.json | somar | Alexandre Socci: 3; Arthur Simões: 2; Valter Patrial: 3 |
| v1/legendas/wascredcards-12.json | ja-tem | Alberto Andrich: 35 |
| v1/legendas/wascredcards-12.json | outra-entidade | Alexandre Socci: 2; Igor Bely: 18 |
| v1/legendas/waslegendas-1.0.25.js | outra-entidade | Michelle Weiss: 4; Roy Rudnick: 4 |
| v1/legendas/waslegendas-1.0.25.js | imagem | Alberto Andrich: 4 |
| v1/home/wasreportagenshome-1.1.9.js | somar | Alexandre Socci: 3 |
| v1/home/wasreportagenshome-1.1.9.js | outra-entidade | Igor Bely: 3; Michelle Weiss: 4; Roy Rudnick: 4 |
| v1/home/wasreportagenshome-1.1.9.js | imagem | Alberto Andrich: 4 |
| v1/home/wasreportagenshome-1.1.9.js | foto-de | Alexandre Socci: 4 |
| v1/destinos/wasdestav-dados-2.json | ja-tem | Alberto Andrich: 12 |
| v1/sugestoes/wassugestoes03.json | ja-tem | Alberto Andrich: 12 |
| v1/sugestoes/wassugestoes03.json | foto-de | Alexandre Socci: 4 |
| v1/exploradores/cat/oceanos-e-navegacao.json | ja-tem | Alberto Andrich: 4 |
| v1/exploradores/cat/oceanos-e-navegacao.json | depois | Igor Bely: 4 |
| v1/mapa-aventura/exploradores/exploradores-2-*.json | ja-tem | Alberto Andrich: 4 |
| v1/mapa-aventura/guias/fotos/*-2.json | ja-tem | Alberto Andrich: 20 |
| v1/linha-do-tempo/linha-do-tempo-detalhes.json | ja-tem | Alberto Andrich: 6 |
| v1/linha-do-tempo/linha-do-tempo-detalhes.json | outra-entidade | Igor Bely: 1; Michelle Weiss: 2; Roy Rudnick: 2 |
| v1/livros/wasmos47.json | ja-tem | Alexandre Socci: 8 |
| v1/livros/wasmos47.json | outra-entidade | Alexandre Socci: 5; Arthur Simões: 4; Igor Bely: 9; Michelle Weiss: 30; Roy Rudnick: 30 |
| v1/livros/wasmos6.json | outra-entidade | Alexandre Socci: 4; Arthur Simões: 3; Igor Bely: 7; Michelle Weiss: 15; Roy Rudnick: 15 |
| v1/site/wasmosaico-1.0.5.js | ja-tem | Alberto Andrich: 22; Alexandre Socci: 14; Arthur Simões: 5; Igor Bely: 1; Michelle Weiss: 11; Roy Rudnick: 11; Valter Patrial: 1 |
| v1/busca/indice.json | foto-de | Alberto Andrich: 4; Alexandre Socci: 5; Igor Bely: 5 |
| v1/teaser/teaser-3.1.13.js | ja-tem | Alberto Andrich: 25; Alexandre Socci: 12; Michelle Weiss: 10; Roy Rudnick: 10; Ruver Bandeira: 5; Valter Patrial: 6 |
| v1/teaser/teaser-3.1.13.js | outra-entidade | Igor Bely: 4; Michelle Weiss: 4; Roy Rudnick: 4 |
| v1/teaser/teaser-3.1.13.js | imagem | Alberto Andrich: 4 |
| i18n/legendas (reportagens fixas, traduções) | ja-tem | Alberto Andrich: 16 |
| i18n/legendas (reportagens fixas, traduções) | outra-entidade | Alexandre Socci: 12; Igor Bely: 46; Michelle Weiss: 96; Roy Rudnick: 96 |

A linha "depois" (Igor Bely em `oceanos-e-navegacao.json`) é legenda que começa pelo nome dele, não crédito.

## Antes e depois
| antes | depois | quando |
|---|---|---|
| O veleiro da expedição ao lado de um iceberg, em Svalbard. Foto: Alexandre Socci. | ... Foto: Alexandre Socci/WAS. | sempre |
| Svalbard, © Alexandre Socci (reportagem O Salto) | Svalbard, © Alexandre Socci/WAS (reportagem O Salto) | sempre |
| galerias, Alberto Andrich; Brejões, quadro do filme | galerias, Alberto Andrich/WAS; Brejões, quadro do filme | sempre |
| Foto: Alberto Andrich / WAS, março de 2013. | Foto: Alberto Andrich/WAS, março de 2013. | PADRONIZAR=sim |
| Foto: Alberto Andrich / World Adventure Society. | Foto: Alberto Andrich/WAS. | PADRONIZAR=sim |
| Foto: Igor Bely / Rota Polar. | Foto: Igor Bely/WAS / Rota Polar. | OUTRA=somar |

## Créditos que já trazem outro projeto
| crédito de hoje | forma proposta | onde |
|---|---|---|
| Igor Bely / Rota Polar | Igor Bely/WAS / Rota Polar | perfis de Igor e de Beto Pandiani, reportagem da Rota Polar, home, cards, linha do tempo |
| Igor Belly / Rota Polar | Igor Bely/WAS / Rota Polar (corrige também o nome) | teaser, livros, cards |
| Alexandre Socci / Rota Polar | Alexandre Socci/WAS / Rota Polar | perfil dele, reportagem, livros, cards |
| Alexandre Socci / Green Pixel | Alexandre Socci/WAS / Green Pixel | perfil da Karina Oliani, cards |
| Roy Rudnick e Michelle Weiss / Mundo por Terra, uso autorizado | Roy Rudnick e Michelle Weiss/WAS / Mundo por Terra, uso autorizado | perfil deles, reportagem, home, linha do tempo, livros, teaser |
| Arthur Simões / O Mundo ao Lado | Arthur Simões/WAS / O Mundo ao Lado | capa do livro dele |

A forma mantém o parceiro e o "uso autorizado". O programa não corrige "Belly"; nos corpos do CMS dos backups essa grafia não aparece.

## Dúvidas para o Alberto
1. Padronizar tudo em "Nome/WAS"? Recomendo sim: sem isso ficam três formas no ar.
2. Somar "/WAS" quando já há outro projeto? As fotos com "uso autorizado" e as da Green Pixel podem ter dono fora da WAS; convém o Alberto confirmar antes.
3. "Foto: Alberto Andrich (acervo WAS)" e "Foto: Arthur Simões, acervo WAS" (28 casos): ficam como estão, porque já citam a WAS.
4. "Foto: arquivo de Alexandre Socci": fica, porque o autor pode ser outro.
5. Na página de galeria, o "Por Nome" vem do campo de autor, não de crédito escrito: fica.

## Arquivos de v1/ que pedem versão nova (não editados)
"Chamado por" é o que o repo mostra; o carregamento nas páginas do Webflow não foi conferido.

| arquivo | o que muda | chamado por |
|---|---|---|
| `legendas/wascredcards-12.json` | 8 nomes sozinhos (Socci 3, Patrial 3, Arthur 2), "World Adventure Society", outro projeto e 1 "Belly" | `legendas/waslegendas-1.0.24.js` e `1.0.25.js`: pede versão nova do script também |
| `home/wasreportagenshome-1.1.9.js` | "Foto: Alexandre Socci." e outro projeto | script da home |
| `teaser/teaser-3.1.13.js` | Arthur Simões e Igor Bely sozinhos, ainda sem "/WAS"; "Igor Belly / Rota Polar"; Mundo por Terra | cabeçalho do teaser (`ferramentas/teaser/head-3.1.13.html`) |
| `legendas/waslegendas-1.0.25.js` | Mundo por Terra | páginas com legendas |
| `livros/wasmos47.json` | "/ WAS", outro projeto, 9 "Belly" | `livros/wasmosaicolivros-1.2.48.js`, que é chamado por `perfil-livros-1.0.2`, `perfil-livros-explorador-1.0.2`, `reportagem-livros-1.0.1` e `biblioteca/bib-complemento-1.0.1` |
| `livros/wasmos6.json` | outro projeto, 7 "Belly" | `livros/wasmosaicolivros-1.2.4.js`, chamado por `home/livros-home-1.0.1.js` e pelo rodapé da home |
| `site/wasmosaico-1.0.5.js` | só "/ WAS" (padronizar) e 1 "Belly" | home |
| `destinos/wasdestav-dados-2.json` | só padronizar | `destinos/wasdestav-1.0.2.js` |
| `sugestoes/wassugestoes03.json` | padronizar e 4 "Belly" | `sugestoes/wascontinue-1.1.3.js` |
| `linha-do-tempo/linha-do-tempo-detalhes.json` | padronizar e outro projeto | `linha-do-tempo-1.10.0.js` (o francês usa chave feita do texto em português: conferir) |
| `exploradores/cat/oceanos-e-navegacao.json` | só padronizar | `categorias-exploradores-1.0.0.js` e `catgaleria-1.0.0.js`; gerado por `gerar_cat.py` a partir da base |
| `mapa-aventura/exploradores/exploradores-2-*.json` | só padronizar | mapa v99; gerado do CMS, basta gerar de novo depois da troca |
| `mapa-aventura/guias/fotos/*-2.json` | só padronizar | mapa v99; idem (`gerar_guias.py`) |

Sem crédito de foto para mudar: busca, mini-mapas, rotas, expedições, globo.

## Cuidado com as reportagens fixas
`waslegendas` acha a tradução por uma chave calculada do texto inteiro da legenda em português, com o crédito dentro. Mudar o crédito no Webflow sem refazer `i18n/legendas/<página>.json` deixa a legenda em português nas versões en, es e fr. As duas trocas têm de ir juntas, com as chaves novas somadas às antigas.

## Próximos passos
1. Rodar o workflow em modo teste e ler o relatório do CMS vivo.
2. Alberto responde às dúvidas 1 e 2.
3. Gravar, publicar só o espelho e conferir por amostra.
4. Gerar de novo os JSON do mapa e das categorias; fazer as versões novas de v1/; por último, as reportagens fixas com as chaves de tradução.
