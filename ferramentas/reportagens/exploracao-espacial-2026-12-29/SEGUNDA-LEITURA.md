# Segunda leitura, cética (29/12/2026)

88 buscas na web. Nada foi publicado. A leitura das fontes foi pelo trecho que a busca mostra, não pela página inteira: `FONTES.md` diz quais.

## O que estava errado ou velho, e mudou nas quatro línguas
| Assunto | Antes | Agora |
|---|---|---|
| Voyager 1 | ainda calada | voltou a mandar dados: engenharia em 8/12, ciência em 19/12 |
| Gaganyaan | abril de 2027 ou depois | primeiro trimestre de 2027, pela resposta oficial ao Parlamento |
| Estação Espacial | sem a lei nova | o Congresso aprovou em 18/12/2026 o uso até setembro de 2032 |
| Starlink | 550 km, uns 160 países, 300 mil desvios | 480 a 550 km, 173 países e territórios, 355 mil desvios em 12 meses |
| Batida de 2009 | números sem fonte forte | quase 12 km/s e mais de 1.800 pedaços de 10 cm ou mais |
| Motor iônico | até 30 km/s | 20 a 41 km/s |
| Nuclear térmico | 8,5 km/s | 8,2 km/s |
| Titã, desenho | 60 km de gelo | 160 km de gelo duro (a fonte diz mais de 150) e gelo pastoso |
| V-2 e Dora | conta sem autor | conta de Neufeld, do Smithsonian; pelo menos 20 mil mortos em Dora |
| Laika | causa e data juntas | logo após o lançamento (1993) e, em 2002, a causa: calor, em horas |
| Primeiro foguete da Índia | parecia indiano | era americano; a vila cedeu a igreja |
| Alcântara | 37 títulos (dado de 2024) | quase 59% do território regularizado (11/2026) |
| Santos Dumont | sem fonte | 220 m em 12/11/1906, registro da FAI |

Também entraram: SCD-1 funcionando em 05/2026, sede da Agência Espacial Africana no Cairo (04/2025), Demoiselle de 56 kg sem o piloto, foguetes de Mysore de 1 a 2 km, pouso suborbital anterior da Blue Origin e o teste de reabastecimento do Starship no começo de 2027.

Na língua: frases com "it", "elle" e "no necesita" que pareciam falar da patinadora, e palavras literais demais em inglês, espanhol e francês.

## Fontes
De 120 para 147. A Wikipédia caiu de 37 para 9. `montagem/fontes_md.py` refaz o `FONTES.md`.

## Ainda com uma fonte só, ou fraca
- Pousos e reúso do Falcon 9: só Wikipédia, e as duas páginas contam diferente (669 e 688). O texto diz "mais de 660".
- Assinatura da lei da Estação pelo presidente: sem confirmação oficial. O texto só diz que o Congresso aprovou.
- 382 kg da Apollo, Uhuru, Ikaros e lixo espacial: uma fonte cada, a da própria agência.
- Artemis II: a ligação vai para a página da WAS. O número da Nasa, em milhas, bate.
- Distâncias mínimas de Marte, Júpiter e Saturno e distância de Proxima: sem fonte aberta.

## Testes
Montado de novo nas quatro línguas. `olha.py mede` em 16 combinações (4 línguas, 390 e 1280, claro e escuro): sem rolagem de lado, sem texto cortado ou sobreposto, um H1, contraste mínimo de 5,44 no claro e 6,51 no escuro.

Vistos a olho: páginas em inglês e espanhol e infográficos nas quatro línguas, por amostra de tamanho e tema, não todas as combinações. O mapa foi visto em inglês, escuro, nas duas larguras: os ícones dentro dos botões redondos aparecem minúsculos, quase um ponto. Pode ser só do ambiente de teste; conferir na página real.

## Fotos
As 13 que faltavam chegaram a `v1/leves-h` às 00:13 de 29/12, durante esta leitura. As 15 foram vistas no arquivo e as 14 do corpo também na página em português, claro, 390 e 1280. Legenda e texto alternativo batem com a imagem nas quatro línguas e nenhuma cabeça foi cortada. O teste com `FALTA=1`, que não põe desenho no lugar de foto ausente, não achou arquivo faltando. O corte da capa no topo da página não foi visto.

## O que não foi possível
- As quatro línguas foram lidas inteiras por um assistente de IA, não por falante nativo.
- O astrônomo deve ver `FALTA-ESPECIALISTA.md`.
