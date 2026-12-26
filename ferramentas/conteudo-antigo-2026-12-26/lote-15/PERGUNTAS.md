# Lote 15: perguntas, pendências e fontes (26/12/2026)
Nada daqui foi trocado no texto, salvo onde digo.

## Para o Alberto, por ordem
1. **Foto no trilho do trem, no livro O Mundo ao Lado.** O cartão mostra Arthur Simões deitado nos trilhos, sem aviso. Em "Nos Trilhos da Vida" já se tratou do aviso de não deitar nem andar em trilhos. Recomendo trocar a foto do cartão ou pôr o mesmo aviso.
2. **Telefones celulares nos dois livros.** O campo `telefone-para-informacoes` guarda o celular do Arthur e o do casal, nas 4 línguas. Os autores querem isso público? Recomendo esvaziar. **O arquivo `antes.json.gz`, no repositório público, ainda traz os dois números.**
3. **"As fotos deste livro" (O Salto 1).** A página fala de um livro que o leitor não vê. "Fotografia Extrema - Ártico" ainda vai sair? Se não, fica "As fotos desta história".
4. **O Salto parou na parte 2.** O texto prometia 10 capítulos semanais; tirei a promessa. O Socci quer escrever o resto?

## Para o Alexandre Socci
1. **Quem desceu a geleira: Pedro Oliva ou Ben Stookesberry?** (pergunta já aberta) Nada foi mudado. Onde aparece neste lote, nas 4 línguas:
   - Parte 1, `legenda-da-foto-pincipal`: Pedro Oliva caminha com o caiaque. É o único nome de caiaquista nas duas partes.
   - Parte 2, `texto-rte` e `texto-html`: "a coragem e determinação do atleta", sem nome. Legenda final "O salto", sem nome.
2. **Altura:** o texto diz cerca de 20 metros; a National Geographic da Polônia, 18 (lido no lote 11). Não mudei. Importa: em 2023 Aniol Serrasolses desceu 20 metros em Svalbard, noticiado como a [maior queda de geleira já registrada](https://www.redbull.com/ca-en/aniol-serrasolses-ice-waterfalls-kayaking-adventure).
3. **25 graus negativos com sol da meia-noite?** Em Longyearbyen o sol não se põe de 20/4 a 22/8, e a média de verão é de 6 °C ([Statistics Norway, 2012](https://www.ssb.no/a/histstat/svalbard/this-is-svalbard2012.pdf)). Era sensação térmica? Não mudei.
4. **Temporada:** aqui Svalbard (2012) é a quarta temporada de Kaiak; o vídeo que você indicou para o Havaí (2013) também é da quarta. Qual é a certa?
5. **Duração:** "dois meses", com "quase trinta dias" e "25 dias" na Noruega e 13 de veleiro; a galeria diz "quase 50 dias".
6. **Nome do veleiro:** "Aleiga" na parte 1, "Aleyga" na parte 2.
7. **"Região intocada pelo homem"** (parte 2): houve caça e pesca da baleia em Svalbard por séculos. Trocar por "região remota"?
8. **National Geographic, 2016:** foi uma foto ou mais? Escrevi "ao incluí-lo entre as melhores fotos de aventura do ano".

## 301 ou 302 mil km (Roy e Michelle)
Nenhum dos dois números aparece no texto deste livro. Ele só traz a primeira volta (160.733 km, 60 países, 1.033 dias), que não muda. O 301 está na reportagem /world/world-by-land. O [site do casal](https://www.mundoporterra.com.br/), aberto hoje, soma 302.484 km.

## Para a conversa principal
- **Duas filas**, porque o `gravar.py` aceita uma coleção por arquivo: `lote-15-2026-12-26.json` (expedições) e `lote-15-livros-2026-12-26.json` (livros).
- **Descrições de O Mundo ao Lado, fora da fila** (4 línguas): completas, com a soma do texto anterior, em `/tmp/lote15-descricoes-com-email.json`. Se o /tmp sumir, rodar `monta.py` com um backup novo.
- **`onde-comprar-link-1` vai como `null`** para apagar o botão da Livraria Cultura. O `gravar.py` não confere campo que não é texto: olhar depois se apagou. O mesmo vale para os textos das fotos.
- **O botão da reportagem** ganhou endereço completo, porque não confirmei se o campo aceita caminho curto. O `link-do-card` segue sem língua, como nos outros livros.
- **Campo `publicar`:** `false` na parte 2 e vazio na parte 1. Não mexi.
- **Sem texto alternativo:** as fotos dentro das duas reportagens e as fotos 1 a 5 dos dois livros. Não inventei: não vi as imagens.
- **Crédito "/ WAS"** no livro Mundo por Terra: já existia, não mexi.
- Nenhum nome de filho criança nos quatro itens.
- O Mundo ao Lado: "cerca de 40 mil km" numa frase e "mais de 40 mil" na análise. As duas cabem; não mexi.

## Dados dos livros
| Livro | Achado | Fonte |
|---|---|---|
| Mundo por Terra | 2011, 1ª edição, 384 páginas; o ISBN dessa edição não achei | [Estante Virtual](https://www.estantevirtual.com.br/busca?autor=roy-rudnick), resumo da busca |
| World by Land (inglês, digital) | editora Mundo por Terra, ISBN 9781939614711 | [Storytel](https://www.storytel.com/br/pt/books/world-by-land-742488), [Apple](https://books.apple.com/us/book/world-by-land/id1397565703), resumo da busca |
| O Mundo ao Lado | 2011, 46 países, 3 anos e 2 meses, mais de 40 mil km; editora, páginas e ISBN não achei | [Diário do Turismo](https://diariodoturismo.com.br/arthur-simoes-na-india-durante-sua-volta-ao-mundo-de-bicicleta/), resumo da busca |

As páginas não mostram editora, páginas nem ISBN: nada a corrigir, só a completar se os autores informarem.

## Como li as fontes (26 consultas)
- **Abertas:** Statistics Norway (livreto de 2012), governo da Noruega (ursos), Autoridade Marítima da Noruega (geleiras; cópia guardada, sem data), Serviço de Parques dos EUA (corredeiras; cópia de 25/12), Conselho de Pesquisa da Noruega (segurança), site do casal.
- **Só o resumo da busca:** Visit Svalbard, UNIS, Instituto Polar, Museu de Svalbard, BarentsWatch, World History Encyclopedia, população de 2012, Livraria Cultura.
- **"Primeiro salto":** mantido. O lote 11 abriu a National Geographic de 6/12/2016, que diz ser a primeira vez. O blog da Jackson Kayak, de 9/10/2012, traz "First waterfall descent of Braswell Glacier" no resumo da busca, mas a página não abriu.
- **Não conferi:** link da Amazon (o site recusa leitura automática), o site do Arthur, alexandresocci.com, a 5ª reimpressão, os 45 mil dólares, as datas de 2007 a 2009, e as páginas no ar nos temas claro e escuro.
- **Regra das geleiras:** vale para barcos com até 12 passageiros. O aviso diz "barcos com até 12 passageiros" (corrigido na segunda leitura).
