from p1 import e, A
e('saint-ex-beduino',t='O homem que os salvou não deixou o nome',q='Antoine de Saint-Exupéry, André Prévot e um beduíno',o='deserto a oeste do delta do Nilo, Egito, talvez perto de Wadi Natrun',d='primeiros dias de janeiro de 1936 (queda em 30/12/1935)',tp='o encontro que salvou',m='deserto',
pq='Todo leitor do Pequeno Príncipe conhece esta sede. O texto pode virar a câmera: quem era o homem do camelo, que deu água sem perguntar nada e saiu do livro sem nome.',
c='Quarto dia. Os dois já não conseguem gritar. Um camelo cruza a duna de perfil. O homem ainda não os viu. Se virar a cabeça, eles vivem.',
f='A',du='Um homem ou uma caravana, conforme a fonte. O lugar da queda é incerto. A versão conhecida é só a de Saint-Exupéry. O livro é protegido em alguns países: citar pouco.',
ft=['https://www.thisdayinaviation.com/tag/wadi-el-natrun/','https://drouot.com/en/l/15860505-saint-exupery-antoine-de-19001','https://www.neh.gov/humanities/2016/januaryfebruary/feature/the-grown-saint-exup%C3%A9ry'],
li='perfil de Antoine de Saint-Exupéry; /world/aeropostale; par com Guillaumet e Juan García',fo='Provável: Saint-Exupéry e o Simoun no deserto; conferir a data e o autor',rep='Está na lista futura de Sobreviventes. Escolher uma das duas séries.')
e('david-neel-dalai-lama',t='O Dalai Lama deu um conselho. Ela levou doze anos para usá-lo',q='Alexandra David-Néel, o 13º Dalai Lama e, na sala de espera, o monge japonês Ekai Kawaguchi',o='Kalimpong, Índia',d='15/4/1912',tp='o que mudou uma vida',m='montanha',
pq='Ela, francesa e budista; ele, exilado. O conselho foi curto: aprenda tibetano. Em 1924 ela entrou em Lhasa disfarçada, falando a língua.',
c='Uma sala de espera com dois visitantes que ainda vão se cruzar no Japão: um monge que já tinha entrado no Tibete às escondidas e uma ex-cantora de ópera.',
f='B',du='Costuma-se dizer que foi a primeira ocidental recebida por um Dalai Lama; tratar como o que as fontes dizem. A cena vem dela.',
ft=['https://heiup.uni-heidelberg.de/journals/transcultural/article/download/23541/17288?inline=1','https://avauntmagazine.com/alexandra-david-neel/','https://www.worldhistory.org/Alexandra_David-Neel/'],
li='perfil de Alexandra David-Néel; /mishaps/david-neel-lhasa',fo='Sim: Preus Museum (CC BY 2.0) e retratos do 13º Dalai Lama em domínio público',rep='O Perrengue conta Lhasa, em 1924. Este seria o começo.')
D={x['k']:x for x in A}
def m(k,**v): D[k].update(v)
# acertos depois de conferir o que a casa ja conta
m('crowther-mae',rep='O perfil de Crowther diz em uma linha: 21 de agosto de 1846. Não conta a cena.')
m('sacagawea-cameahwait',rep='Não achei nas cópias do repositório; conferir no perfil dela e na página da expedição.')
m('gondokoro',rep='O perfil de Speke cita o encontro em uma linha. O Tribunal conta a disputa da nascente.')
m('tupaia-maori',rep='O perfil de Tupaia tem uma seção geral, A voz de Cook diante dos maori, sem esta cena, sem Te Maro e sem o lado de lá.')
m('panara',rep='O perfil dos irmãos Villas-Bôas diz só que o contato foi pacífico, sem as mortes que vieram depois. Vale completar lá também.')
m('sauma-eduardo',rep='O perfil de Bar Sauma cita a missa em uma linha.')
m('laperouse-first-fleet',rep='O Mistério conta o fim em Vanikoro e só diz que eles deixaram a Austrália em 10/3/1788.')
m('jemmy-button',rep='A página do Beagle não cita Jemmy. É uma falta: vale uma linha lá.')
m('hall-taqulittuq',f='B (a cena já está contada na casa)',rep='SIM, REPETE: o perfil de Taqulittuq tem uma seção inteira, 1860: uma voz na cabine de Hall. Melhor um cartão que leve ao perfil do que página nova.')
m('bly-verne',f='B (a cena já está contada na casa)',rep='SIM, REPETE: o perfil de Nellie Bly tem a seção Uma visita a Júlio Verne. Melhor um cartão que leve ao perfil do que página nova.')
m('ibn-battuta-bushri',rep='Não achei nas cópias do repositório; conferir na página das viagens.')
m('rondon-nambikwara',t='Atingido por flechas, ele mandou ninguém atirar',rep='Não achei nas cópias do repositório; conferir no perfil de Rondon.')
m('guillaumet-garcia',rep='Nenhum arquivo do repositório tem o nome de Juan García. A caminhada de Guillaumet é contada na Aéropostale.')
m('goss-dinelli',pq='Numa regata em solitário sem escala, voltar contra o vento era perder a prova e arriscar o barco. Goss voltou. Faz 30 anos nesta semana.')
m('was-brotto',t='Dois amigos numa estrada de neve, atrás de uma luz')
# detalhes de cena que escrevi de memoria: achar no original antes de publicar
mem={'crowther-mae':'','goss-dinelli':'o estado de Dinelli quando Goss chegou',
'sacagawea-cameahwait':'ela traduzir chorando (Lewis, edição Biddle)','fram-terra-nova':'as pragas no convés vêm de um relato de bordo; a chegada de Amundsen de trenó','gondokoro':'os tiros e as roupas remendadas (Baker, capítulo 2)',
'tupaia-maori':'o haka nas duas margens','rondon-nambikwara':'o passarinho, o cavalo e a flecha na correia de couro (relato de Rondon; nenhuma busca trouxe o trecho nem o dia)','panara':'os presentes recolhidos à noite',
'ibn-battuta-bushri':'os dois chorarem','mackenzie-vancouver':'a tinta de vermelhão é documentada; a briga com os marinheiros é a versão do homem da canoa','laperouse-first-fleet':'',
'bezeguiche':'o estado dos navios','guanaja':'o toldo e as amêndoas de cacau catadas do chão (Fernando Colombo)','bly-verne':'a lareira, o vinho e o mapa na parede','hall-taqulittuq':'',
'guillaumet-garcia':'a mãe e o menino levarem Guillaumet para o rancho está nos jornais; a hesitação, não','jemmy-button':'o rosto lavado e os talheres (Darwin, FitzRoy)','newby-thesiger':'a galinha no jantar',
'kingsley-slessor':'os gêmeos recém-nascidos e as amizades trocadas noite adentro (Kingsley, Travels in West Africa)','younghusband-grombchevsky':'a barba e a piada do gurkha','saint-ex-beduino':'o camelo de perfil na duna (Terra dos homens)','david-neel-dalai-lama':'Kawaguchi na sala de espera vem da Wikipédia','apollo-soyuz':'','rae-inuk':'o nome do intérprete, Ouligbuck; Dickens escreveu contra os Inuit'}
for k,v in mem.items():
    if v: D[k]['mem']=v
assert not set(mem)-set(D)
