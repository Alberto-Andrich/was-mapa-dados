# Perfis e galerias: três defeitos (26/12/2026, 15h)
**Nada foi aplicado nem publicado.** Espelho visto pelo navegador da nuvem: 6 páginas (thiago-salles en, tiago-santa-ritta en, allan-piccinin en, richard-byrd, galerias antarctica e nordeste-da-groenlandia en), a 1920; thiago também a 1040.

## Arquivos novos
| Arquivo | Entra no lugar de | integrity |
|---|---|---|
| `v1/ajustes/ajustes-1.0.52.js` | 1.0.50 (inclui a 1.0.51, nunca aplicada) | `sha384-2GbltgmnoupWvQeOvJ/zC99ZvbmF5ZrM8RPc6jBqiKaR0AVST9+Q92P+Zu9RlSSQ` |
| `v1/tema/tema-1.1.39.js` | 1.1.38 (só troca o ajustes) | `sha384-K/+Luzo5gVwFCEBFiUzyRrSwBgbfMv/noGIQLm8nSrNzNKE5PTN9r/IBwWgDXlaj` |

`wascontinue` fica na 1.1.4: não é ele que põe a faixa no topo.

## (a) Faixa "Continue" acima do perfil: causa provada
- `wascontinue-1.1.4.js` não acha a âncora e põe a faixa dentro do rodapé. Depois `ajustes` (função `passo`, "Continue vem antes de Outros exploradores") a leva para antes de `.cpg-explorers-section`. Em perfil sem corpo, o retrato e o nome estão DENTRO dessa seção, então a faixa sobe acima do perfil.
- Prova: em tiago-santa-ritta a faixa foi vista embaixo ao abrir e no topo 4 s depois. O teste local repete isso.
- **Quais:** visto em thiago-salles e tiago-santa-ritta. Pelos dados, os 6 perfis de corpo vazio: também bruno-vargas, marlon-macarini, sabrina-marmirolli-paschoal, vicente-albanez (não abertos). Allan, com corpo, tem a ordem normal.
- **Atenção:** esses 6 foram despublicados em 14/12 por ordem do Alberto (`backup-webflow/aventureiros-rascunho-2026-12-14/LEIA.md`), e `ferramentas/seo-2026-12-26/ENDERECOS.md` os desvia no oficial. A versão em inglês de pelo menos 2 ainda abre no espelho. Conferir no Webflow se as versões en/es/fr continuam publicadas; despublicá-las resolve a origem.
- **Título desalinhado:** o ajustes alarga os cartões, mas o título fica na coluna de 820 px. Vale também para Grandes exploradores (visto em richard-byrd).
- **Subtítulo claro:** o tema ignora o que está no rodapé e marca como já visto; a faixa sai de lá com a cor do escuro (#aeb8c3). No teste, contraste 1,6 a 1,8. Em richard-byrd, onde a faixa não passa pelo rodapé, está legível.
- **Correção:** se há perfil visível dentro da seção, a faixa vai logo depois da seção inteira (nesse caso, depois de "Outros exploradores"). Nos outros perfis a ordem não muda. Título na largura dos cartões a partir de 768. Subtítulo #4a5361 no claro (6,1).

## (b) Nomes brancos nas galerias: defeito confirmado, causa SUSPEITA
- Visto em antarctica e em nordeste-da-groenlandia: é do modelo, vale para as galerias que têm esse bloco. O rótulo "Exploradores que passaram por aqui" também sai fraco.
- Quem monta: o modelo "Galerias de Fotos" do Webflow (elemento 840112e3-08bd-baca-fb42-1891bd819859 é o título do bloco). Nenhum script nosso escreve a faixa.
- Suspeita: uma cor branca com `!important` no estilo do modelo ganha da cor do tema. Esse CSS não está no repo; não deu para provar.
- **Correção** (só em /galerias/ e só no claro): nomes #1a1d21, rótulo #4a5361, nome vermelho #a3180f ao passar o mouse. O melhor conserto definitivo é tirar o branco do estilo no modelo.

## (c) Nome fora do cartão: causa provada
- Seis cartões dividem uma seção que tem mais ou menos a largura do título (uns 670 px em thiago, a 1920): cada um fica com uns 98 px, e "Fercondini" em 20 px mede uns 110.
- Não é só ali: "Madhusudan" (tiago), "Falanghe" e "Fernando" (allan) também passam.
- **Correção:** a letra diminui, igual na lista toda, até a palavra mais comprida caber (mínimo 11 px). Nada cortado. Com cartões de 98 px e "Madhusudan" na lista, deu 13,5 px. Se ficar pequena demais, o caminho é alargar a seção no Webflow.

## Teste local
`node teste/teste.js`: página simulada, scripts reais, claro e escuro, 390, 768, 1400 e 1920; perfil sem corpo, perfil com corpo e galeria. Versão nova: 0 falhas em 24 casos. A antiga repete os defeitos. **Limite:** o CSS do Webflow é imitado; a regra branca da galeria é suposta. Imagens em `teste/`.

## Aplicar
1. Publicar os dois arquivos no Worker. Conferir antes que ninguém mais criou `tema-1.1.39`.
2. Head do site no Webflow: trocar `tema-1.1.38.js` por `tema-1.1.39.js`; se a linha tiver integrity, usar o de cima. Conferir qual versão está lá: um backup de 26/12 ainda mostra a 1.1.37. É o tema que chama o ajustes (linha 647 da 1.1.38; linha 648 da 1.1.39).
3. Publicar só no espelho e ver, no claro e no escuro: thiago-salles en, allan-piccinin en, richard-byrd e antarctica.

## Desfazer
Voltar o head para `tema-1.1.38.js` (ou a que estava lá) e publicar.

## Não testado
Os arquivos novos no espelho; 390, 768 e 1400 no espelho; as outras galerias e os outros 4 perfis vazios; o visual real das letras menores.
