# Lote 10, Histórico C: segunda leitura (26/12/2026)
**Resultado: PODE GRAVAR** (`confere_trava.py`, 29 itens-língua, contra o backup `historico-c-2026-12-26-1812.json.gz`). Nada foi gravado.

## Números
- Lidos: 31 textos do CMS (8 páginas em pt, en e es; 7 em fr).
- Fila: 29 itens-língua, 179 trocas: 94 da primeira leitura, 37 novas em inglês e espanhol e 48 links (12 em cada língua).
- Sem troca, fora da fila: Aquele Abraço em inglês, espanhol e francês. O francês dele não veio no backup do teste; li a cópia de 25/12 e já fala das duas praias.
- As 94 trocas da primeira leitura casaram com o texto atual do CMS, cada uma uma vez só. **Nenhuma foi descartada.**

## Mudou: inglês e espanhol dos 6 itens que faltavam
- **Metrô:** nove vira dez fotógrafos (o texto dá dez nomes); legenda no passado; sai o convite.
- **Luzes do Norte:** documentário no passado, em 2017, sem dizer se saiu; quilômetros ao lado das milhas; grau Celsius com o sinal certo.
- **Sport Expo Show:** embaixadores no passado.
- **Boulder na Índia:** Hanuwantiya, distrito de Khandwa; nome inteiro de Madhusudan Deepak Patidar.
- **Lives:** "primeiros meses da pandemia" no lugar do começo do lockdown.
- **Monte Roraima:** "Em 2018" no lugar de "recentemente"; parceria com a Força Aérea no passado; expedições a pé; legenda no passado.
- Busca por palavras portuguesas nos textos em inglês e espanhol: só nomes próprios.

## Mudou: links do Monte Roraima (iguais nas 4 línguas)
| Loja ou parceiro | Fica | O que vi em 26/12/2026 |
|---|---|---|
| Curtlo, Velodrome, Toca do Mergulhador, Jornada Sub, Decathlon, Jasper | link direto | aberto: é a própria empresa, em atividade |
| DreamPass, E-Militar, On The Rocks Aventuras | só o texto | o site não respondeu |
| Serra Adventure | só o texto | o site devolveu erro |
| SBR Café (Facebook) | só o texto | o Facebook não deixa ler |
| Roraima Adventures (`roraima-brasil.com.br`) | só o texto | abre uma página padrão da hospedagem, sem conteúdo. O endereço era o da agência, pela Folha de Boa Vista |

Marcela Lins Expedições (Facebook) e Casa Marlin não passavam pelo Tumblr: não mexi nem abri.

## Fontes conferidas
- **PADI Dive Festival:** abri a [Brasil Engenharia, 3/8/2016](https://brasilengenharia.com/portal/eventos/16961-sao-paulo-boat-show-estreia-no-novo-sao-paulo-expo-recheado-de-lancamentos-nauticos-de-6-a-11-de-outubro?format=pdf). Confere: de 6 a 11/10, junto com o São Paulo Boat Show, e anunciado como o maior e mais completo da América Latina. É anúncio, não balanço; o texto diz "era anunciado". A fonte fala em palestras e exposição de produtos, não em "oficinas técnicas", que já estava no nosso texto. Não mexi.
- **Metrô:** a busca não achou notícia da mostra. Estações, datas, "36 fotografias" e "quatro meses" continuam só com a palavra da WAS.
- As outras fontes do `MUDANCAS.md` não foram reabertas.

## Só anotado, sem mudar
- **Índia:** o texto ainda diz "Campeonato Nacional", nas 4 línguas; a fonte da primeira leitura põe o nacional da federação em Bengaluru, encerrado em 20/12/2016. Pergunta 1 em `PERGUNTAS.md`.
- **Luzes do Norte:** o ano de 2017 vem da data da página. Se o documentário saiu, "propunha" e "prometia" pedem nova frase. A fala do presidente ainda diz "este documentário é", por ser citação.
- **Aquele Abraço:** nome do Simão, sem mudança.
- **Monte Roraima:** a página é de 23/6/2018 e já conta a limpeza até 28/6 como feita. Sem número de lixo.
- **Inglês e espanhol das lives:** "virtual live sessions" e "transmisiones virtuales en vivo" ficaram; não é erro.

## O que mudou nas ferramentas
- `trocas.py`: trocas novas e a lista `LINKS`. Quem confirmar uma loja troca `False` por `True` e roda `monta.py` de novo.
- `monta.py`: troca os links do Tumblr e confere que nenhuma outra etiqueta mudou; língua que o teste não leu e não tem troca fica fora da fila.

## Para gravar
Se alguém mexer nestas páginas antes, repetir o teste, `monta.py <backup>` e `confere_trava.py`. Não vi as páginas no ar nem os temas claro e escuro.
