# "Línguas em contato: quando dois povos precisam se entender": como publicar (28/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. Endereço proposto: `/world/languages-in-contact`, igual nas 4 línguas.
**Falta a leitura de um linguista.** O aviso já está no pé de cada língua.

## Arquivos
| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json` |
| `fontes.json` | as 81 fontes; o campo `lida` diz se a página foi aberta ou se só se leu o trecho da busca |
| `FOTOS.txt` | as 8 fotos: arquivo exato no Commons, crédito, licença, chave |
| `publicar/` | corpo das 4 línguas, css, js, foto de compartilhamento |
| `montagem/montar.py` | gera `publicar/`. `rotulos.py`: SEO, legendas, mapa, cartões, data. `info.py`: os 3 infográficos |
| `montagem/costa.py`, `terra.json` | costa do mapa do chá (Natural Earth). Só rodar se mudar o recorte |
| `montagem/criar-pagina.json` | título, SEO, head, footer e línguas da página |
| `montagem/olha.py` | página simulada, com o tema de verdade |

## 1. Fotos (antes de tudo)
Três ainda não existem na versão leve: `columbia`, `silbo` e `eliot`.
```
cat ferramentas/reportagens/linguas-em-contato-2026-12-28/montagem/lista-leves.txt >> ferramentas/fotos-leves/commons-capas-2.txt
```
Subir e esperar o "Fotos leves" gerar `-1600` e `-800`. O nome da foto da Bíblia tem um caractere especial (ℓ): conferir se a chave gerada é a de `FOTOS.txt`. Foto que faltar no ar some sozinha, com a legenda.

## 2. Montar de novo e copiar
Mudar `DATA` e `DIA` em `rotulos.py` para o dia da publicação.
```
python3 -B ferramentas/reportagens/linguas-em-contato-2026-12-28/montagem/montar.py
mkdir -p v1/reportagens/linguas-em-contato && cp ferramentas/reportagens/linguas-em-contato-2026-12-28/publicar/* v1/reportagens/linguas-em-contato/
```
Tem de dizer OK nas 4 línguas. Subir e esperar o Worker. **Depois de subir, não reescrever:** mudar `VER` em `montar.py` e `olha.py`.

## 3. Página no Webflow
Copiar a de "Onde é o fim do mundo?" (`6b315ecd7763a844f1d0e099`), em rascunho, e usar `montagem/criar-pagina.json`: `criar`, `h1` (conferir o id do elemento na cópia), `head`, `footer` e `linguas`. O head e o footer da cópia têm de ser **trocados**, não somados. Não registrar mapa nem assinatura: já vêm no corpo.

## 4. Corpo no código da página (busca)
Em `worker/corpos.js`, dentro de `CORPOS`:
```
'/world/languages-in-contact': ['was-linguas-em-contato', '/v1/reportagens/linguas-em-contato/corpo-1.1.0-']
```

## 5. Depois do ar
Menu "Conhecimento": trocar o "em breve" pelo endereço. "Índice da busca" com o endereço novo; data em `ferramentas/rss/datas.json`.

## Desfazer
Página em rascunho e tirar a linha de `CORPOS`. Os arquivos podem ficar.

## Para o linguista olhar primeiro
1. **Crioulos:** o quadro das quatro ideias (Bickerton, McWhorter e Bakker, Mufwene e DeGraff, Lumsden) resume obras longas a partir de trechos. É o ponto mais delicado.
2. **"O crioulo mais antigo ainda falado"** (cabo-verdiano): vem de um artigo de opinião do Diário de Notícias. O texto diz "é apontado como".
3. **Palavras africanas:** caçula, cafuné e dengo seguem Yeda Pessoa de Castro, via A Gazeta. Outra reportagem dá línguas diferentes (troca quimbundo e quicongo). A influência banta na pronúncia aparece como hipótese.
4. **Língua geral:** o peso do Diretório de 1757 é discutido; a data de 1877 e os demais fatores são de Navarro (2012).
5. **Frases do pidgin basco:** grafia e tradução de Miglio e de uma cópia da Wikipédia. Conferir na edição de Deen.
6. **Tabaco e taíno:** origem em debate. "Desaparecidos" é o que diziam os cronistas, e o texto lembra quem hoje se reconhece taíno.
7. **Sacagawea:** shoshone nos diários, hidatsa na história oral hidatsa. O texto dá as duas versões.
8. **Nomes de povos e línguas:** grafia de maori, wampanoag, ka'apor, kaingang, patxohã, yagán e chinuk wawa nas 4 línguas. O ideal é que alguém de cada povo leia o seu trecho.
9. **Papiamento:** a data de 1650 a 1675 é a hipótese de Bart Jacobs.
10. **Mapa do chá:** linhas esquemáticas. O trecho até a África oriental está desenhado como terra, mas cruza mar.

## Fontes que não foram abertas
Das 81, só 15 foram abertas, e lidas em resumo automático, não no original inteiro: WALS, capítulo 138: Tea (Östen Dahl); New Zealand Geographic, Tupaia; National Park Service, The Chain of Communication; Revista USP, Os meninos da terra e as missões jesuíticas (2009); Joanna Nolan, Mediterranean Lingua Franca (2020); Viola Miglio, The Basque-Icelandic Glossaries Revisited (2008); Store norske leksikon, russenorsk; Oregon Encyclopedia, Chinook Jargon (Henry Zenk); Eduardo Navarro, O último refúgio da língua geral no Brasil (2012); Yeda Pessoa de Castro, Marcas de africania no português do Brasil (2016); MIT, Wôpanâak Language Reclamation Project; The Saturday Evening Post, Bringing a Language Back (2025); Anari Braz Bomfim, Patxohã: a retomada da língua do povo Pataxó (2017); Márcia Nascimento, Ninho de língua e cultura kaingang (2020); IHU / Amazônia Real, entrevista com Altaci Rubim Kokama (2023).
**As outras 66 foram lidas só no trecho que a busca mostrou** (`"lida": "trecho da busca"` em `fontes.json`). Quem revisar deve abrir as páginas. Quatro se apoiam em cópias da Wikipédia (`bascowiki`, `papia`, `papiaof`, `nheewiki`): trocar por fonte melhor quando houver.

## Fotos: escolhas
Licença de cada arquivo lida no Commons em 28/12/2026. No Commons, a imagem da Malinche está em domínio público, mas sem autor; a legenda "Lienzo de Tlaxcala" segue o perfil dela no portal. Ficou de fora a petição maori de 1972 (CC BY-SA 2.0): mostra assinaturas e endereços de pessoas que podem estar vivas. As duas telas de Russell são a visão de um pintor, cem anos depois; a legenda diz isso.

## Conferido
4 línguas, 390 e 1280 px, claro e escuro, com o `tema-1.1.46.js`: sem rolagem lateral, sem texto sobre texto nos infográficos, contraste mínimo de 5,93 no texto em HTML, um H1. Mapa aberto e visto em português, 1280 px, escuro. Ligações internas conferidas em `v1/busca/indice.json`. As telas usam quadro cinza no lugar das três fotos.
**Não conferido:** a página real no Webflow; o relevo de satélite do mapa (sem rede aqui); as três fotos já no tamanho leve; leitor de tela; leitura por falante nativo.

## Versão 1.1.0 (29/12/2026): a regra de ouro
Entrou o bloco "Quem esteve lá" e "Lugares desta história" antes de "Leia também", uma linha dele no índice, links nos primeiros nomes do texto e fontes novas (agora são 85, as do bloco com `cap` 10). Dados em `montagem/ouro_dados.py`; guia em `../REGRA-DE-OURO.md`; pessoas sem página em `../PESSOAS-SEM-PAGINA.md`.
`publicar/` traz os arquivos 1.1.0 e os retratos (`retrato-*-1.1.0.webp`), ao lado dos 1.0.0. **Ao publicar:** copiar os 1.1.0 para `v1/`, trocar para `corpo-1.1.0-` em `worker/corpos.js` e usar o `head` e o `footer` novos de `montagem/criar-pagina.json`.
As fontes novas foram lidas no trecho que a busca mostra, não na página inteira.
