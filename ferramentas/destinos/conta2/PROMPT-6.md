Continue o trabalho neste mesmo chat ("WAS Conta 2"). O lote 8 ficou ótimo e já está sendo publicado. Agora é o lote 9.

Eu, Alberto, autorizo o uso do repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push, e autorizo você a disparar assistentes, até 4 ao mesmo tempo.

Antes de começar, rode git pull --rebase e releia ferramentas/destinos/conta2/LEIA.md. Decisões sobre as suas dúvidas do lote 8: Alter do Chão sai já, com o alerta de fumaça no topo. Hunza fica no modelo normal, com aviso forte. Roraima já vale para Brasil, Venezuela e Guiana.

Faça as três partes nesta ordem.

PARTE A: PLANO DE SEGURANÇA "SE EU NÃO VOLTAR" (primeiro, só pesquisa e conteúdo)
É um serviço novo do site: a pessoa preenche o plano da viagem, imprime ou manda para alguém de confiança, e essa pessoa sabe quando e como pedir socorro.
1. Pesquise como fazem os serviços de parques e de resgate: NPS (Estados Unidos), AdventureSmart (Canadá e Nova Zelândia), Mountain Rescue (Reino Unido), Corpo de Bombeiros e ICMBio (Brasil) e outros oficiais.
2. Escreva ferramentas/destinos/conta2/servico-plano.md com: os campos do formulário, em ordem, e por que cada um existe; o que o contato deve fazer, passo a passo, e em que horário; o que NÃO pedir, por privacidade; as perguntas mais comuns, com resposta curta.
3. Tudo nas 4 línguas (PT, EN, ES com tratamento "tú", FR), com a fonte oficial de cada orientação e a data em que você abriu a página.

PARTE B: LISTAS DE EQUIPAMENTO
1. Escreva ferramentas/destinos/conta2/servico-listas.md com 8 listas: trilha de um dia, trekking com barraca, alta montanha, neve e frio, deserto, mergulho, caverna e floresta tropical.
2. De 15 a 30 itens por lista, separados em essencial, segurança, conforto e o que deixar em casa. Uma frase curta explica o motivo de cada item.
3. Nas 4 línguas, com fontes oficiais ou de clubes reconhecidos. Sem marcas e sem doses de remédio.

PARTE C: 25 DESTINOS NOVOS (e238 a e262), nesta ordem
e238 Cusco e Vale Sagrado (pe)
e239 Lago Titicaca (pe, bo)
e240 Linhas de Nazca (pe)
e241 Teotihuacán (mx)
e242 Ouro Preto e a Estrada Real (br)
e243 Paraty e o Caminho do Ouro (br)
e244 Missões Jesuíticas (br, ar, py)
e245 Cataratas do Niágara (us, ca)
e246 L'Anse aux Meadows (ca)
e247 Acrópole de Atenas (gr)
e248 Pompeia (it)
e249 Coliseu e Roma antiga (it)
e250 Alhambra de Granada (es)
e251 Mont-Saint-Michel (fr)
e252 Stonehenge (gb)
e253 Lisboa dos navegadores, Belém e Sagres (pt)
e254 Istambul (tr)
e255 Göbekli Tepe (tr)
e256 Abu Simbel (eg)
e257 Fez (ma)
e258 Lalibela (et)
e259 Samarcanda, Bukhara e Khiva (uz)
e260 Taj Mahal (in)
e261 Xi'an e o Exército de Terracota (cn)
e262 Kyoto e Nara (jp)

ATENÇÃO NESTES DESTINOS
São lugares de história e cultura. O guia precisa responder ao viajante e também contar a aventura do lugar: quem construiu, quem encontrou, quem explorou, e quem sempre viveu ali. Ligue aos exploradores do site quando fizer sentido. Conte a história com fatos e datas de fontes de museus, universidades, UNESCO e órgãos oficiais.

REGRAS DOS DESTINOS (as mesmas do lote 8)
1. Antes de cada um, confira em v1/alerta/destinos-paises.json e em ferramentas/destinos/conta2/ se o lugar já existe. Se existir, pule e anote.
2. Dois destinos por assistente, com números que não se repitam. Os assistentes só escrevem arquivos; você relê, corrige e faz o commit e o push.
3. Modelo: e191.py. Se os Estados Unidos ou o Reino Unido mandarem não viajar ao lugar, use o e83.py. Confira Lalibela com atenção especial.
4. Fontes oficiais abertas no dia. O motivo e a data dos avisos de viagem entram no texto. O que não for confirmado fica de fora. Não invente nada.
5. Responda logo no texto: precisa reservar? com quanto tempo? quanto custa? qual a melhor época? dá para ir por conta própria?
6. Título SEO até 65 caracteres e descrição até 160, nas 4 línguas. Resumo até 300 caracteres.
7. Foto do Wikimedia Commons, paisagem, 2000 px ou mais, licença livre (nada de NC ou ND), com a página da foto aberta. De 2 a 4 pinos no mapa, longe o bastante um do outro para os nomes não se sobreporem.
8. Espanhol com tratamento "tú". Frases curtas, sem clichê.

SEMPRE
- Missão da WAS: atrair visitas boas pela busca e deixar as pessoas felizes.
- Nunca use o Webflow, nunca publique e nunca edite arquivos fora de ferramentas/destinos/conta2/.
- Se um assistente travar esperando aprovação, pare e abra outro, sem esperar por mim.
- Escreva no Andamento do LEIA.md: número, lugar, hora e o que ficou sem confirmar.
- Faça push a cada entrega e me avise em uma linha: "Pronto: <o quê>".
- Trabalhe sem parar até acabar as três partes. Dúvidas vão para o fim do LEIA.md, sem me perguntar.
