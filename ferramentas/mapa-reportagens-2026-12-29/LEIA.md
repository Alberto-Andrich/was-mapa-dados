# Camada "Grandes reportagens" no Mapa da aventura (29/12/2026)
**Nada foi publicado.** Está pronta em `saida/`: mapa v115 (= v114 + a camada) e 4 arquivos de pontos.

## O que o leitor vê
- Uma linha nova no painel, "Grandes reportagens", que **começa desligada**. Com ela desligada, o mapa inicial fica igual ao v114 (comparado por programa).
- Ligada: ícone de folha de papel, filtro por reportagem e o botão "Ver só as reportagens no mapa". De longe os pontos entram nos círculos, como nas outras camadas.
- Cartão: lugar, frase, "Ler a reportagem". Lugar citado em várias reportagens é um ponto só, com todas no mesmo cartão (Gjøa Haven tem três).
- O cartão liga sozinho ao guia, às outras fichas do lugar e a "Quem passou por aqui". Mostra o aviso oficial quando o guia ou o país tem um.
- A busca acha os pontos mesmo com a camada desligada; o lugar aberto aparece no mapa.
- Links: `/world/adventure-map?f=reportagens` abre só a camada; `&cat=languages-in-contact` abre só uma reportagem.

## O que entra agora
17 reportagens no ar, 117 lugares. As seis em leitura estão em `false`, e nem o texto delas vai para `saida/`. Com todas, são 246 lugares.
- "Onde é o fim do mundo?": os 33 pontos, com link para o capítulo.
- As outras 16: só lugares com um fato para contar. Frases já publicadas no mapa da reportagem ou nas paradas de rota deste mapa, ou escritas aqui a partir dessas notas. O link vai ao alto da página, sem âncora.
- Lugares a até 7 km viram um só.

## Publicar
1. Copiar e subir:
```
mkdir -p v1/mapa-aventura/reportagens
cp ferramentas/mapa-reportagens-2026-12-29/saida/mapa-aventura-v115.js v1/mapa-aventura/
cp ferramentas/mapa-reportagens-2026-12-29/saida/reportagens/reportagens-1-*.json v1/mapa-aventura/reportagens/
```
2. Esperar o Worker responder 200 nos 5 arquivos.
3. Rodapé da página do mapa (id `6b072e4ec1da4130bfc80325`): trocar `mapa-aventura-v114.js` por `mapa-aventura-v115.js`. Se a linha tiver `integrity`, trocar também (soma abaixo).
4. Publicar no espelho e olhar: ligar a camada, abrir Gjøa Haven e Ushuaia, claro e escuro, celular e computador. Depois, oficial.

**Desfazer:** voltar a linha para `mapa-aventura-v114.js`. Os arquivos novos podem ficar.

Se o v115 já tiver sido usado por outra mudança: `python3 -B gerar.py --base <o do ar> --mapa <novo>`.

## Liberar uma reportagem (ex.: "Línguas em contato")
Só depois de a página dela estar no ar.
1. Em `interruptor.json`, trocar `false` por `true` na linha dela.
2. `python3 -B ferramentas/mapa-reportagens-2026-12-29/gerar.py --dados 2 --mapa 116 --base 115` (sempre números novos; o programa recusa os que já estão em `v1/`).
3. Publicar como acima, com `reportagens-2-*` e `v116`.

Tirar uma do mapa: o mesmo, com `false`. Os pontos vêm do corpo que `worker/corpos.js` aponta: texto corrigido na reportagem entra ao gerar de novo.

## Arquivos
| Arquivo | O que é |
|---|---|
| `interruptor.json` | liga e desliga cada reportagem |
| `dados.py` | nomes curtos, capítulos, frases das 16 antigas |
| `camada.js`, `trocas.py` | a camada e onde ela encaixa no mapa |
| `gerar.py` | junta tudo em `saida/` (`--todas`: só para teste, em `saida-teste/`, que não vai para o repositório) |
| `teste/tela.py` | `MAPLIBRE=<dist do maplibre-gl 5.24> python3 -B teste/tela.py <pasta> saida pt,fr 390,1280` |

Peso: 9 KB por língua, comprimido, pedido depois que o mapa apareceu; 7 KB a mais no script. Se o arquivo de pontos falhar, a linha some do painel e o resto segue.

Somas do v115:
```
mapa-aventura-v115.js sha384-8elalCAgpC0FVThgvZPvlg3FqV/RoxDaXPVejJOfkzyx6d0U14qShPad9HT2hs3a
reportagens-1-en.json sha384-HLOJ9r0HC51FPEp6oENi4RedJsnNfU65Qud9u/nxvo/bScA34uq7Gqe9X93pcJUq
reportagens-1-es.json sha384-hdijtZImgKD+iAm9Dv0o036CytSKg/5w3UmS+aRJDTj1lt7DGSxP9VKT2DyuJ69B
reportagens-1-fr.json sha384-SX4sn1ZMl/DWER7J9i+2UaphXnGbxKJaX438PFqUXDWl1Q+bZRITbjLhTaY4mVgl
reportagens-1-pt.json sha384-zpF/E4AJvERRHrpdjbmIcaXnJJg6BmGjpekJ1tAU2hzIE9yaPmXt3voGMojbj83Q
```

## Conserto que veio junto
Perto dos polos, o ponto aberto aparecia duas vezes, um sobre o outro. Valia para qualquer camada; corrigido (última troca de `trocas.py`).

## Conferido
- Chromium, 390 e 1280, claro e escuro, pt e fr, com as 17 e com as 23; en e es em 390, com as 17. Sem erro de script, sem rolagem de lado, contraste mínimo 6,86. Telas olhadas por amostra. O mapa é sempre escuro; no tema claro mudam o painel e os botões.
- Arquivo de pontos ausente: a linha some, sem erro. Liberação de "Línguas em contato" ensaiada numa cópia: v116 gerado certo.

## Não conferido
- Celular de verdade, satélite, menu do site por cima, modo globo com esta camada, página real e as âncoras nela.
- As frases das 16 antigas repetem o que o site já diz; nenhuma fonte foi aberta de novo.
- Haiti, Nigéria e Paquistão (três pontos das seis): o mapa não tem aviso oficial pronto desses países, e os cartões saem sem aviso, salvo se o guia do lugar tiver. Resolver antes de liberar "Línguas em contato" e "Física da viagem".
- Em en, es e fr, o contador do filtro mostra "1 de 23" em português. Já é assim nas outras camadas.
