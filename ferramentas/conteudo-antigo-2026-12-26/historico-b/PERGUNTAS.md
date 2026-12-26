# Lote 9, Histórico B: perguntas e pendências (26/12/2026)
Nada daqui foi trocado no texto, salvo onde digo.

## Para o Alberto, por ordem
1. **Houve um Adventure Crossroads entre 11/11/2017 (Lagoa dos Ingleses) e 24/3/2018 (Curitiba)?** A resposta resolve os dois "décimos". Tabela e proposta em `NUMERACAO.md`.
2. **Lagoa dos Ingleses, 2017:** o blog da época anunciava também Antonio Fonseca, sobre o Salar de Uyuni. O site só fala de você e de Sanner Moraes. Ele palestrou?
3. **Rokaz, 14/12/2016:** o blog dá três palestrantes: Antonio Fonseca, Leo Hipertensão e você. O site dá dois. Entra o Antonio?
4. **E-Militar, 10/2/2017:** o texto anunciava três palestrantes e não dizia o que Antonio Fonseca fez. Pelo blog, ele e você apresentaram "Travessias Extremas". **Nada foi mudado nessa frase** (a segunda leitura tirou a troca; só o blog da WAS sustenta). Troco?
5. **Quarto encontro, 15/9/2016:** o blog diz que foi na sede da WAS em São Paulo; o site não diz o lugar. Ponho?
6. **Terceiro encontro:** Thiago Salles, anunciado por vídeo da Europa, participou?
7. **Curitiba, 2018:** a feira foi em 23 e 24 de março (blog da WAS) ou 24 e 25 (site)? O dia do encontro, sábado 24, está confirmado. Não mexi.
8. **Base de Socorro:** a Pedra Bela Vista ainda é base da WAS e ponto de apoio a associados? O texto diz que "continua sendo". Se acabou, a frase vai para o passado.
9. **Socorro tem duas páginas para o mesmo dia.** Junto numa só?
10. **Marcelo Serra** era presidente da Federação Mineira de Trekking em 2016? Hoje existe a Federação Mineira de Trekking e Enduro a Pé; não achei o nome dele.

## Apoio, associação e parceria (só anotado)
- Socorro: "referência e suporte para nossos associados" e "membros da WAS".
- Convites para "nossos próximos eventos": II, V, VII, AMAN, Vitória e Lagoa dos Ingleses. Não há evento marcado. As frases ficaram.
- Parceiros citados como história: Adventure Sports Fair, Rokaz, E-Militar, marca Coronel Leite, Casa Marlin, Jasper MNT. Não há pedido de doação em nenhuma das 14 páginas lidas.

## Para a conversa principal
- **Atualização, segunda leitura:** os 16 textos em inglês e espanhol já foram lidos e acertados, e a fila foi refeita. Ver `SEGUNDA-LEITURA.md`. O item abaixo e o passo a passo do fim ficam como registro.
- **Sem cópia no repositório: inglês e espanhol de 8 itens (16 textos):** III, IV, V, VI, VII, VIII, IX e AMAN. O teste do `gravar.py` com esta fila traz todos. Depois: `python3 -B monta.py <backup> --ler`.
- **O que procurar neles, para dizerem o mesmo que o português:**
  - III: quatro palestrantes, não três; o veleiro no passado; "people with disabilities", "personas con discapacidad"
  - IV: "cinematographer" em inglês está certo; em espanhol, "director de fotografía"
  - V e IX: falta o ano (2016 e 2017)
  - VIII: 14 de dezembro de 2016, sem "recente"; "disse" no passado
  - IX: Antonio Fonseca e Alberto apresentam o projeto, no passado
  - AMAN: Niclevicz com "v"
- **Data no alto da página diferente da data do evento** (campo `data-da-nonta-noticia`, não mexi): Vitória 22/6 e evento 24/6; Lagoa dos Ingleses 7/11 e 11/11; São Paulo 29/11 e 28/11; Rokaz 15/12 e 14/12; AMAN 10/3 e 9/3; Curitiba 27/3 e 24/3. Só as duas primeiras são anteriores ao evento que contam como passado.
- A página Conhecendo a WAS fala em 13 Adventure Crossroads: bate com os 13 encontros com página.
- Links: só um, interno, para o perfil do Coronel Leite. Nenhum redirecionador nem código de rastreio nos textos lidos.
- As descrições (`subtitulo`) dos 8 itens sem cópia são curtas para o Google. Só acertei as maiúsculas.
- No português desses 8, a página que usei é de 22/12. Se o CMS tiver mudado, o `monta.py` para e avisa.

## Não conferi
- Sem notícia de fora sobre AMAN, Vitória, Rokaz, E-Militar, Socorro e Lagoa dos Ingleses: só a palavra da própria WAS, no site e no blog.
- Currículos de André Franco, Renato Castanho, Sabrina Paschoal, Evandro Duarte e Leo Hipertensão; e os "US$ 3 trilhões" do mercado de bem-estar (só pus no passado).
- As páginas no ar, os temas claro e escuro e as imagens.

## Passo a passo para gravar
1. Segunda leitura de `MUDANCAS.md`.
2. `gravar.py` com `ferramentas/cms/fila/historico-b-2026-12-26.json`, em **teste**. A fila está travada de propósito e só serve para ler.
3. `python3 -B monta.py <backup do teste> --ler`: refaz a fila com o texto do CMS e mostra inglês e espanhol. Pôr as trocas deles em `trocas.py` e rodar de novo.
4. `ferramentas/uma-foto/confere_trava.py`, com a fila e o mesmo backup. Gravar só com PODE GRAVAR.
