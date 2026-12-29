# "A origem da vida: da primeira célula até nós": como publicar (28/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. Endereço: `/world/the-origin-of-life`, igual nas 4 línguas (mesmo caminho da reportagem anterior; o PLANO prevê `/knowledge/...`: se a coleção já existir, mudar `SLUG` e o `/world/` em `montar.py` antes de montar).
**Falta a leitura de um paleontólogo ou biólogo.** O aviso já está no pé de cada língua.

## Arquivos
| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json` |
| `fontes.json` | as 72 fontes. `lida`: "página aberta" (23) ou "trecho na busca" (49) |
| `FOTOS.txt` | as 10 fotos: arquivo no Commons, crédito, licença, chave |
| `publicar/` | corpo das 4 línguas, css, js. **Falta a `og-1.0.0.jpg`** (sai no passo 2) |
| `montagem/montar.py` | gera `publicar/`. `rotulos.py`: SEO, legendas, mapa, cartões, data. `info.py`: os 3 infográficos |
| `montagem/criar-pagina.json` | título, SEO, head, footer e línguas da página |
| `montagem/olha.py` | página simulada, com o tema de verdade |

## 1. Fotos (antes de tudo)
Nove das 10 ainda não existem na versão leve, inclusive a da capa. A de Burgess já tem a de 1600.
```
cat ferramentas/reportagens/origem-da-vida-2026-12-28/montagem/lista-leves.txt >> ferramentas/fotos-leves/commons-capas-2.txt
```
Subir e esperar o "Fotos leves" gerar `-1600` e `-800`.
**Olhar as nove com os próprios olhos:** o Commons não abriu daqui. Autor, licença e tamanho vieram da página de cada arquivo, pelo trecho que a busca mostra; as imagens não foram vistas. Conferir corte (`pos`, cabeça de Lynn Margulis e do esqueleto de Turkana), legenda e `alt` em `rotulos.py`. A do Buriolestes é uma reconstituição: ver se é digna. Foto que faltar no ar some sozinha, com a legenda; a da capa, não.

## 2. Montar de novo e copiar
Mudar `DATA` e `DIA` em `rotulos.py` para o dia da publicação.
```
python3 -B ferramentas/reportagens/origem-da-vida-2026-12-28/montagem/montar.py
mkdir -p v1/reportagens/origem-da-vida && cp ferramentas/reportagens/origem-da-vida-2026-12-28/publicar/* v1/reportagens/origem-da-vida/
```
Tem de dizer OK nas 4 línguas e **não** mostrar AVISO (aí a `og-1.0.0.jpg` foi criada). Subir e esperar o Worker. **Depois de subir, não reescrever:** mudar `VER` em `montar.py` e `olha.py`.

## 3. Página no Webflow
Copiar a de "Onde é o fim do mundo?" (`6b315ecd7763a844f1d0e099`), em rascunho, e usar `montagem/criar-pagina.json`: `criar`, `h1` (conferir o id do elemento na cópia), `head`, `footer` e `linguas`. O head e o footer da cópia têm de ser **trocados**, não somados. Não registrar mapa nem assinatura: já vêm no corpo.

## 4. Corpo no código da página (busca)
Em `worker/corpos.js`, dentro de `CORPOS`:
```
'/world/the-origin-of-life': ['was-origem-da-vida', '/v1/reportagens/origem-da-vida/corpo-1.1.0-']
```

## 5. Depois do ar
Menu "Conhecimento": trocar o "em breve" pelo endereço. "Índice da busca" com o endereço novo; data em `ferramentas/rss/datas.json`. Ligar com "Dos primeiros elementos às estrelas" nos dois sentidos quando as duas estiverem no ar, e com a reportagem das grandes extinções (capítulo 7 já faz a ponte, sem endereço).

## Desfazer
Página em rascunho e tirar a linha de `CORPOS`. Os arquivos podem ficar.

## Para o leitor da área olhar primeiro
1. **LUCA há 4,2 bilhões de anos** (4,09 a 4,33): estimativa por genes, de 2024. O texto diz que não há fóssil. Outros estudos dão idades menores.
2. **Pilbara:** 3,43 bilhões (Strelley Pool; a Nasa escreve 3,45) e 3,48 (Dresser). O texto diz "prováveis sinais". Isua, 3,7, fica em disputa.
3. **Oxigênio:** 2,48 bilhões (cromo, com amostras de Minas), 2,4 (data usual) e 2,8 (sinal local). Quem oxidou o ferro das rochas listradas ainda se discute.
4. **Árvore da vida:** células com núcleo ao lado das arqueias de Asgard; plantas de um lado, amebas, fungos e animais do outro. A raiz e a posição exata das Asgard ainda são estudadas.
5. **Primeiros multicelulares:** 1,63 bilhão (*Qingshania*, China) e 1,05 (*Bangiomorpha*). Achados mais velhos e contestados ficaram de fora.
6. **Corumbella:** o estudo de 2023 vê quatro lados e parentesco com bilaterais; o de 2025, tubo de anéis e nenhum parente certo. O texto deixa em aberto.
7. **Tiktaalik e pegadas:** rastros de uns 390 milhões na Polônia e na Irlanda são mais velhos. As pegadas com garras (355 na notícia do ERC, 356 no museu de Londres) vêm de laje solta.
8. **Dinossauros:** 233 milhões é a idade **máxima** da rocha de Santa Maria. "Empate técnico" com a Argentina é de Max Langer. *Nyasasaurus* (243) é duvidoso.
9. **Brasilodon:** "mamífero mais antigo" é a proposta dos autores; Simone Hoffmann discorda. As duas posições estão no texto.
10. **Araripe:** as fontes dão 110 ou 120 milhões de anos ao dinossauro repatriado. O nome *Ubirajara* não aparece no texto, porque não vale como nome científico (artigo retirado).
11. **Infográfico "Da água para a terra":** ossos simplificados. Conferir o punho de *Acanthostega*, que ficou sem desenho.

## Conferido
4 línguas, 390 e 1280 px, claro e escuro, com o `tema-1.1.46.js`: sem rolagem lateral, sem texto sobre texto, contraste mínimo de 5,93 no texto em HTML, um H1. Mapa aberto em 390 e 1280 (26 pontos). Ligações internas conferidas em `v1/busca/indice.json`. As telas usam quadro cinza no lugar de nove fotos.
**Não conferido:** a página real no Webflow; as nove fotos; leitor de tela; leitura por falante nativo.

## Fontes que não abriram ou foram lidas só em parte
- 23 páginas foram abertas, e lidas em resumo automático. As outras 49 foram lidas só no trecho que a busca mostra. A lista está em `fontes.json`, campo `lida`.
- Não abriram: UFRGS (Brasilodon), Bristol (LUCA), Conicet (esporos), UFSM (dinossauros mais antigos) e uma página do Woods Hole. Os mesmos fatos foram apoiados em outra página ou no trecho; a da UFRGS segue na lista, lida pelo trecho.
- Pontos do mapa: posição aproximada, sem fonte própria.

## 28/12, 21h45 (conversa principal)
Fotos vistas uma a uma. Tiradas do texto: a escultura do Buriolestes (obra moderna de outro artista, em exposição) e o esqueleto do menino de Turkana (não mostramos restos humanos). As outras oito estão boas.

## Versão 1.1.0 (29/12/2026): a regra de ouro
Entrou o bloco "Quem esteve lá" e "Lugares desta história" antes de "Leia também", uma linha dele no índice, links nos primeiros nomes do texto e fontes novas (agora são 80, as do bloco com `cap` 10). Dados em `montagem/ouro_dados.py`; guia em `../REGRA-DE-OURO.md`; pessoas sem página em `../PESSOAS-SEM-PAGINA.md`.
`publicar/` traz os arquivos 1.1.0 e os retratos (`retrato-*-1.1.0.webp`), ao lado dos 1.0.0. **Ao publicar:** copiar os 1.1.0 para `v1/`, trocar para `corpo-1.1.0-` em `worker/corpos.js` e usar o `head` e o `footer` novos de `montagem/criar-pagina.json`.
As fontes novas foram lidas no trecho que a busca mostra, não na página inteira.
