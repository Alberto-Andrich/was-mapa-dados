# Segunda leitura das traduções dos mapas (26/12/2026)

Lidos: `termos.txt` inteiro em en, es e fr, as 165 traduções que o montador faz sozinho, `cavernas-fr.txt`, `nomes-proprios.json`, os 2.273 textos que ficaram sem tradução e `conhecendo-alts-1.1.0.js` (este sem mudança). O guia de cada texto duvidoso foi conferido.

## Perigo e acesso
| Texto (guia) | Antes | Agora |
|---|---|---|
| Pererov, passagem fechada (Belovezhskaya) | crossing closed / paso cerrado / passage fermé | border crossing closed / paso fronterizo cerrado / poste-frontière fermé |
| Third Bridge fechada desde a cheia (Moremi) | es cerrada, fr fermée | es cerrado, fr fermé (ponte é masculino) |
| Estrada aberta o ano todo, com tempo bom (Yellowstone) | es con buen tiempo, fr par beau temps | es si el tiempo lo permite, fr si la météo le permet |
| Travessia a pé (Lençóis) e fim da travessia (Veadeiros) | en crossing | en trek |

## Sentido errado
- Mirante do pan (Etosha): em espanhol dizia "mirante do pão" (*Mirador del pan*). Agora *Mirador del salar* e *Belvédère de la cuvette salée*.
- RESERVA (Denali): en RESERVE para PRESERVE, a categoria oficial.
- Kotik e Beto Pandiani (fr): "a accompagné" para "a servi de bateau d’appui à".
- Rio Iguaçu (fr): *fleuve* para *rivière* (deságua no Paraná). Rio Limpopo e Rio Preguiças: *rivière* para *fleuve* (deságuam no mar).
- Mar de Fora (Noronha, fr): agité para agitée.
- Galápagos (es): "de la tierra" para "de la superficie terrestre".

## Nomes
- Monte Loura (Fouta Djallon): Mount Loura, Mont Loura.
- Caverna do Diabo (PETAR): fica o nome e a tradução entre parênteses, como na camada Cavernas.
- Trilhas dos Saltos e dos Cânions (Veadeiros): saía meio em português nas 3 línguas.
- Senhor do Bonfim: Église du Bonfim. Chimantá (es): Macizo del Chimantá. Manu (fr): sem acento, igual nos 3 lugares. Jökulsárlón (fr): plage des Diamants.
- Visitor Center para Visitor Centre, como no resto dos mapas.
- Saíram da lista de nomes próprios e foram traduzidos: Cascada de Basaseachi, Chute de Ditinn, Parc national de Taï, Reserva de la Biosfera Mariposa Monarca, Laguna Ojo de Liebre e RIO DE JANEIRO (só es). Também "Clima" (Utqiagvik, fr), que tinha escapado.
- Francês, números: o espaço fino dos milhares não existe na letra do mapa e o rótulo saía "22270 km²". Agora é o espaço comum não separável: "22 270 km²".
- Francês: espaço antes de dois-pontos nas rotas de Aleixo Belov, raies manta em Kona, "État de Bahia" nas cavernas.

## Camadas novas
- `mapa-cavernas-v5.json`: a v4 com francês. Faltavam 215 textos além dos 94; foram traduzidos por mim em `cavernas-fr-resto.txt` e **não têm segunda leitura**. Inglês, espanhol e português iguais aos da v4.
- `dados-v5-en/es/fr.json`: a v4 com os 9 continentes e regiões dos Destaques.
- Onde trocar: `LEIA.md`, seção Camadas.

## Ficou como estava
- Nomes de cidade que o próprio guia em português escreve em inglês ou na língua local (Athens, Beijing, Timbuktu, Venezia, Napoli). Em es e fr há forma consagrada (Atenas, Pekín, Tombouctou), mas é decisão para o guia todo, não só para o mapa.
- "Rota Polar" (Tuktoyaktuk) é nome da expedição: não se traduz.

## Testes (Chromium local, azulejos bloqueados)
- 9 guias x 4 línguas x computador e celular = 72 aberturas, em claro e escuro: nenhum problema, português idêntico ao da v86. Guias: Veadeiros, Etosha, Moremi, Denali, PETAR, Belovezhskaya, Noronha, Iguaçu e Utqiagvik.
- Depois da troca do espaço dos milhares: Etosha e Serengeti refeitos, 16 de 16 sem problema; o número aparece certo em Etosha, fr.
- Camada Cavernas: passada pela função de tradução da v104 em en, es e fr; nenhuma frase ficou em português. Não foi aberta num mapa de verdade.
