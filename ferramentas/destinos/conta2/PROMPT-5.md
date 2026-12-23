Continue o trabalho neste mesmo chat ("WAS Conta 2"). O lote 7 ficou ótimo. Agora é o lote 8.

Eu, Alberto, autorizo o uso do repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push, e autorizo você a disparar assistentes, até 4 ao mesmo tempo.

Antes de começar, rode git pull --rebase e releia ferramentas/destinos/conta2/LEIA.md. Faça as três partes nesta ordem.

PARTE A: CALENDÁRIO DA AVENTURA 2027 (rápida, faça primeiro)
1. Leia dossies/calendario-2027/gemini-etapa1-jan-fev.md (o que o Gemini achou) e dossies/calendario-2027/CONFERENCIA.md (o que já foi conferido).
2. Confira na página oficial os eventos que ainda estão "sem conferência": data de 2027, cidade, se é aberto ao público e como participar.
3. Procure mais 6 eventos de janeiro e fevereiro no Brasil e na América Latina, com página oficial.
4. Escreva o resultado em ferramentas/destinos/conta2/calendario-2027.md, em duas tabelas: "conferido" e "não confirmado". Cada linha com o endereço da fonte e a data em que você abriu a página.

PARTE B: PESQUISA PARA A GRANDE REPORTAGEM "A COMIDA DOS AVENTUREIROS"
1. Só pesquisa, sem texto pronto. Escreva em ferramentas/destinos/conta2/pesquisa-comida.md.
2. Levante de 20 a 25 histórias reais: navegadores e o escorbuto, Shackleton, Amundsen e Scott, pemmican, Everest, astronautas, Kon-Tiki, tropeiros e bandeirantes, Rondon, povos indígenas, inuítes, travessias de deserto, mergulhadores e cavernas, e o que se come em campo hoje.
3. Para cada história: o fato, a data, os números (quantidade, peso, calorias só se a fonte trouxer), 2 fontes independentes com endereço, e uma imagem livre do Wikimedia Commons, se houver, com autor e licença.
4. Separe o que é confirmado, o que é duvidoso e o que é lenda. Histórias tristes entram com respeito, sem detalhes chocantes.
5. Termine com 10 perguntas que o Alberto pode responder com a experiência dele em expedições.

PARTE C: 25 DESTINOS NOVOS (e213 a e237), nesta ordem
e213 Luxor e o Vale dos Reis (eg), com o eclipse total de 2 de agosto de 2027
e214 Pirâmides de Gizé (eg)
e215 Monte Roraima (br, ve, gy)
e216 Antelope Canyon e Horseshoe Bend (us)
e217 Grande Muralha da China (cn)
e218 Chichén Itzá e os cenotes de Yucatán (mx)
e219 Caminito del Rey (es)
e220 Bryce Canyon (us)
e221 Grand Teton (us)
e222 Costa de Nā Pali, em Kauai (us)
e223 Ilha Grande (br)
e224 Alter do Chão (br)
e225 Anavilhanas e Novo Airão (br)
e226 Arenal e Monteverde (cr)
e227 Carretera Austral (cl)
e228 Quebrada de Humahuaca (ar)
e229 Geirangerfjord (no)
e230 Rovaniemi e a Lapônia finlandesa (fi)
e231 Calçada dos Gigantes (gb)
e232 Pamukkale (tr)
e233 Kumano Kodo (jp)
e234 Vale de Hunza e a Karakoram Highway (pk)
e235 Zanzibar (tz)
e236 Garden Route e Otter Trail (za)
e237 Montanhas Rwenzori (ug)

REGRAS DOS DESTINOS (as mesmas do lote 7)
1. Antes de cada um, confira em v1/alerta/destinos-paises.json e em ferramentas/destinos/conta2/ se o lugar já existe. Se existir, pule e anote.
2. Dois destinos por assistente, com números que não se repitam. Os assistentes só escrevem arquivos; você relê, corrige e faz o commit e o push.
3. Modelo: e191.py. Se os Estados Unidos ou o Reino Unido mandarem não viajar ao lugar, use o e83.py.
4. Fontes oficiais abertas no dia. O motivo e a data dos avisos de viagem entram no texto. O que não for confirmado fica de fora. Não invente nada.
5. Responda logo no texto: precisa reservar? com quanto tempo? quanto custa? qual a melhor época? dá para ir por conta própria?
6. Título SEO até 65 caracteres e descrição até 160, nas 4 línguas. Resumo até 300 caracteres.
7. Foto do Wikimedia Commons, paisagem, 2000 px ou mais, licença livre (nada de NC ou ND), com a página da foto aberta. De 2 a 4 pinos no mapa, longe o bastante um do outro para os nomes não se sobreporem.
8. Espanhol com tratamento "tú". Frases curtas, sem clichê.

SEMPRE
- Missão da WAS: atrair visitas boas pela busca e deixar as pessoas felizes.
- Nunca use o Webflow, nunca publique e nunca edite arquivos fora de ferramentas/destinos/conta2/.
- Escreva no Andamento do LEIA.md: número, lugar, hora e o que ficou sem confirmar.
- Faça push a cada entrega e me avise em uma linha: "Pronto: <o quê>".
- Trabalhe sem parar até acabar as três partes. Dúvidas vão para o fim do LEIA.md, sem me perguntar.
