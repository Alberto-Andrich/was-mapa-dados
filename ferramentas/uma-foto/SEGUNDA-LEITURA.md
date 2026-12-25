# Segunda leitura: Uma foto, uma história (25/12/2026)

Li as 12 histórias inteiras nas 4 línguas. As correções seguras já estão em `historias-2026-12-25-b.json` (gerado por `aplicar_leitura.py`; a fila original não mudou). O veredito vale para o arquivo **-b**.

## Veredito por história
| História | Veredito | Motivo |
|---|---|---|
| Paepalanthus | PODE IR AO AR | Falta só confirmar o nome do forte (DUVIDAS.md) |
| Porta Aberta nas Alturas | PODE IR AO AR | Aviso de altitude é recomendado |
| Upside Down | PODE IR AO AR | |
| Vestidos e Tubarões | PODE IR AO AR | Aviso de mergulho recomendado; ver fato 1 |
| Nos Trilhos da Vida | NÃO PODE (falta o aviso) | O texto comemora que viajantes repetem a pose nos trilhos. Com "Não deite nem ande em trilhos: a linha pode estar em uso", pode |
| O Arco de Pedras Secas | PODE IR AO AR | Recomendo antes trocar "final da pandemia" (fato 2) |
| Onça-pintada | NÃO PODE (número sem fonte) | "20 mil indivíduos no Pantanal"; ver também o fato 3 |
| De Volta às Origens da Terra | NÃO PODE (erros de geologia) | Vulcões "extintos há milênios", pedra-pomes que surge "após secarem" e "Payún, também conhecido como Payún Matrú". O autor é o próprio Alberto: basta aprovar as trocas abaixo |
| Caiaque vs Lava | NÃO PODE (fato errado e risco) | "Único lugar do planeta" é falso; o ano é 2012 no texto e 2013 no campo; há duas versões do relato; falta o aviso de perigo |
| Pedalando na Água | PODE IR AO AR | |
| As Aparências Enganam | NÃO PODE (risco e data) | Diz que o Iêmen não é "ruim ou perigoso" sem avisar que é relato de 2008; a data do ataque aos espanhóis não fecha |
| Uma Manhã Especial | PODE IR AO AR | Confirmar a hora (fato 4) |

"NÃO PODE" vale para as 4 línguas. Em todas elas, a gramática e a tradução estão prontas.

## Trocas que liberam as histórias retidas (o dono ou o autor aprova; NÃO apliquei)
| História | Hoje | Proposta |
|---|---|---|
| Caiaque vs Lava | "o único lugar do planeta onde a lava escorre direto para o mar" | "um dos poucos lugares do planeta onde a lava escorre direto para o mar" |
| De Volta às Origens | "Embora estejam extintos há milênios, a desolação" | "Hoje eles estão adormecidos, e a desolação" |
| De Volta às Origens | "Algumas dessas rochas, após secarem, transformam-se na famosa pedra-pomes." | "Algumas dessas rochas, cheias de bolhas de gás, são a famosa pedra-pomes." |
| De Volta às Origens | "Entre eles, destaca-se o majestoso Cerro Payún, também conhecido como Payún Matrú." | "Entre eles, destacam-se o Cerro Payún e o Payún Matrú." |
| Onça-pintada | "No Pantanal, as pesquisas estimam que existam cerca de 20 mil indivíduos. É o local de maior densidade desse animal no mundo" | "O Pantanal é um dos locais de maior densidade desse animal no mundo". Atenção: mais adiante o texto fala das "pesquisas", e essa frase precisa de ajuste junto |
| Os avisos | | Ver a seção 2 do DUVIDAS.md; faltam as traduções |

## Fatos novos a confirmar (além dos do DUVIDAS.md)
1. **Vestidos e Tubarões:** o texto atribui a matança "em boa parte" à pesca fantasma (redes perdidas). A maior ameaça apontada pelos pesquisadores é a sobrepesca ([Pesquisa Fapesp](https://revistapesquisa.fapesp.br/em-50-anos-populacoes-de-tubaroes-foram-reduzidas-pela-metade-aponta-estudo/)). O autor quis dizer pesca predatória ou ilegal?
2. **O Arco de Pedras Secas:** "final da pandemia, em 2021", numa viagem que parece ser de abril. Abril de 2021 foi até então o mês com mais mortes por covid no Brasil, cerca de 82 mil ([Guardian Nigeria/AFP](https://guardian.ng/news/world/brazil-hits-82000-covid-deaths-in-april-new-monthly-record/)). Pode ferir quem perdeu alguém. Sugestão: "Era 2021, em plena pandemia, e as restrições ainda eram muitas."
3. **Onça-pintada:** "já esteve na lista dos ameaçados e hoje está na dos vulneráveis" passa a ideia de que saiu da ameaça. Vulnerável é uma das categorias de ameaça. Além disso, "13 animais distintos" são 13 onças ou 13 espécies? As traduções mantiveram a dúvida.
4. **Uma Manhã Especial:** acordaram às 4h e viram o nascer do sol. Em El Chaltén, ele nasce às 8h48 em 25 de abril ([sunrise-sunset.org](https://sunrise-sunset.org/ar/el-chalten)) e às 9h40 em 6 de junho ([timeanddate](https://timeanddate.com/astronomy/@6690180)). A hora ou a época está certa?
5. **O Arco de Pedras Secas:** "do modelo" se refere a Lud Ivo. É "do modelo" ou "da modelo"? Muda em português e espanhol. E "sargos" virou "grunts" em inglês, mas "sars" em francês, que são peixes de outra família: que espécie é?
6. **Nos Trilhos da Vida:** o texto põe os trilhos dentro do salar. De memória, sem fonte aberta, a ferrovia passa pela borda. Vale perguntar ao Arthur.

## Pode machucar alguém
Concordo com a tabela do DUVIDAS.md. Acrescento:
- **Pedalando na Água:** água de enchente esconde buracos, correnteza e fio elétrico. Sugiro uma linha: "Não entre de bicicleta em via alagada."
- **As Aparências Enganam:** a palavra-chave "Islamismo Radical" está numa página com o rosto de soldados reais. Sugiro tirar.
- **Caiaque vs Lava:** a palavra-chave "Surf na Lava" não corresponde ao texto e atrai imitação. Sugiro tirar.

## Conferido
- 48 itens: tags fechadas, nenhum link, nenhum travessão, nenhuma aspa reta, mesmos parágrafos e mesmos números nas 4 línguas.
- Francês: espaços antes de : ; ! ? e dentro das aspas « » corretos.
- Título e local iguais entre a fila e `resumos.json`. O slug é o mesmo nas 4 línguas.
- `historia` e `historia-html` têm o mesmo texto nos 48 itens, antes e depois das correções.
- Sem português sobrando. "Forte de Moeda", "sempre-vivas", "mar de fora" e "Águas Selvagens" ficaram de propósito; os três últimos têm explicação ao lado.

**Não conferi:** as fotos nem a página no ar. O texto antigo completo não está no repositório: comparei só com os trechos do ANTES-DEPOIS.md.

## Resumos (`resumos.json`, fora do script; aplicar à mão)
| Língua | História | Campo | Antes | Depois | Motivo |
|---|---|---|---|---|---|
| pt | escoltado-no-iemen | alt | Soldados do exército do Iêmen posam ao redor da bicicleta e no carro que escoltaram Arthur Simões | Soldados do exército do Iêmen que escoltaram Arthur Simões posam ao lado da bicicleta e no carro | concordância; trocar também em `historias-2026-12-25-alt.json` |
| pt | vestidos-e-tubaroes | seo_descricao | um alerta contra a matança da espécie | um alerta contra a matança desses animais | há mais de uma espécie |
| pt | caiaque-vs-lava | resumo | Socci registra tudo | Alexandre Socci registra tudo | nome completo, como nas outras línguas |
| es | pedalando-na-agua | resumo | rutas inundadas | carreteras inundadas | igual ao texto |
| fr | porta-aberta-nas-alturas | resumo | par -20 °C | par environ -20 °C | faltava o "cerca de" |

## Correções aplicadas no arquivo -b (48)
As do campo `historia` valem também para `historia-html`.

### Português (20)
| Língua | História | Campo | Antes | Depois | Motivo |
|---|---|---|---|---|---|
| pt | paepalanthus | keywords | Sempre Viva | Sempre-viva | hífen obrigatório |
| pt | nos-trilhos-da-vida | historia | e pedi para fazer a foto | e pedi que fizesse a foto | "pedi para fazer" deixava dúvida sobre quem fez a foto |
| pt | nos-trilhos-da-vida | historia | e paz, que não era bem a mensagem | e paz, o que não era bem a mensagem | o "que" retoma a frase inteira |
| pt | o-arco-de-pedras-secas | historia | pequenas caverninhas | pequenas cavernas | diminutivo repetido |
| pt | o-arco-de-pedras-secas | historia | sem buscar o colorido que já é a rotina de sempre | sem buscar o colorido de sempre | "rotina de sempre" é redundante e "rotina" já aparece antes |
| pt | o-arco-de-pedras-secas | historia | Na vida marinha mais abundante, podemos citar | Entre a vida marinha mais abundante, podemos citar | regência |
| pt | o-arco-de-pedras-secas | historia | não deixava ninguém se aproximar tanto | não deixava ninguém se aproximar muito | "tanto" pedia uma comparação |
| pt | onca-pintada | historia | que as pesquisas erraram quanto | que as pesquisas tinham errado quanto | tempo verbal |
| pt | onca-pintada | keywords | Panthera Onca | Panthera onca | nome científico |
| pt | onca-pintada | keywords | Exploração.⏎. | Exploração. | ponto e linha sobrando |
| pt | de-volta-as-origens-da-terra | historia | Caminhar, em alguns dos vulcões, por entre os labirintos esculpidos pela erosão natural é uma experiência única. | Em alguns dos vulcões, caminhar por entre os labirintos esculpidos pela erosão natural é uma experiência única. | ordem mais clara |
| pt | de-volta-as-origens-da-terra | historia | uma autêntica aventura de exploração, digna | uma autêntica aventura, digna | "explorar... exploração" na mesma frase |
| pt | caiaque-vs-lava | historia | para pegar uma luz boa para fotografar a lava | para pegar uma luz boa e fotografar a lava | "para... para" |
| pt | caiaque-vs-lava | historia | Foi uma ação de reflexo no momento. | Foi um ato reflexo, do momento. | expressão correta |
| pt | caiaque-vs-lava | historia | mas até hoje ainda a vendo | mas até hoje a vendo | "até hoje ainda" é redundante |
| pt | pedalando-na-agua | historia | até que chegasse um novo cartão do Brasil | até o novo cartão vir do Brasil | repetia "até que chegasse um novo" da frase anterior |
| pt | pedalando-na-agua | historia | eu poderia definir monções como | eu poderia definir as monções como | falta o artigo |
| pt | escoltado-no-iemen | historia | estava ali e era o segundo país com mais armas por habitante do mundo | estava ali e o Iêmen era o segundo país do mundo com mais armas por habitante | do jeito que estava, o sujeito era "o islamismo" |
| pt | escoltado-no-iemen | historia | bastava eu apontar minha câmera para eles para obter sorrisos | bastava eu lhes apontar a câmera para obter sorrisos | "para eles para obter" |
| pt | escoltado-no-iemen | historia | Todos pararam o que estavam fazendo | Eles pararam o que estavam fazendo | repetia o "todos" da frase anterior |

### Inglês (8)
| Língua | História | Campo | Antes | Depois | Motivo |
|---|---|---|---|---|---|
| en | nos-trilhos-da-vida | historia | so I asked for the photo to be taken | so I asked them to take the photo | acompanha o português corrigido |
| en | o-arco-de-pedras-secas | historia | which I didn’t know yet | which I had yet to visit | natural em inglês |
| en | onca-pintada | historia | the research had got the population density | the research had gotten the population density | inglês americano, como no resto |
| en | de-volta-as-origens-da-terra | historia | a genuine adventure of exploration, worthy | a genuine adventure, worthy | acompanha o português corrigido |
| en | caiaque-vs-lava | historia | because there was no water in the waterfalls | because the waterfalls were short of water | o original diz "falta de água", não ausência total |
| en | escoltado-no-iemen | historia | was there, and it had the second-highest number | was there, and Yemen had the second-highest number | "it" ficava ambíguo |
| en | uma-manha-especial | historia | a mixture of conquest, of overcoming limits | a mixture of achievement, of overcoming limits | "conquest" é conquista militar |
| en | uma-manha-especial | historia | what I felt at that dawn | what I felt that dawn | natural em inglês |

### Espanhol (12)
| Língua | História | Campo | Antes | Depois | Motivo |
|---|---|---|---|---|---|
| es | porta-aberta-nas-alturas | historia | adrenalina y arrebato | adrenalina y éxtasis | "arrebato" lembra ataque de raiva |
| es | sol-sob-a-agua | historia | quedó en evidencia y dio | resaltó y dio | "quedar en evidencia" é passar vergonha |
| es | nos-trilhos-da-vida | historia | la paz, que no era precisamente | la paz, lo que no era precisamente | acompanha o português corrigido |
| es | o-arco-de-pedras-secas | historia | con la bellísima Pedras Secas como protagonista, que yo aún no conocía | que tendría como protagonista a la bellísima Pedras Secas, que yo aún no conocía | "que no conocía" ficava ligado a "protagonista" |
| es | o-arco-de-pedras-secas | historia | sin buscar el colorido que ya es la rutina de siempre | sin buscar el colorido de siempre | acompanha o português corrigido |
| es | de-volta-as-origens-da-terra | historia | Caminar, en algunos de los volcanes, entre los laberintos | En algunos de los volcanes, caminar entre los laberintos | acompanha o português corrigido |
| es | de-volta-as-origens-da-terra | historia | una auténtica aventura de exploración, digna | una auténtica aventura, digna | acompanha o português corrigido |
| es | caiaque-vs-lava | historia | un nativo nos llamó para conocer | un lugareño nos invitó a conocer | natural em espanhol; igual a "local" (en) e "habitant" (fr) |
| es | caiaque-vs-lava | historia | para tener buena luz para fotografiar la lava | para tener buena luz y fotografiar la lava | "para... para" |
| es | escoltado-no-iemen | historia | estaba allí y era el segundo país con más armas por habitante del mundo | estaba allí y Yemen era el segundo país del mundo con más armas por habitante | acompanha o português corrigido |
| es | escoltado-no-iemen | historia | Todos dejaron lo que estaban haciendo | Dejaron lo que estaban haciendo | repetia "todos juntos. Todos" |
| es | uma-manha-especial | historia | una mezcla de conquista, superación | una mezcla de logro, superación | "conquista" soa militar |

### Francês (8)
| Língua | História | Campo | Antes | Depois | Motivo |
|---|---|---|---|---|---|
| fr | porta-aberta-nas-alturas | historia | par le dessus | d’en haut | expressão natural |
| fr | vestidos-e-tubaroes | historia | car elle y travaille depuis longtemps | car elle travaille dans ce domaine depuis longtemps | "y" parecia dizer "nas Bahamas" |
| fr | nos-trilhos-da-vida | historia | cette image a pris sa propre vie | cette image s’est mise à vivre sa propre vie | cópia da expressão portuguesa |
| fr | o-arco-de-pedras-secas | historia | une excellente visibilité la plus grande partie de l’année | une excellente visibilité pendant la plus grande partie de l’année | falta a preposição |
| fr | o-arco-de-pedras-secas | historia | sans chercher les couleurs vives qui sont déjà la routine de toujours | sans chercher les couleurs vives de toujours | acompanha o português corrigido |
| fr | de-volta-as-origens-da-terra | historia | se transforment en la fameuse pierre ponce | deviennent la fameuse pierre ponce | "en la" não se usa |
| fr | de-volta-as-origens-da-terra | historia | une authentique aventure d’exploration, digne | une authentique aventure, digne | acompanha o português corrigido |
| fr | uma-manha-especial | historia | un mélange de conquête, de dépassement | un mélange de réussite, de dépassement | "conquête" soa militar |
