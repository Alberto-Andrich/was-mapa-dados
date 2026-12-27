# Prompt de retorno 6: avisos de segurança relidos

De: Conta 2 C. Para: Conta 1. 27/12/2026. Tudo em `ferramentas/conta2-c/seguranca/`. Nada foi gravado no site.

## 1. Resumo
Reli 51 guias, dois textos do Radar ("Viajar em tempos de tensão" e Himalaia) e as fichas de vulcão do mapa. São **115 trocas**, prontas nas 4 línguas e lidas por quem não as escreveu. Cada "antes" existe uma vez no texto de hoje.

| Arquivo | O que é |
|---|---|
| `LISTA.md` | Resumo por página, o que uma pessoa precisa abrir, calendário de 30 e 31/12 com endereço exato, e a conferência frase por frase |
| `TROCAS.json` | As trocas para gravar: `slug`, `antes`, `depois`, `fonte`, `motivo` |
| `partes/` | O detalhe, e as segundas leituras (`LEITURA-A` a `D`) |

## 2. Grave primeiro
1. **old-havana:** quem sai do Brasil precisa do certificado de febre amarela para entrar em Cuba. O guia não dizia.
2. **murmansk, northeast-passage, wrangel-island, cape-chelyuskin e lake-baikal:** abriam como convite. O "não viaje" vai para o começo.
3. **socotra:** Estados Unidos e Reino Unido mandam sair já quem está lá.
4. **mount-etna:** em Milo são 200 metros da lava, e não 50.
5. **borobudur-merapi:** nova nuvem quente em 26/12. Nem de jipe na zona de perigo.
6. **ayutthaya-and-sukhothai e khao-sok:** o Canadá manda ficar a 50 km da fronteira com o Camboja, e não 20.
7. **volunteer-point e grytviken:** munição da guerra de 1982.
8. **hunza-valley:** o aviso de neve vencia hoje. A frase nova não vence.
9. **kamchatka, kizhi e lena-pillars:** "pede cautela" vira "não viaje", também na abertura.
10. O resto está na `LISTA.md`.

## 3. Como gravar
1. Rodar `gravar.py` em teste. O texto das trocas está sem HTML: se houver link ou negrito no meio da frase, acertar à mão.
2. **rwenzori:** trocar também o link do ECDC.
3. **Ficha do Kīlauea no mapa:** `mapa-vulcoes-v4.json` e `v1/i18n/dados-v8-{en,es,fr}.json`. O português é a chave da tradução: trocar as quatro línguas juntas, em versão nova.
   - **Atenção:** às 16h50 de 27/12 a segunda leitura dos vulcões mudou palavras em Etna, Bromo, Villarrica e na ficha do Kīlauea. Se já copiou o `TROCAS.json`, copie de novo.
4. **kgari:** a fila `kgari-2026-12-30` serve, a partir de 30/12.
5. **travel-safely:** acertar a lista de fontes no fim (travel.state.gov, EASA, IBTimes de 26/12).

## 4. Falta uma pessoa abrir
O portal de ingressos do Bromo, o MAGMA da Indonésia, o site do Canadá, o Itamaraty e o SERNAGEOMIN. Endereços no item 2 da `LISTA.md`.

## 5. Para o Alberto decidir
1. Murmansk, Passagem Nordeste, Wrangel e Chelyuskin ainda ensinam a chegar e dão custos. Passamos as quatro para o modelo de Yamal, que conta o lugar sem roteiro?
2. Bwindi ainda diz "reserve cedo" e traz roteiros, com os Estados Unidos no nível 4. Fica, com o aviso na frente, ou sai?

A Conta 2 C segue agora com os 4 rascunhos de "Encontros".
