# Filmoteca (3 filmes) e 4 defeitos pequenos (26/12/2026)
**Nada foi aplicado.** Sem git, sem Webflow, sem publicar. `W` = `https://was-mapa-dados.albertoandrich.workers.dev/v1/`. Raiz: a do repositório.

## A. Os 3 filmes: o que se sabe dos direitos
Isto é pesquisa, não parecer. Quem decide é o Alberto e o jurídico da WAS.

| Filme | Provado (fonte aberta) | Não provado | Recomendação |
|---|---|---|---|
| **Agricultural Explorations in Ceylon, Sumatra, and Java** (USDA, 1925-26) | Está na lista de filmes da Biblioteca Nacional de Agricultura dos EUA [1]. O Commons o declara obra de funcionário do USDA, em domínio público [2]. A biblioteca diz que obra feita por funcionário federal no trabalho está em domínio público [3]; a regra é a do 17 U.S.C. 105 [4] | Se alguma cena ou cartela é de terceiro. A lei americana trata dos EUA: o alcance em outros países é ponto para o jurídico. O acervo é a biblioteca do USDA, **não o NARA**; no NARA não achamos ficha (não foi busca completa) | O mais seguro dos três. Pode ser o primeiro a voltar, com o sim do jurídico |
| **Preparativos de la expedición Kon Tiki** (National Films del Perú, por volta de 1947) | O Commons aponta a Biblioteca Nacional del Perú (BNP) como origem, com a marca "PDM-owner" [5]. No Peru, obra audiovisual: 70 anos da primeira publicação ou, se inédita, do término [6]. No Brasil, 70 anos da divulgação [7]. **Se** saiu em 1947, o prazo acabou no fim de 2017 nos dois | A data exata da estreia. Quem é o dono hoje: a marca "owner" supõe que quem marcou é o titular [8], e só temos prova de que a BNP **guarda** as películas. Se há música ou narração de terceiros. EUA: ver abaixo | Sem player até a BNP confirmar por escrito, ou o jurídico liberar |
| **En las ruinas de Chan Chan** (Productora Huascarán) | Igual ao anterior. A ficha da BNP dá "[1945?]", ou seja, data provável [9]. Com 1945, o prazo acabou no fim de 2015 no Peru e no Brasil | Os mesmos pontos, mais a data, que a própria BNP põe em dúvida | Igual ao anterior |

**Estados Unidos (os 2 peruanos).** Obra estrangeira ainda protegida no país de origem em 1/1/1996 pode ter recuperado o direito nos EUA, por 95 anos da publicação [10]: seria até o fim de 2040 (1945) e de 2042 (1947). A página do Commons sobre o Peru diz que a lei antiga (13714, de 1961) dava 25 anos a filmes; se valeu para estes, já estavam livres em 1996 e não houve retorno [11]. Não lemos o texto da lei antiga. É a principal pergunta para o jurídico, porque o site abre para o mundo.

**Outra pista:** os noticiários nasceram de um decreto peruano de 1944, pagos pelo Estado e feitos por produtoras privadas [12]. O dono pode ser a produtora, o Estado ou ninguém.

**Perguntas prontas para a BNP:** (1) data da primeira exibição; (2) a BNP é titular ou só guarda; (3) o uso num site sem fins lucrativos, no mundo todo, está liberado; (4) crédito exigido.

**Não consegui abrir:** as 3 fichas do Commons e as 2 da BNP. O que digo delas vem de resultado de busca e dos metadados já guardados em `v1/filmes/capas/capas.json`.

Fontes: [1] nal.usda.gov, Film_List_Drupal9.pdf · [2] en.wikipedia.org, ficha do arquivo (resultado de busca) · [3] nal.usda.gov/programs/speccoll (resultado de busca) · [4] uscode.house.gov, título 17, § 105 (resultado de busca) · [5] `capas.json` · [6] Decreto Legislativo 822, arts. 54 e 56, wipo.int/wipolex/en/text/129301 · [7] Lei 9.610, art. 44, planalto.gov.br/ccivil_03/leis/l9610.htm · [8] Template:PDMark-owner (resultado de busca) · [9] bibliotecadigital.bnp.gob.pe/items/38ffb1f3-7ab4-4455-bf42-807e5cab1763 (resultado de busca) · [10] copyright.gov/circs/circ38b.pdf · [11] cópia antiga de Commons:Copyright rules by territory/Peru em blogs.ashmolean.org · [12] biblioanalisis.wordpress.com, 6/9/2017

## A2. Tirar só o player (ESPERA O SIM DO DONO, pergunta 63)
Ficha, sinopse, contexto, capa e botão do acervo de origem ficam. O selo vira "Em curadoria / In curation / En curaduría / En curation", com o aviso que os outros 11 filmes já usam.

**Caminho 1, recomendado: CMS.** O modelo só monta o player se o campo `link-do-arquivo-de-video` tiver endereço. A fila esvazia esse campo e iguala `forma-de-exibicao` à dos outros 11 filmes. O endereço do vídeo sai do próprio HTML.
1. Copiar `fila/*.json` para `ferramentas/cms/fila/`, enviar.
2. `gravar.py` em modo **teste** com `filmoteca-sem-player-2026-12-26.json`; depois `python3 -B ferramentas/uma-foto/confere_trava.py FILA BACKUP`. Gravar só com PODE GRAVAR. Hoje ela passa no backup de 20/12.
3. O `gravar.py` não confere campo vazio: ler um item depois de gravar. Se o Webflow recusar o vazio, usar o caminho 2.
4. Publicar o espelho e ver `/content/film-library` e as 3 páginas `/films/...`.
- **Ligar um filme de volta:** fila `filmoteca-ligar-NOME-DO-FILME.json`, mesmas travas.

**Caminho 2: a chave num script** (`v1/filmes/filmoteca-chave-1.0.0.js`). Colar **antes** do código que monta a página, sem defer:
```html
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/filmes/filmoteca-chave-1.0.0.js" data-ligar="" integrity="sha384-SrG1uCEpdi6S3fc66yaNESedXz7xI1ICSpM9M+lIZGtpkyYrf2bjOx/yZ9C7rN9i" crossorigin="anonymous"></script>
```
- **Página de cada filme:** Webflow > CMS > modelo Filmes (`6b11bc15e113e6af2fe53f53`) > Page settings > Custom code > Before </body>: a linha entra logo acima de `tpl-filmes-1.0.0.js`, que não muda.
- **Página geral** `/content/film-library`: acima do script ou embed que monta os cartões. **Esse código não está no repositório**: achar no Webflow e guardar uma cópia antes.
- **Ligar de volta:** escrever o nome em `data-ligar`, por exemplo `data-ligar="agricultural-explorations-ceylon-sumatra-java"` (vários, com espaço). Não muda o arquivo nem o integrity. Vale para os dois lugares: trocar nos dois.
- **Desfazer:** tirar a linha.

Usar um caminho só: com os dois, ligar um filme exige mexer nos dois.

**Fica incoerente, para decidir junto:**
1. Home: a faixa Filmoteca (`serie-home-1.1.0.js`) diz "livres para assistir / free to watch / libres para ver / en accès libre". Sem os 3, nenhum filme toca no site. Sugestão: "Filmes antigos de exploração, com ficha e história." / "Classic exploration films, with credits and background." / "Películas antiguas de exploración, con ficha e historia." / "Des films d'exploration anciens, avec fiche et histoire."
2. A legenda da capa (`filmes-capa-1.0.1.js`) diz "Domínio público" nos 14 filmes, enquanto o aviso diz que os direitos estão em conferência. A capa é um quadro do filme.

## B. Defeitos
Copiar: `cp -rn ferramentas/filmoteca-e-defeitos-2026-12-26/v1/. v1/`, enviar, esperar o Worker responder 200 e só então trocar no Webflow.

| | Onde | Sai | Entra | integrity novo |
|---|---|---|---|---|
| 1 | Modelo Histórico de atividades (`64deae254b5dc28b3180422b` em maio; conferir), head | nada | `<link rel="stylesheet" href="W/site/tpl-historico-1.0.0.css" integrity="..." crossorigin="anonymous">` | `sha384-S8VBF9u8oVbJpE/nxw76aPbN1c4OjTNXPbci47m9jB2T6TjGAio1VxIAZ8QMs0zO` |
| 2 | Rodapé do site | `menu-3.60.js` | `menu/menu-3.61.js` | `sha384-Gc7S8Nh4iENbO4F/01QbN9iX3KbBcQOfrJBfTngkWDMzZiMiZ5gJEbVXudYhZmom` |
| 3 | Home, elemento `33052793-ae7c-236c-2a26-1f9da0f724f6` | `wasmosaico-1.0.6.js` | `site/wasmosaico-1.0.7.js` | `sha384-N3V0Z6KTxvq8wj1xAzrassWU8l427RN7dh0/1nbAJ5bU3GzthCnqXvcVb6+1L90j` |

Trocar o integrity junto quando a linha tiver um. Nos exemplos, `W` é o endereço completo acima.
**Desfazer:** 1, tirar a linha; 2, voltar a 3.60; 3, voltar a 1.0.6 com o integrity `sha384-d02nrWgK5U8PQtkJRvkJFkf4xO39S2A8HqMsIyIBUf5O7x7OisaQZ9ud9fqNO0Cj`.

1. **Histórico, título branco no claro.** Causa: o tema clareia o fundo na hora, por CSS, mas não tem regra para as classes deste modelo. O texto só escurece no passo automático, que espera a página inteira, inclusive o menu do rodapé. Quanto mais lenta a rede, mais dura. Conserto: a cor certa no head, antes da primeira pintura. O escuro não muda. A lista `/about/activity-history` usa outras classes (`pg-historico-*`) e pode ter o mesmo defeito: não testada.
2. **Menu, Esc.** O Esc fechava a gaveta sem trocar o ícone nem o nome do botão ("Fechar menu"). Agora volta às 3 linhas e a "Abrir menu".
3. **"vía".** A 1.0.6 já está no ar, por isso é a 1.0.7. Só muda "via Wikimedia Commons" em espanhol.
4. **Capa de Una Isi Kayawa: sem conserto possível aqui.** O arquivo é `6b0ac5ef32114668dd43ae96_735795_detalhes.jpeg` (livro `6b0ac5f232114668dd43aee5`). A maior cópia do repositório tem 800 × 800, com faixas brancas dentro da imagem: a capa ocupa só uns 540 × 800 e é uma miniatura ampliada, por isso borrada. `-960` e `-1600` são esse mesmo tamanho. Cortar tiraria as faixas, não o borrado.
   **Pedir ao dono:** a capa da frente, reta e sem fundo, com pelo menos 1.600 px de altura, em JPG ou PNG. Pode ser foto ou escaneamento do exemplar dele, ou o arquivo da editora Dantes, com autorização de uso.

## Testes
`python3 -B testes/teste.py`: Chromium local, sem internet, tudo certo, 0 erro de script.
- Filme: 3 filmes × 4 línguas, com o script real do modelo e os dados do CMS de 20/12. Sem player, sem endereço de vídeo no código, texto igual ao do caminho 1; `data-ligar` devolve. Claro e escuro, 1280 e 390.
- Histórico: 4 línguas, 2 temas, quadro a quadro, com o menu atrasado 1,5 s de propósito. Hoje: contraste 1,6 por cerca de 1,5 s. Novo: 7,1 ou mais em todos os quadros.
- Menu: 3.60 falha e 3.61 passa, 4 línguas, 2 temas, 390 px; painel no computador também.
- Mosaico: 173 créditos em cada língua; "vía" só em espanhol.

**Não conferido:** nada foi visto no site. A página geral da Filmoteca foi SIMULADA. O Histórico usou o HTML de maio e cores resumidas do CSS de maio. A gravação do campo vazio no Webflow não foi testada.

Refazer os arquivos: `python3 -B ferramentas/filmoteca-e-defeitos-2026-12-26/monta.py`.
