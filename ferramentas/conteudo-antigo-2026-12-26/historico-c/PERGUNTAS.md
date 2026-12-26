# Lote 10, Histórico C: perguntas e pendências (26/12/2026)
Nada daqui foi trocado no texto, salvo onde digo o que ficou no lugar.

## Para o Alberto, por ordem
1. **Índia, 2016: era mesmo o "Campeonato Nacional"?** O 22º campeonato nacional da federação indiana (IMF), com boulder, foi em [Bengaluru e acabou em 20/12/2016](https://www.ekalavyas.com/p/22nd-national-sport-climbing-championship-concludes-in-bengaluru). O nosso texto fala de outro, de 23 a 25/12, em Hanuwantiya, e não achei notícia dele. Qual era o nome oficial e quem organizou? Se foi um torneio aberto, o título muda nas 4 línguas. O nome também está na sua fala.
2. **Luzes do Norte, 2017: o documentário com Marco Brotto saiu?** O IMDb traz "Aurora Boreal - O Amor em Forma de Luzes e Cores" (2025), de Júlio Mauro, com [Alberto Andrich em imagens adicionais](https://pro.imdb.com/title/tt37577907/boxoffice). É o mesmo projeto? Por ora ficou no passado, sem dizer se saiu.
3. **Luzes do Norte, título:** em português é "Ártico inexplorado"; em inglês, espanhol e francês é "Ártico selvagem". O Ártico não é inexplorado. Troco por "selvagem" em português?
4. **Aquele Abraço, 2019:** o nome do presidente da Route Brasil aparece na imprensa como Simão Felipe, [Felippe](https://www2.multiplan.com.br/en/node/1424) e [Filippe](https://diariodorio.com/dia-da-praia-reune-mais-de-mil-voluntarios-em-mutirao-de-limpeza-na-orla-do-rio/). Qual é o certo? O texto também não diz quem ele é.
5. **Exposição no metrô:** em quais três estações, e de quando a quando? A página é de 10/12/2016 e já fala em quatro meses de mostra.
6. **Monte Roraima, 2018:** a página é de 23/6 e a limpeza ia até 28/6. Foi até o fim? Quanto lixo saiu? Sem fonte de fora.

## Apoio, doação e parceria (suspenso até janeiro: só anotado)
- **Monte Roraima:** conta a campanha de doações de 2018 (material e dinheiro), "Nossa parceira Decathlon" e "inspirando outros a se unirem a nós". Não há pedido nem botão. As frases ficaram.
- **Aquele Abraço:** "criou uma parceria duradoura" e "ansiosos para colaborar", numa fala de 2019. Ficou.
- **Exposição no metrô:** patrocínio da Canon e da Canson em 2016. É história. Ficou.
- **PADI:** convite para "acompanhar as nossas atividades". Não é pedido de apoio. Ficou.

## Para a conversa principal
- **Inglês e espanhol de 6 itens não têm cópia no repositório:** exposição no metrô, Luzes do Norte, Sport Expo Show, boulder na Índia, lives e Monte Roraima (12 textos). O teste do `gravar.py` com a fila deste lote traz todos. Depois: `python3 -B monta.py <backup> --ler`.
- **O que procurar neles, para dizerem o mesmo que o português:**
  - metrô: nove vira dez fotógrafos; legenda no passado, sem o convite
  - Luzes do Norte: documentário no passado, em 2017
  - Sport Expo Show: embaixadores no passado
  - boulder: Hanuwantiya, distrito de Khandwa; Madhusudan Deepak Patidar
  - lives: "primeiros meses da pandemia"
  - Roraima: 2018 em vez de "recentemente"; parceria com a Força Aérea no passado; "expedições a pé"; legenda no passado
- **Links do Monte Roraima:** doze lojas e parceiros estão ligados por `t.umblr.com`, o redirecionador do Tumblr antigo, com código de rastreio. Vi isso no português de 22/12. Melhor link direto ou nenhum link, depois de abrir cada um. Não mexi.
- **A fila não usa "trocas".** O `gravar.py` só troca no campo `corpo`, que esta coleção não tem; com "trocas" ele para com erro antes de o robô guardar o backup. Segui o modelo do Histórico A: campo inteiro em `fieldData` e trava `antes_sha256`.
- Resumos (`subtitulo`) de 7 itens são curtos para o Google. Só acertei as maiúsculas.

## Não conferi
- **Sem fonte de fora:** participação no Sport Expo Show, exposição no metrô, limpeza do Roraima, lives, palestra no PADI e campeonato da Índia. Só o PADI Dive Festival, o Jal Mahotsav e o Aquele Abraço, como eventos, têm fonte.
- O texto de hoje no CMS em português de 7 itens: usei a página de 22/12 e o resumo de 25/12.
- As páginas no ar, os temas claro e escuro, os links e as hashtags.

## Passo a passo para gravar
1. Segunda leitura de `MUDANCAS.md`.
2. `gravar.py` com `ferramentas/cms/fila/historico-c-2026-12-26.json`, em **teste**. A fila está travada de propósito e só serve para ler.
3. `python3 -B monta.py <backup do teste> --ler`: refaz a fila com o texto do CMS e mostra inglês e espanhol. Pôr as trocas deles em `trocas.py` e rodar de novo.
4. `ferramentas/uma-foto/confere_trava.py`, com a fila e o mesmo backup. Gravar só com PODE GRAVAR.
