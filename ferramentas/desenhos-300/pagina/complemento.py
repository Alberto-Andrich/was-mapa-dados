# Complemento das obras: tudo o que se corrige SEM mexer nos lotes nem nas 60. Depois de mudar: python3 -B gera.py
# AJUSTES[id] troca só os campos citados. povo e artista aceitam mais de um apelido, separados por espaço.
# As 60 primeiras: (tecnica, artista, povo)
SESSENTA = {
'chauvet':('pintura-rupestre','anonimo',''),'lascaux':('pintura-rupestre','anonimo',''),'capivara':('pintura-rupestre','anonimo',''),
'bhimbetka':('pintura-rupestre','anonimo',''),'cueva-de-las-manos':('pintura-rupestre','anonimo',''),'tassili':('pintura-rupestre','anonimo',''),
'akrotiri':('mural','anonimo',''),'punt':('relevo','anonimo','egipcio'),'nebamun':('mural','anonimo','egipcio'),'cedro-khorsabad':('relevo','anonimo','assirio'),
'mapa-estelar-dunhuang':('mapa','anonimo','chines'),'rio-qingming':('rolo','zhang-zeduan','chines'),'caravana-al-wasiti':('iluminura','al-wasiti','arabe'),
'navios-suenaga':('rolo','anonimo','japones'),'relogio-elefante':('iluminura','al-jazari','arabe'),'marco-polo-partida':('iluminura','anonimo',''),
'jerusalem-reuwich':('xilogravura','erhard-reuwich',''),'arco-durer':('aquarela','albrecht-durer',''),'rinoceronte-durer':('xilogravura','albrecht-durer',''),
'girafa-yongle':('pintura','anonimo','chines'),'roma-le-moyne':('aquarela','jacques-le-moyne',''),'eclipse-codice-florentino':('iluminura','anonimo','nahua'),
'baleia-coenen':('aquarela','adriaen-coenen',''),'pesca-john-white':('aquarela','john-white','algonquino'),'coluna-de-bry':('gravura','theodor-de-bry','timucua'),
'rua-de-goa':('gravura','joannes-van-doetecum',''),'tres-sois-barents':('gravura','anonimo',''),'biombo-namban':('pintura','kano-naizen','japones'),
'lua-galileu':('gravura','galileu',''),'grou-mansur':('aquarela','mansur','mogol'),'itamaraca-post':('pintura','frans-post',''),
'baleeiros-smeerenburg':('pintura','cornelis-de-man',''),'jabutis-eckhout':('pintura','albert-eckhout',''),'mandioca-eckhout':('pintura','albert-eckhout',''),
'caranguejos-marcgraf':('xilogravura','georg-marcgraf',''),'pulga-hooke':('gravura','robert-hooke',''),'telescopio-hevelius':('gravura','johannes-hevelius',''),
'bananeira-merian':('gravura','maria-sibylla-merian',''),'troca-tupaia':('aquarela','tupaia','maori'),'arco-parkinson':('gravura','sydney-parkinson','maori'),
'barcelos-viagem-filosofica':('aquarela','joaquim-jose-codina jose-joaquim-freire',''),'andes-humboldt':('gravura','alexander-von-humboldt',''),
'mar-lesueur':('gravura','charles-alexandre-lesueur',''),'campo-de-santana-ender':('aquarela','thomas-ender',''),'langsdorff-florence':('desenho','hercule-florence',''),
'floresta-rugendas':('litografia','johann-moritz-rugendas',''),'fuji-hokusai':('xilogravura','katsushika-hokusai','japones'),'arqueiro-debret':('litografia','jean-baptiste-debret',''),
'beagle-martens':('gravura','conrad-martens',''),'flamingo-audubon':('gravura','john-james-audubon',''),'petra-roberts':('litografia','david-roberts',''),
'bisoes-bodmer':('gravura','karl-bodmer',''),'labna-catherwood':('litografia','frederick-catherwood','maia'),'rododendro-hooker':('litografia','walter-hood-fitch',''),
'naruto-hiroshige':('xilogravura','utagawa-hiroshige','japones'),'cataratas-baines':('litografia','thomas-baines',''),'pedras-whymper':('xilogravura','edward-whymper',''),
'nepenthes-north':('pintura','marianne-north',''),'eclipse-trouvelot':('litografia','etienne-leopold-trouvelot',''),'medusas-haeckel':('litografia','ernst-haeckel',''),
}
AJUSTES = {
'farol-bell-rock-turner':{'artista':'william-turner'},'baleia-goto-hokusai':{'artista':'katsushika-hokusai'},
# 28/12/2026: mulher com o peito nu e bebê, em ponto pequeno; fora por cautela, até o Alberto decidir
'cratera-nasmyth':{'fora':False,'chave_propria':'desenho-cratera-nasmyth'},'londres-trem-dore':{'chave_propria':'desenho-londres-trem-dore'},
'ceramica-cabila':{'fora':True},'matavai-hodges':{'fora':True},'atol-choris':{'fora':True},
# regiões e temas das 60 no padrão novo
'lua-galileu':{'regiao':'ceu'},'mapa-estelar-dunhuang':{'regiao':'ceu'},'eclipse-trouvelot':{'regiao':'ceu'},
'relogio-elefante':{'tema':'maquinas'},'telescopio-hevelius':{'tema':'maquinas'},
# mosaico
'estandarte-de-ur':{'tecnica':'mosaico'},'peixes-de-pompeia':{'tecnica':'mosaico'},'mosaico-do-nilo':{'tecnica':'mosaico'},
# tecido, bordado, pano de casca, contas e nós
'cometa-de-bayeux':{'tecnica':'tecido'},'quipu-inca':{'tecnica':'tecido'},'tunica-inca':{'tecnica':'tecido'},'manto-paracas':{'tecnica':'tecido'},
'manto-ainu':{'tecnica':'tecido'},'tampan-lampung':{'tecnica':'tecido'},'kinzembe-kongo':{'tecnica':'tecido'},'rafia-kuba':{'tecnica':'tecido'},
'contas-borneu':{'tecnica':'tecido'},'liteira-chimu':{'tecnica':'tecido'},'manta-dine':{'tecnica':'tecido'},'siapo-samoa':{'tecnica':'tecido'},'masi-fiji':{'tecnica':'tecido'},
# couro pintado
'bolsa-tuaregue':{'tecnica':'pintura'},
# o mesmo livro com a mesma técnica nos dois lotes; a mesma guilda; o mesmo povo com um nome só
'codice-de-dresden':{'tecnica':'iluminura'},'guerreiro-benin':{'artista':'igun-eronmwon'},'marfim-angokwazhuk':{'povo':'inupiat'},
}
# Obra repetida: {a que sai: a que fica}. Só sai se a outra estiver mesmo na lista (hoje fundacao-tenochtitlan está fora do lote 6).
REPETIDAS = {'tenochtitlan-mendoza': 'fundacao-tenochtitlan'}
