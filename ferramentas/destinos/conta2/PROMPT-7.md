Continue o trabalho neste mesmo chat ("WAS Conta 2"). O lote 9 chegou completo e muito bom: os 25 guias, de Cusco a Kyoto e Nara, já foram para o site. Agora é o lote 10.

Eu, Alberto, autorizo o uso do repo Alberto-Andrich/was-mapa-dados nesta sessão, com permissão de push, e autorizo você a disparar assistentes, até 4 ao mesmo tempo.

Antes de começar, rode git pull --rebase e releia ferramentas/destinos/conta2/LEIA.md. Decisões sobre as suas dúvidas do lote 9:
- O alerta já vale para mais de um país no Titicaca, nas Missões e no Niágara.
- Istambul fica na Europa.
- Lalibela fica no modelo de atenção especial.

Faça as quatro partes nesta ordem.

PARTE A: CORREÇÕES RÁPIDAS (primeiro, até 1 hora)
1. Kyoto e Nara (e262): abra os sites oficiais dos templos, do castelo Nijo e da prefeitura e confira preços, horários e reservas.
2. Machu Picchu (e158): confira a suspensão do trem até Hidroeléctrica e a regra de visto para portugueses, em fonte oficial.
3. ETIAS: abra a página oficial da União Europeia e escreva a frase correta de hoje, nas 4 línguas, para trocar nos guias que dizem "sem data". Liste quais dos seus arquivos têm essa frase.
4. Escreva tudo em ferramentas/destinos/conta2/correcoes-lote10.md, com o texto antigo, o texto novo nas 4 línguas, a fonte e a data em que você abriu a página. Não mude os arquivos antigos: eu passo a lista para a Conta 1.

PARTE B: SÉRIE "SOBREVIVENTES", OS 10 PRIMEIROS CASOS (só pesquisa)
Leia antes dossies/series/LEIA-sobreviventes-e-misterios.md. A lista já está aprovada. Poon Lim e Callahan saíram daqui porque já têm página no site.
Casos: os esquecidos de Tromelin; José Salvador Alvarenga; Antônio Sena (2021, Pará e Amapá); família Robertson; casal Bailey; Tami Ashcraft; os jovens de ʻAta (Tonga); Harrison Okene; Tony Bullimore; baleeiro Essex.
1. Escreva ferramentas/destinos/conta2/serie-sobreviventes-1.md.
2. Para cada caso: pelo menos 2 fontes fortes e independentes (museu, arquivo, jornal da época, livro do próprio sobrevivente, órgão oficial de resgate). Wikipédia serve só para achar a fonte.
3. Em cada caso: o que deu errado; o que a pessoa fez, em ordem; quantos dias durou; quem morreu, com nome; o que ficou de aprendizado para quem viaja hoje; datas e lugares com coordenadas, quando a fonte der.
4. Marque o que as fontes contam de forma diferente. Nada de detalhe mórbido.
5. Indique até 2 fotos livres por caso (domínio público ou Creative Commons sem NC e sem ND), com a página da foto aberta. Se não houver, escreva "sem foto livre".

PARTE C: ANIVERSÁRIOS DE 2027 QUE FALTAM CONFIRMAR (só pesquisa)
Procure uma segunda fonte forte para cada um e escreva ferramentas/destinos/conta2/aniversarios-2027.md:
1. Stanley chega a Boma, 9/8/1877
2. Dente de Zhoukoudian (Homem de Pequim), 16/10/1927
3. Cook em Kiritimati, 24/12/1777
4. Scott, Shackleton e Wilson chegam ao ponto mais ao sul da expedição Discovery, 30/12/1902
5. Frota de Saavedra parte do México, 31/10/1527
6. Edurne Pasaban no Cho Oyu, 5/10/2002
7. Langsdorff, saída de Cuiabá, dezembro de 1827 (falta o dia)
8. Ruth Elder, voo sobre o Atlântico, outubro de 1927 (falta o dia)
9. Celacanto das Comores, dezembro de 1952 (falta o dia)
Se as fontes não concordarem, anote as duas datas e quem diz cada uma.

PARTE D: 25 DESTINOS NOVOS (e263 a e287), nesta ordem
e263 Marrakech e o Alto Atlas (ma)
e264 Veneza (it)
e265 Vale de Kathmandu (np)
e266 Éfeso (tr)
e267 Delfos e Olímpia (gr)
e268 Cnossos e a Creta minoica (gr)
e269 Cartagena das Índias (co)
e270 Choquequirao (pe)
e271 Tiwanaku (bo)
e272 Cueva de las Manos (ar)
e273 Arquipélago Juan Fernández (cl)
e274 Manaus e o Encontro das Águas (br)
e275 PETAR, as cavernas do Alto Ribeira (br)
e276 São Luís do Maranhão (br)
e277 Palenque (mx)
e278 Antigua Guatemala e o Lago Atitlán (gt)
e279 Mesa Verde (us)
e280 Everglades (us)
e281 Klondike e a Chilkoot Trail (us, ca)
e282 Vale do Vézère e Lascaux (fr)
e283 Skellig Michael (ie)
e284 Costa dos Esqueletos (na)
e285 Varanasi (in)
e286 Lhasa e o Potala (cn)
e287 Cabanas de Scott e Shackleton (aq)

ATENÇÃO NESTES DESTINOS
Muitos são lugares de história e cultura. O guia precisa responder ao viajante e também contar a aventura do lugar: quem construiu, quem encontrou, quem explorou e quem sempre viveu ali. Ligue aos exploradores do site quando fizer sentido. Em lugar sagrado ou de povos originários, explique o respeito que se pede ao visitante.

REGRAS DOS DESTINOS (as mesmas do lote 9)
1. Antes de cada um, confira em v1/alerta/destinos-paises.json e em ferramentas/destinos/conta2/ se o lugar já existe. Se existir, pule e anote.
2. Dois destinos por assistente, com números que não se repitam. Os assistentes só escrevem arquivos; você relê, corrige e faz o commit e o push.
3. Modelo: e191.py. Se os Estados Unidos ou o Reino Unido mandarem não viajar ao lugar, use o e83.py.
4. Fontes oficiais abertas no dia, a página inteira, não só o trecho da busca. O motivo e a data dos avisos de viagem entram no texto. O que não for confirmado fica de fora. Não invente nada.
5. Responda logo no texto: precisa reservar? com quanto tempo? quanto custa? qual a melhor época? dá para ir por conta própria?
6. Título SEO até 65 caracteres e descrição até 160, nas 4 línguas. Resumo até 300 caracteres.
7. Foto do Wikimedia Commons, paisagem, 2000 px ou mais, licença livre (nada de NC ou ND), com a página da foto aberta. De 2 a 4 pinos no mapa, longe o bastante um do outro para os nomes não se sobreporem.
8. Espanhol com tratamento "tú". Frases curtas, sem clichê.

SEMPRE
- Missão da WAS: atrair visitas boas pela busca e deixar as pessoas felizes, sem gastar tráfego à toa.
- Nunca use o Webflow, nunca publique e nunca edite arquivos fora de ferramentas/destinos/conta2/.
- Se um assistente travar esperando aprovação, pare e abra outro, sem esperar por mim.
- Escreva no Andamento do LEIA.md: número, lugar, hora e o que ficou sem confirmar.
- Faça push a cada entrega e me avise em uma linha: "Pronto: <o quê>".
- Trabalhe sem parar até acabar as quatro partes. Dúvidas vão para o fim do LEIA.md, sem me perguntar.
