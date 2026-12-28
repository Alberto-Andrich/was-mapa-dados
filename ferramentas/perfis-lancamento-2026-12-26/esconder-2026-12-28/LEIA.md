# Esconder 8 perfis no lançamento (28/12/2026)
**Pronto, nada aplicado.** Saem: Alcides e Tatiana, Allan Piccinin, Alvanir "Jornada", Carolina Schrappe, Fernando Barros, Gustavo Ziller, Liz Parkinson, Madhusudan "Deepak" Patidar. Continuam como estão: os 3 já escondidos e os desvios de Igor Bely e Beto Pandiani em Grandes exploradores. Ficam 25 perfis.

**Não copiar o `porteiro-novo.js` que `esconder.py` gera.** O programa é de 26/12 e apagaria do porteiro a ficha escondida em 27/12, `FAMILIAS_FORA` (staff e parceiros) e dois comentários. O desta pasta foi feito à mão: o porteiro de hoje mais 8 linhas. O resto do programa (`v1/`, busca, ids) segue certo e foi usado aqui.

## Aplicar
1. **Subir `v1-novos/` para `v1/`** (10 arquivos, nenhum existe ainda) e esperar 200 nos `.json`.
2. **Porteiro.** `sha256sum worker/porteiro.js` começa por `8873da20e1fbd7e5`? Copiar `porteiro-novo.js` por cima. Mudou? Pôr só as 8 linhas de `porteiro-trecho.js` depois da linha de `max-fercondini`.
3. **Ligador:** `python3 -B ferramentas/perfis-lancamento-2026-12-26/esconder-2026-12-28/ligador.py tirar`. Sem isto, "Alcides e Tatiana" escrito num texto ainda vira link.
4. **Scripts no Webflow.** Antes, confirmar que a versão registrada é a da coluna "Sai" (daqui só vi que é a mais alta de `v1/`):

| Script | Onde | Sai | Entra | integrity |
|---|---|---|---|---|
| wascontinue | modelos Aventureiros e Grandes exploradores | 1.1.9 | `v1/sugestoes/wascontinue-1.1.10.js` | `sha384-V/S4a5XZIf+goQjEktdqYH/xO1AblzDLx4tSxu8LoIR5RGAnFxBjUF/bCm1FBXnL` |
| wasdestav | modelo Destinos | 1.0.7 | `v1/destinos/wasdestav-1.0.8.js` | `sha384-Xrf//o7NlSWcqN77lnA1YdwI5f2JbpNgiEv4o60i4neHnAEDDEwBmPqiYzBbPlCs` |
| página /lives, pt | /lives | 1.7.0 | `v1/lives/pagina-1.7.1-pt.js` | `sha384-Qy4w28o3+GbzMeh7+H34v8AxFUxPfzwOu9RdC0INKCjWhGBjQ/LHivTFg9c5+HpP` |
| página /lives, en | /en/lives | 1.7.0 | `v1/lives/pagina-1.7.1-en.js` | `sha384-7uQdaFCv1wadfmYOXFPFmcQpujCF7Xx4UESyeC+TQaDxDEu2uZzd/Gim1oA9J8jV` |
| página /lives, es | /es/lives | 1.7.0 | `v1/lives/pagina-1.7.1-es.js` | `sha384-XBLB4IkKT06gphUyTe2JmpacmzHbBUcLXuU+hzt2S4S8Ua8GM4KvSRkGwudUWp5u` |
| página /lives, fr | /fr/lives | 1.7.0 | `v1/lives/pagina-1.7.1-fr.js` | `sha384-AI+elNFatv+iSG5osWjEDjBveZbAI7BVMJfwaYhUwLTGwqA6xp3q78o9I+kRH6ca` |

   Os arquivos que eles chamam estão em `versoes.json`. Em `/lives` só some o botão "Perfil no portal" de Fernando Barros e de Carolina Schrappe; as conversas ficam.
5. **CMS**, coleção Aventureiros `64deae254b5dc28b3180428d`, nas 4 línguas: `unpublish_collection_items`, depois `isDraft: true` e `publicar: false`. Só o rascunho não tira do ar. **Nunca** `publish_collection_items` nem `gravar.py` nestes itens.

| Perfil | Item |
|---|---|
| alcides-falanghe-e-tatiana-zanardi | `64deae264b5dc28b31804768` |
| allan-piccinin | `64deae264b5dc28b318047da` |
| alvanir-jornada-oliveira | `64deae264b5dc28b31804736` |
| carolina-schrappe | `64deae264b5dc28b318047a5` |
| fernando-barros | `64deae264b5dc28b3180479c` |
| gustavo-ziller | `64deae264b5dc28b318046d0` |
| liz-parkinson | `64deae264b5dc28b31804777` |
| madhusudan-deepak-patidar | `64deae264b5dc28b3180478c` |

   Línguas: pt `64deae2f4b5dc28b318084c2`, en `6b084c5316d65d07bf2c66dc`, es `6b084c5316d65d07bf2c66dd`, fr `6b0db0cbbd280a2da6c9d11f`. O mesmo em `cms-rascunho.json`.
6. **Busca:** trocar a linha `EXCL` de `ferramentas/busca/gerar_indice.py` pela de `busca-trecho.txt` (manter o comentário do fim) e rodar o fluxo "Índice da busca". Até lá a busca ainda mostra os 8, e o clique desvia.
7. **Publicar no espelho, conferir, publicar no oficial.** Conferir por amostragem: um dos 8 nas 4 línguas (desvia), Ruver Bandeira, Aconcágua, Denali, /lives, a lista de Exploradores e aventureiros e a busca por "Piccinin". Claro, escuro e celular.

## Desfazer
- **Todos:** `isDraft: false`, `publicar: true` e publicar os 8 itens; apagar as 8 linhas do porteiro; `ligador.py repor`; voltar os scripts à coluna "Sai"; voltar a linha `EXCL`; publicar e refazer o índice.
- **Só um:** o mesmo para o item, a linha do porteiro e a da busca. Para os cartões: `esconder.py --saida /tmp/x` com a lista inteira **sem ele**, rodado antes de apagar a linha do porteiro (é por ela que o programa sabe quem volta), e usar só o `v1-novos/` que sair. Alcides e Tatiana: também o ligador. Fernando e Carolina: `/lives` só volta ao botão com versão nova, ou com a 1.7.0 se os dois voltarem.

## Onde ainda aparecem
| Lugar | O que há | Situação |
|---|---|---|
| Rotas do mapa, home, menu, linha do tempo, destaques, desenhos | nada nos arquivos de `v1/`. "Parkinson" ali é Sydney Parkinson, artista de James Cook | nada a fazer |
| Perfil de Ruver Bandeira | cartões de Allan e de Alcides e Tatiana | o porteiro tira |
| "Continue a aventura" | 17 trocas em 15 páginas, automáticas | feito; tabela em `LUGARES.md` |
| Mini-mapas, laços, livros dos 8 | dados dentro dos arquivos | só abrem na página deles |
| `v1/painel/nomes-1.0.0.json` | nomes no painel de visitas | interno, fica |
| **Páginas de autor** `/autores/`: allan-piccinin, alvanir-jornada-oliveira, fernando-barros, tatiana-zanardi | página própria, com texto sobre a pessoa | **continuam no ar: decidir** |
| Histórico: 3 encontros Adventure Crossroads, PADI 2016, Sete Cumes na Índia, boulder na Índia, treinamento no Nepal | só o nome, sem link | fica |
| História "Vestidos e Tubarões" | nome de Liz Parkinson, sem link | fica |
| Páginas fixas do Webflow (Quem somos, Onde estamos) | não há cópia de todas | se houver link no HTML, o porteiro o tira; olhar |

**Guias de destino**
- Ficam **sem cartão da WAS**: Denali, Monte Elbrus, Serra dos Órgãos.
- Ficam com menos: Aconcágua (Waldemar, Alberto), Alasca (Marco Brotto, Roy e Michelle), Fernando de Noronha (Cristian), Galápagos (Cristian, Marcio), Kilimanjaro (Mike), Everest (Waldemar), Sagarmatha (Waldemar, Mike), Maciço Vinson (Waldemar).

## Testes (sem rede, sem tocar no site)
| Teste | Resultado |
|---|---|
| `testes/teste.py` nesta pasta (porteiro, cartões e guias num navegador) | porteiro 8.490 certos, 0 falhas; o resto 226 e 0. Nenhuma página perde cartão em "Continue a aventura" |
| Ensaio 1, virada | 2.539 e 0 |
| Ensaio 2, cópia e teaser | 82 e 0 |
| Ensaio 3, Webflow ruim | 14 e 0 |
| Ensaio 4, escondidas e desvios | 5.252 e **1**: a busca de hoje ainda oferece os 8 (4 línguas, 32 endereços). Com o índice já sem eles e os 8 na lista das retidas: 5.829 e 0 |
| Ensaio 5, remendos | 55 e 0 |
| `seo_teste.mjs` | 2.487 e 10. Duas já falham com o porteiro de hoje; as outras 8 são os 8 perfis, que o teste espera abertos |
| `testes/lives_teste.py` (navegador, 4 línguas) | 45 conversas antes e depois; saem só os 2 botões |
| `ligador.py` tirar e repor, numa cópia | volta igual |

O mapa do site perde 32 endereços: os 8 nas 4 línguas.

**Não testado:** CMS, espelho, oficial, temas claro e escuro nas páginas reais, fluxo da busca. As cópias do CMS no repositório não trazem o perfil de Gustavo Ziller em português: ler o item antes de gravar.
