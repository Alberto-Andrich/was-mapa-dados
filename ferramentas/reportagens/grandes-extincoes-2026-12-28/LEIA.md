# "As grandes extinções, e a sexta": como publicar (28/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. Endereço: `/world/the-great-extinctions`, igual nas 4 línguas (mesmo caminho das duas anteriores; se a coleção `/knowledge/...` já existir, mudar `SLUG` e o `/world/` em `montar.py` antes de montar).
**Falta a leitura de um paleontólogo e de um biólogo da conservação.** O aviso já está no pé de cada língua.

## Arquivos
| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json` |
| `fontes.json` | as 82 fontes. `lida`: "página aberta" (15) ou "trecho na busca" (67) |
| `FOTOS.txt` | as 8 fotos: arquivo no Commons, crédito, licença, chave |
| `publicar/` | corpo das 4 línguas, css, js. **Falta a `og-1.0.0.jpg`** (sai no passo 2) |
| `montagem/montar.py` | gera `publicar/`. `rotulos.py`: SEO, legendas, mapa, cartões, data. `info.py`: os 3 infográficos |
| `montagem/criar-pagina.json` | título, SEO, head, footer e línguas da página |
| `montagem/olha.py` | página simulada, com o tema de verdade |

## 1. Fotos (antes de tudo)
Três já estão no site (Gubbio, Chicxulub, dodô). Cinco faltam, inclusive a da capa.
```
cat ferramentas/reportagens/grandes-extincoes-2026-12-28/montagem/lista-leves.txt >> ferramentas/fotos-leves/commons-capas-2.txt
```
Subir e esperar o "Fotos leves" gerar `-1600` e `-800`.
**Olhar as cinco com os próprios olhos:** o Commons não abriu daqui. Autor, licença e tamanho vieram do trecho da busca ou de cópias da página do arquivo. Conferir corte (`pos`, cabeça de Richard Owen), legenda e `alt` em `rotulos.py`. A do tilacino é pequena (728 px). Foto que faltar no ar some sozinha, com a legenda; a da capa, não.
**Não há foto do mico-leão-dourado nem do condor:** achei arquivos no Commons, mas não consegui provar autor e licença juntos. Candidatas: `Golden Lion Tamarin Poco das Antas.jpg` (CC BY 2.0, falta o autor) e `Golden lion tamarin portrait3.jpg` (Jeroen Kransen, falta a licença). Para incluir: nova entrada em `FOTOS` e `[FOTO nome]` nos quatro textos, no capítulo 8.

## 2. Montar de novo e copiar
Mudar `DATA` e `DIA` em `rotulos.py` para o dia da publicação.
```
python3 -B ferramentas/reportagens/grandes-extincoes-2026-12-28/montagem/montar.py
mkdir -p v1/reportagens/grandes-extincoes && cp ferramentas/reportagens/grandes-extincoes-2026-12-28/publicar/* v1/reportagens/grandes-extincoes/
```
Tem de dizer OK nas 4 línguas e **não** mostrar AVISO (aí a `og-1.0.0.jpg` foi criada). Subir e esperar o Worker. **Depois de subir, não reescrever:** mudar `VER` em `montar.py` e `olha.py`.

## 3. Página no Webflow
Copiar a de "Onde é o fim do mundo?" (`6b315ecd7763a844f1d0e099`), em rascunho, e usar `montagem/criar-pagina.json`: `criar`, `h1` (conferir o id do elemento na cópia), `head`, `footer` e `linguas`. O head e o footer da cópia têm de ser **trocados**, não somados. Não registrar mapa nem assinatura: já vêm no corpo.

## 4. Corpo no código da página (busca)
Em `worker/corpos.js`, dentro de `CORPOS`:
```
'/world/the-great-extinctions': ['was-grandes-extincoes', '/v1/reportagens/grandes-extincoes/corpo-1.1.0-']
```

## 5. Depois do ar
Menu "Conhecimento": trocar o "em breve" pelo endereço. "Índice da busca" com o endereço novo; data em `ferramentas/rss/datas.json`.
**Ligações que ficaram de fora**, porque ainda não estavam em `v1/busca/indice.json`:
- o duelo Alvarez x Officer, `/duel-of-ideas/alvarez-officer-dinosaurs`: ligar no capítulo 6, em "algum papel" ou "os vulcões da Índia";
- "A origem da vida", `/world/the-origin-of-life`: ligar nos dois sentidos (o capítulo 7 dela anuncia esta).
A montagem para com erro se um endereço não estiver no índice.

## Desfazer
Página em rascunho e tirar a linha de `CORPOS`. Os arquivos podem ficar.

## Para o leitor da área olhar primeiro
1. **É a sexta ou não?** O texto põe lado a lado Barnosky (2011), Cowie (2022), Wiens e Saban (2025), Ceballos e Marshall, sem dar vencedor. Ver se cada um está bem resumido.
2. **Infográfico "De cada 100 espécies":** compara grupos diferentes (fósseis marinhos, lista da IUCN, estimativa por moluscos). A nota diz isso. Ver se basta. Meia espécie = 960 / 180.090 = 0,53%, conta nossa.
3. **IUCN, 3/12/2026:** 180.090 avaliadas e 50.633 ameaçadas vêm da própria IUCN; as 960 extintas vêm do site alemão Artensterben. Cowie contava 882 em 2022. Conferir na tabela da IUCN.
4. **Permiano:** 81% (Stanley, 2016) e 96%. O Museu de Londres fala em mais de 95%.
5. **Ordoviciano:** frio (clássico) ou calor (Bond e Grasby, 2020). Idade: 445, ou 443 no Museu de Londres.
6. **Devoniano:** 372 milhões é a crise principal; a série é dada como uns 20 milhões de anos. *Dunkleosteus* é do fim da série, depois dessa crise.
7. **Triássico:** 76% (MIT) ou 80% (Museu de Londres); frio (Kent e Olsen, 2024) ou calor.
8. **Araguainha:** hipótese do metano, com a crítica de Alvaro Crósta. A margem da idade é de 2,5 milhões de anos.
9. **Gubbio:** "30 vezes" é de Luis Alvarez; um texto do laboratório de 1979 fala em 25.
10. **Mina Poty:** tsunami e data da camada são discutidos. "Primeira seção completa da América do Sul" é de Albertão e Martins Jr.
11. **Tanis:** sítio contestado. O texto usa só o estudo da primavera e avisa.
12. **Moas:** menos de 150 anos (Holdaway) ou uns 200 (Perry). Ver se o trecho é justo com os maoris.
13. **Dodô:** 1662 é a última notícia aceita; há anotações até 1688, discutidas.
14. **Mutum-de-alagoas:** seis chegaram a Coruripe em abril de 2026, com soltura prevista para maio. Não achei notícia de que tenham sido soltos; o texto diz só "chegaram".
15. **Terras indígenas:** 1% contra 28% é do MapBiomas (1985 a 2023), lido em notícia.
16. **Nomes em espanhol e francês** das duas aves extintas do Nordeste: ficaram os científicos, por falta de fonte para os populares.

## Conferido
4 línguas, 390 e 1280 px, claro e escuro, com o `tema-1.1.46.js`: sem rolagem lateral, sem texto sobre texto, contraste mínimo de 5,93 no texto em HTML, um H1. Mapa aberto em 390 e 1280, no tema escuro (24 pontos). Ligações internas conferidas em `v1/busca/indice.json`. As telas usam quadro cinza no lugar das cinco fotos.
Tamanho: 3.300 palavras em português no arquivo, das quais uns 3.090 fora da linha do tempo. Passou um pouco das 2.800 pedidas.
**Não conferido:** a página real no Webflow; as cinco fotos; leitor de tela; leitura por falante nativo.

## Fontes que não abriram ou foram lidas só em parte
- 15 páginas foram abertas, e lidas em resumo automático. As outras 67 foram lidas só no trecho que a busca mostra. A lista está em `fontes.json`, campo `lida`.
- Duas são da Wikipédia (Gogo Formation e Chicxulub crater): trocar por fonte primária se o leitor da área tiver.
- Pontos do mapa: posição aproximada; parte sem fonte própria.

## Versão 1.1.0 (29/12/2026): a regra de ouro
Entrou o bloco "Quem esteve lá" e "Lugares desta história" antes de "Leia também", uma linha dele no índice, links nos primeiros nomes do texto e fontes novas (agora são 93, as do bloco com `cap` 10). Dados em `montagem/ouro_dados.py`; guia em `../REGRA-DE-OURO.md`; pessoas sem página em `../PESSOAS-SEM-PAGINA.md`.
`publicar/` traz os arquivos 1.1.0 e os retratos (`retrato-*-1.1.0.webp`), ao lado dos 1.0.0. **Ao publicar:** copiar os 1.1.0 para `v1/`, trocar para `corpo-1.1.0-` em `worker/corpos.js` e usar o `head` e o `footer` novos de `montagem/criar-pagina.json`.
As fontes novas foram lidas no trecho que a busca mostra, não na página inteira.
