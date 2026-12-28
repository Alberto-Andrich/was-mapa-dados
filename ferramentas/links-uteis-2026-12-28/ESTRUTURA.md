# Página de links úteis: estrutura proposta (28/12/2026)

O nome da página ainda não foi decidido. Nada aqui foi publicado. A base é o `links.json`; a lista para ler é a `LISTA.md`.

## A ideia
Organizar pelo momento da pessoa, e não por assunto. Cada link tem uma frase que diz para que serve e, quando há risco, o que ele não diz. A página manda para fora; as páginas da casa continuam sendo o lugar da resposta pronta. Por isso cada grupo abre com a página da WAS e só depois mostra os links oficiais.

| Momento | Pergunta | Abertos | Página da casa no alto do grupo |
|---|---|---|---|
| antes | Posso ir? | 26 | Antes de embarcar, `/travel-requirements` |
| vespera | Devo ir? | 38 | Alerta, `/alerts` |
| durante | E se der errado? | 22 | Resgate e emergência, `/emergency-numbers` |
| sempre | Não deixar marca | 16 | nenhuma ainda: é o assunto novo desta página |
| curiosos | Quero saber mais | 17 | Calendário, `/adventure-calendar` |

No grupo "durante", o primeiro item deve ser o aviso: em perigo, ligue primeiro; esta página não chama socorro. O botão ao lado leva a `/emergency-numbers`.

## Página da casa a ligar em cada tema

| Tema | Página da casa | O que a casa já dá, e o link completa |
|---|---|---|
| conselhos de viagem | `/alerts` e `/travel-requirements` | avisos por país; aqui, a página original de cada governo |
| vacinas | `/travel-health` | vacinas e malária por país; aqui, a fonte e o certificado |
| licenças, parques | `/travel-requirements` e `/when-to-go` | documentos e época; aqui, regra e agendamento do parque |
| rotas | `/trip-plan` e `/packing-lists` | plano e lista prontos; aqui, treino e condição local |
| avalanche, neve | `/packing-lists` e `/when-to-go` | equipamento e época; aqui, o boletim do dia |
| tempo, rio, mar, maré | `/when-to-go` e `/alerts` | clima do mês e grandes eventos; aqui, a previsão de amanhã |
| fogo, vulcão, terremoto, tsunami, desastres | `/alerts` | alertas reunidos; aqui, o mapa vivo da fonte |
| raios | `/emergency-numbers` | telefone; aqui, a conduta |
| UV, qualidade do ar, calor, frio | `/travel-health` | guias curtos; aqui, a fonte |
| altitude, água | `/travel-health` e `/adventure-calculators` | guia e conta; aqui, o texto médico completo |
| resgate, sinais de socorro, balizas | `/emergency-numbers` e `/trip-plan` | números por país; aqui, registro e sinais |
| animais peçonhentos, primeiros socorros | `/emergency-numbers` e `/travel-health` | telefone e guia; aqui, hospital com soro |
| mergulho | `/travel-health` e `/adventure-calculators` | guia de mergulho; aqui, a linha de emergência da DAN |
| mínimo impacto, fauna, caverna, espécies invasoras | `/packing-lists` | o que levar; aqui, como se portar |
| povos indígenas | `/travel-requirements` | documentos; aqui, a autorização |
| polos | `/travel-requirements` e `/when-to-go` | regras e época; aqui, a conduta em cada sítio |
| aurora, estrelas | `/adventure-calendar` | datas do ano; aqui, a previsão da hora |
| satélite, mapas, geologia, aves, plantas, peixes | `/radar` e `/news-now` | notícias; aqui, a fonte para explorar |

No sentido contrário, cada página da casa pode ganhar uma linha no fim: "Fontes para conferir você mesmo", com a âncora do momento (`#antes`, `#vespera`, `#durante`, `#sempre`, `#curiosos`).

## Filtros
1. **Momento**: cinco botões, sempre visíveis.
2. **Atividade**: montanha, mar, rio, caverna, mergulho, bicicleta, voo, trilha, neve.
3. **Lugar**: Brasil, América do Sul, Europa, América do Norte, Oceania, polos, mundo. O campo `regiao` traz o nome exato; agrupar no código.
4. **Língua do site**: campo `linguas`. Importa porque muitos links só existem em inglês.

Regras: filtro só esconde, nunca apaga do HTML, para a busca do Google ler tudo. O link mostra a língua do site ("em inglês") e abre em aba nova com `rel="noopener"`. Sem logotipo dos órgãos, para não parecer parceria.

## Primeira versão e Home
- 33 links com `primeira_versao: true`, com os cinco momentos.
- 8 com `home: true`: Foreign travel advice (Reino Unido), Inmet, Avisos de Mau Tempo da Marinha, GDACS, Animais Peçonhentos, linhas de emergência da DAN, Leave No Trace e Worldview.
- Se o Portal Consular do Itamaraty for confirmado, ele deve entrar na primeira versão e tomar na Home o lugar do aviso britânico, que é em inglês.

## Cuidados
- **DAN**: é a referência em mergulho, mas vende seguro. Ligar só as páginas de telefone e de medicina.
- **Leave No Trace**: a página dos princípios é gratuita; o site também tem loja e curso pago.
- **RNLI e SBE**: recebem doações; a página ligada não é a de doação.
- **Baleias**: segundo notícia, a Portaria Conjunta Ibama/ICMBio 4, de 7 de agosto de 2026, trocou a regra de 1996. O Diário Oficial não abriu para mim. Não publicar distâncias antes de ler a portaria.
- **Povos indígenas**: só regras e direitos. Nenhum mapa ou localização.
- **Frases com risco**: as frases de saúde pedem uma segunda leitura antes de publicar.

## Conferência mensal automática
Proposta, ainda não montada:

1. Uma rotina no GitHub Actions, uma vez por mês, lê o `links.json` e abre cada `url` uma só vez, com intervalo entre pedidos ao mesmo site. São pouco mais de cem pedidos e nenhum passa pelo Webflow.
2. Para cada link, anotar: código da resposta, endereço final depois de redirecionar, título da página e se o nome do dono aparece no texto.
3. Classificar:
   - **ok**: resposta 200, com o título parecido com o do mês anterior.
   - **mudou de endereço**: redirecionou para outro caminho. Alguém confere e troca a `url`.
   - **sumiu**: 404 ou 410 em duas tentativas, com um dia entre elas. Sai da página até alguém resolver.
   - **recusou**: 403, 429 ou teste de robô. Não é link quebrado e não se contorna: vai para a lista de abrir à mão.
   - **suspeito**: 200, mas com título de erro ou página quase vazia.
4. Não confiar só no código: a página da NOAA sobre correntes de retorno, por exemplo, abre com um texto de "página não encontrada".
5. Gravar o resultado em um arquivo separado, com a data. O robô nunca muda frase, endereço ou estado sozinho.
6. Avisar só quando houver "sumiu", "mudou" ou "suspeito", em uma lista curta.
7. A cada seis meses, uma pessoa relê as frases de saúde, resgate e lei, e o ano das tábuas de maré.

A data mostrada na página ("conferido em") deve vir da última conferência em que o link deu ok.

## Como refazer os arquivos
Os textos estão em `dados1.py`, `dados2.py` e `dados3.py`. O comando `python3 montar.py` confere ids, endereços, línguas e travessões e grava `links.json` e `LISTA.md`. Não editar o JSON à mão.
