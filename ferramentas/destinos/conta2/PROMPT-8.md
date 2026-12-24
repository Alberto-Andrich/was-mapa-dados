Continue o trabalho neste mesmo chat ("WAS Conta 2"). O lote 10 chegou completo e muito bom: correções, 12 Sobreviventes, 9 aniversários e 25 guias. Agora é o lote 11.

Eu, Alberto, autorizo o uso do repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push, e autorizo você a disparar assistentes, até 4 ao mesmo tempo.

Antes de começar, rode git pull --rebase e releia ferramentas/destinos/conta2/LEIA.md. Decisões sobre as suas dúvidas do lote 10:
- Klondike: a Conta 1 põe o alerta para Estados Unidos e Canadá.
- Choquequirao e Palenque ficam no modelo comum, com o aviso no resumo, como você fez.
- Tayrona (e174): troque a frase da febre amarela por uma com ressalva, com as duas versões e as fontes. Escreva em correcoes-lote11.md, nas 4 línguas.

Faça as quatro partes nesta ordem.

PARTE A: RELER OS AVISOS DE VIAGEM ANTES DO LANÇAMENTO (prazo: 27/12)
O portal abre em 31/12. Confira hoje, na página oficial dos Estados Unidos e do Reino Unido, os guias de lugares com risco:
Lalibela, Göbekli Tepe, Abu Simbel, Petra, Angkor, Tayrona, Machu Picchu, Cusco, Choquequirao, Titicaca, Tiwanaku, Palenque, Antigua Guatemala e Atitlán, Lhasa, Fez, Marrakech, Samarcanda, Serengeti, Kilimanjaro, Amboseli, Bwindi, Monte Roraima, Hunza, Ladakh e Socotra.
1. Escreva ferramentas/destinos/conta2/avisos-antes-do-lancamento.md.
2. Para cada um: nível de hoje, motivo, data do aviso, e se o texto do nosso guia continua certo.
3. Se mudou, escreva o texto antigo e o novo nas 4 línguas.
4. Se algum desses não tiver guia nosso, só anote.

PARTE B: ESCREVER 9 HISTÓRIAS DA SÉRIE "SOBREVIVENTES", NAS 4 LÍNGUAS
Agora você escreve a história pronta, a partir da sua própria pesquisa (serie-sobreviventes-1.md e serie-sobreviventes-2.md).
1. Modelo de formato, tamanho e tom: ferramentas/series/sobreviventes/ata.py. Leia inteiro antes.
2. Um arquivo por história em ferramentas/destinos/conta2/series/, com 'id':'PENDENTE' e a foto com 'chave':'PENDENTE'.
3. Ordem: Tami Ashcraft; Alvarenga; Tromelin; Antônio Sena; família Robertson; casal Bailey; Harrison Okene; Tony Bullimore; baleeiro Essex.
4. Estrutura: o que deu errado; o que a pessoa fez; quem mais estava lá e quem morreu, com nome; onde as versões não batem; o que fica para quem viaja. De 500 a 700 palavras por língua.
5. No fim, ligue a /trip-plan e a /emergency-numbers quando fizer sentido.
6. Cuidados: tom de respeito, sem detalhe mórbido. Alvarenga: a acusação da família de Ezequiel aparece em uma frase sóbria, como acusação não provada e negada por ele. Tromelin: o centro são as pessoas escravizadas e abandonadas, não o navio. Antônio Sena: há denúncia do Ministério Público Federal ligada ao voo; confira o resultado na Justiça antes de escrever. Se não achar, não escreva essa história e anote.
7. Título SEO até 65 caracteres, descrição até 160 e resumo até 300, nas 4 línguas.
8. Foto livre do Wikimedia Commons, com a página aberta. Se não houver da pessoa, use o lugar ou o barco, e diga na legenda o que é. Nunca imagem gerada por IA.

PARTE C: PESQUISA DE MAIS 10 SOBREVIVENTES (só pesquisa, mesmas regras do lote 10)
Rose-Noëlle; os náufragos do Wager; o Grafton; o Karluk; o Polaris; Juana Maria; Marguerite de La Rocque; Daikokuya Kōdayū; Violet Jessop; os três pescadores mexicanos de 2005.
Grave em ferramentas/destinos/conta2/serie-sobreviventes-3.md.

PARTE D: 20 DESTINOS NOVOS (e288 a e307), nesta ordem
e288 Kuélap e Chachapoyas (pe)
e289 Potosí (bo)
e290 Colônia do Sacramento (uy)
e291 Monte Albán e Oaxaca (mx)
e292 Sequoia e Kings Canyon (us)
e293 Great Smoky Mountains e a Trilha dos Apalaches (us)
e294 Rota 66 (us)
e295 Sognefjord (no)
e296 Cabo Norte (no)
e297 Muralha de Adriano (gb)
e298 Glencoe e as Highlands (gb)
e299 Falésias de Moher (ie)
e300 Dubrovnik (hr)
e301 Transilvânia (ro)
e302 Grande Zimbábue (zw)
e303 Ilha de Moçambique (mz)
e304 Luang Prabang (la)
e305 Ayutthaya e Sukhothai (th)
e306 Grutas de Mogao (cn)
e307 Hiroshima e Miyajima (jp)

REGRAS DOS DESTINOS (as mesmas do lote 10)
1. Antes de cada um, confira em v1/alerta/destinos-paises.json e em ferramentas/destinos/conta2/ se o lugar já existe. Se existir, pule e anote.
2. Dois destinos por assistente, com números que não se repitam. Os assistentes só escrevem arquivos; você relê, corrige e faz o commit e o push.
3. Modelo: e191.py. Se os Estados Unidos ou o Reino Unido mandarem não viajar ao lugar, use o e83.py.
4. Fontes oficiais abertas no dia. O motivo e a data dos avisos de viagem entram no texto. O que não for confirmado fica de fora. Não invente nada.
5. Responda logo no texto: precisa reservar? com quanto tempo? quanto custa? qual a melhor época? dá para ir por conta própria?
6. Conte também a aventura do lugar: quem construiu, quem encontrou, quem explorou e quem sempre viveu ali.
7. Título SEO até 65 caracteres e descrição até 160, nas 4 línguas. Resumo até 300 caracteres.
8. Foto do Wikimedia Commons, paisagem, 2000 px ou mais, licença livre (nada de NC ou ND), com a página da foto aberta. De 2 a 4 pinos no mapa, longe o bastante um do outro para os nomes não se sobreporem.
9. Espanhol com tratamento "tú". Frases curtas, sem clichê.

SEMPRE
- Missão da WAS: atrair visitas boas pela busca e deixar as pessoas felizes, sem gastar tráfego à toa.
- Nunca use o Webflow, nunca publique e nunca edite arquivos fora de ferramentas/destinos/conta2/.
- Se um assistente travar esperando aprovação, pare e abra outro, sem esperar por mim.
- Escreva no Andamento do LEIA.md: número, lugar, hora e o que ficou sem confirmar.
- Faça push a cada entrega e me avise em uma linha: "Pronto: <o quê>".
- Trabalhe sem parar até acabar as quatro partes. Dúvidas vão para o fim do LEIA.md, sem me perguntar.
