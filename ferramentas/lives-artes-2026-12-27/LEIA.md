# WAS Lives em /lives: 1.2.0 (27/12/2026)

PRONTA, não aplicada no Webflow. **124 conversas, 63 com arte** (eram 104 e 43).

## O que mudou da 1.1.0
- **"WAS Lives"**, separado, em tudo: página, dados estruturados e SEO.
- **20 conversas de antes de 13/5/2020**, de 20/4 a 12/5, todas com a arte. Não têm vídeo no Instagram. Em 11, com gravação guardada, aparece "Gravação em preparo", em texto discreto, sem botão: 24/4 Coronel Leite, 25/4 Palhares, 25/4 Alcides e Tatiana, 28/4 Claudio Machado, 28/4 Dimitrius, 29/4 Henrique Mourão, 30/4 Valter Patrial, 1/5 Cristiano Müller, 4/5 Sanner, 6/5 Cavallini, 11/5 Marcio Lisa. Nas outras 9 não aparece linha nenhuma: 20/4, 21/4, 22/4, 23/4, 27/4, 5/5, 7/5, 8/5 e 12/5.
- **Abertura:** "Em abril de 2020", "mais de 120 conversas", e avisa que as de abril e do começo de maio ainda não têm vídeo. O total no alto da lista é "+120".
- **33 conversas** que diziam só "Conversa com..." ganham o tema impresso na arte, nas 4 línguas. Sete mudaram de categoria por causa disso (lista `CATEGORIAS`).
- **Nomes:** Ronaldo Alves do Nascimento; Elias Luiz, do Extremos; Magno Souza no lugar de "Roraima Adventures", com "Diretor da Roraima Adventures" na linha de baixo (tema da arte, "Expedição Pico da Neblina", com o guia do Pico da Neblina e o do Monte Roraima; a página não diz que o tema foi o Roraima). Raphael Raine passa a Rapha Raine, como na arte e na página dele em Autores, agora ligada.
- **Perfil no portal** para Dimitrius, Patrial, Coronel Leite, Palhares, Alcides e Tatiana, Marco Brotto, Sanner, Piccinin, Cavallini, Marcio Lisa e Rapha Raine. Chicco Mattos, Santa Ritta, Müller e Magno só têm ficha em `/staff`, que traz apenas o nome e está fora do Google: não liguei.

## Arquivos
| Arquivo | O que é |
|---|---|
| `v1/lives/lives-1.2.0.{json,js,css}` | dados, lista e estilo |
| `v1/lives/pagina-1.2.0-{pt,en,es,fr}.js` | abertura e as 12 primeiras; puxa o js 1.2.0 |
| `novas.py` | conversas novas, temas, nomes e guias: é aqui que se corrige |
| `montar.py` | refaz tudo a partir do acervo e de `novas.py` |
| `seo.json` | título, descrição e H1 das 4 línguas |
| `fotos.py`, `ids.txt` | imagens a partir dos originais; conversas com arte |

No JSON: `p` vazio = sem vídeo; `z: 1` = gravação em preparo; `g` agora é lista.

## Aplicar, nesta ordem
1. **Imagens primeiro.** Trazer os 20 originais de `ORIGINAIS-2.txt` e rodar:
   `python3 -I ferramentas/lives-artes-2026-12-27/fotos.py CASAMENTO-2.json ORIGINAIS v1/leves-h/lives`
   Tem de dizer "feitas 20 de 20". São mais 40 arquivos; os 86 da 1.1.0 continuam valendo.
2. **Subir** as imagens e os 7 arquivos 1.2.0 de `v1/lives/`. Ver se abrem uma imagem nova, o css, o js e o json.
3. **No Webflow, página `/lives`:** trocar `lives-1.x.0.css` por `lives-1.2.0.css` e `pagina-1.x.0-<língua>.js` por `pagina-1.2.0-<língua>.js`, os dois juntos.
4. **H1, título, descrição e Open Graph** nas 4 línguas, por `seo.json`. No índice da busca, o H1 em en, es e fr ainda é o de "O que fazemos": conferir.
5. **Publicar só o espelho.** Conferir pt e fr, claro e escuro, 1440 e 390: a primeira é a de 13/5; "Everest" dá 10 conversas; "abril" dá 12; "Mostrar mais" chega aos vídeos de 13/5.
6. **Oficial.** Depois, busca com `forcar` = `/lives`.

## Desfazer
No Webflow, voltar os nomes para a versão que estava e o SEO anterior (`ferramentas/waslives-2026-12-27/seo.json`). As versões 1.0.0 e 1.1.0 não foram tocadas. As imagens podem ficar.

## Mudar depois
Arquivo no ar não se edita: trocar 1.2.0 pela versão nova em `montar.py` e nas cópias do js e do css, corrigir `novas.py` e rodar
`python3 -B ferramentas/lives-artes-2026-12-27/montar.py ACERVO.json CASAMENTO.json CASAMENTO-2.json`.
Vídeo pronto: pôr o código em `p` e tirar o 1 da coluna `gravacao`; hoje `montar.py` só sabe ligar para o Instagram.

## Para saber
- **Ordem:** a lista abre em "Com vídeo primeiro"; as 20 de abril e começo de maio vêm no fim. Há também "Mais antigas" e "Mais novas".
- "Mais de 120" conta as 124 da página. Nas 9 sem gravação, a prova é a arte do anúncio.
- Valter Patrial, 30/4: só existe a arte da primeira série. Entrou a de stories, inteira, no meio do 4:5.
- **Fora:** Beto Pandiani, 18/4 ("Natureza e equilíbrio emocional"). Só há o anúncio da primeira série, a numeração das artes oficiais começa em 20/4 e ele aparece em 25/5: pode não ter acontecido.

## Conferido
Chromium local, página simulada, com cópias leves das artes: pt e fr em 1440 e 390, claro e escuro; en em 820; es em 320; dois casos com o `tema-1.1.45.js`. As 124 abertas de uma vez: 63 imagens 4:5, nenhum id repetido, 11 avisos. Menor contraste 6,86. Sem erro no console e sem rolagem lateral. Busca, âncora e "Mostrar mais" funcionam.
**Não conferido:** a página real no Webflow; as imagens feitas dos originais; Safari e Firefox; leitor de tela; en, es e fr por outra pessoa.

## 1.3.0 (28/12/2026, pedido do Alberto às 01h00): 78 conversas com arte (eram 63)
- As 15 novas estavam como capa dos vídeos no Instagram da WAS (27/6 a 7/8/2020); no computador não há arte montada depois de 1/7. São cortes 9:16 da arte de feed: algumas têm letra cortada na borda direita. Se aparecerem os originais, trocar (nome novo de arquivo).
- Vieram junto 9 temas e 6 nomes impressos nas artes. Feito por `versao-1.3.0.py`, a partir da 1.2.0. O CSS continua `lives-1.2.0.css`.
- E-mail: até 24/5/2020 só há as FOTOS mandadas a quem fazia as artes; as artes prontas não voltaram por e-mail.
- Continuam sem arte 46: 1 tem arte pronta com um bebê (espera autorização dos pais) e 45 só têm, no Instagram, foto ou quadro do vídeo.
- Dúvida: na arte de 9/7 está "Jean Ouriques"; na página e no Conselho está "Gean".
