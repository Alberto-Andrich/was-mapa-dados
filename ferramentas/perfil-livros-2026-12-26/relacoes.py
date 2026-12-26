# Perfil de aventureiro -> livros com relacao clara. Cada linha: livro, motivo, prova no perfil (regex), prova no livro (regex).
# Quem monta: gerar.py (para se a prova nao existe mais). Livro do proprio autor nao precisa entrar: ja vai em "Livros de <nome>".
R = {
'al-andrich': [
 ('rota-polar', 'autor das fotos da expedição', 'rota polar', 'alberto andrich'),
 ('mundo-por-terra-cada-canto-do-mundo', 'escreveu a apresentação do livro', 'cada canto do mundo', 'apresentacao de alberto andrich'),
 ('the-highest-andes', 'lugar: Aconcágua, onde fotografou em 2013', 'aconcagua', 'aconcagua'),
 ('arctic-labyrinth', 'lugar: Passagem Noroeste, que ele filmou em 2022', 'passagem noroeste', 'passagem do noroeste'),
 ('the-pantanal-swarts', 'lugar: Pantanal, onde documentou o incêndio de 2020', 'pantanal', 'pantanal')],
'alcides-falanghe-e-tatiana-zanardi': [
 ('the-silent-world', 'tema: mergulho autônomo', 'instrutor de mergulho', 'mergulho'),
 ('jacques-cousteau-the-sea-king', 'tema: viver a bordo filmando o fundo do mar', 'cinegrafista|documentam a vida marinha', 'calypso'),
 ('mar-calmo-nao-faz-bom-marinheiro', 'tema: trocar a terra por um barco a vela', 'catamara a vela', 'veleiro'),
 ('the-world-is-blue', 'tema: proteção do oceano (Projeto Oceano Vivo)', 'oceano vivo', 'oceano')],
'ale-dupont': [
 ('into-the-planet', 'tema: mergulho em caverna', 'espeleomergulh', 'cavernas submersas'),
 ('the-longest-cave', 'tema: a ligação entre duas cavernas, como a que ele fez em Brejões', 'dois setores', 'passagem para a mammoth'),
 ('beyond-mammoth-cave', 'tema: a ligação entre duas cavernas', 'dois setores', 'ligacao de 1983'),
 ('ten-years-under-the-earth', 'tema: mergulho e exploração de cavernas', 'mergulho em caverna|mergulho de caverna', 'mergulho')],
'alexandre-socci': [
 ('rota-polar', 'autor das fotos da expedição', 'rota polar', 'alexandre socci'),
 ('a-woman-in-the-polar-night', 'lugar: Svalbard, onde fotografou o salto de 2012', 'svalbard', 'svalbard'),
 ('into-the-planet', 'tema: mergulho em caverna e gelo', 'full cave diver', 'cavernas submersas'),
 ('arctic-labyrinth', 'lugar: Passagem Noroeste, que cruzou em 2022', 'passagem noroeste', 'passagem do noroeste')],
'allan-piccinin': [
 ('the-living-sea', 'autor que o inspirou (Cousteau) e o naufrágio do Thistlegorm', 'cousteau', 'cousteau'),
 ('the-silent-world', 'autor que o inspirou (Cousteau)', 'cousteau', 'mergulho autonomo'),
 ('shipwrecks-from-the-egyptian-red-sea', 'tema: naufrágios do Mar Vermelho', 'mar vermelho', 'mar vermelho'),
 ('diving-the-thistlegorm', 'lugar: o naufrágio do Thistlegorm', 'thistlegorm', 'naufragio'),
 ('the-beak-of-the-finch', 'lugar: Galápagos, onde mergulhou em 2026', 'galapagos', 'galapagos')],
'alvanir-jornada-oliveira': [
 ('the-silent-world', 'tema: mergulho autônomo, que ele ensina desde 1997', 'instrutor de mergulho', 'mergulho autonomo'),
 ('jacques-cousteau-the-sea-king', 'tema: a invenção do equipamento de mergulho', 'instrutor de mergulho', 'aqualung')],
'arthur-simoes': [
 ('jupiters-travels', 'tema: volta ao mundo em duas rodas', 'volta ao mundo', 'volta ao mundo numa moto'),
 ('mundo-por-terra', 'tema: volta ao mundo por terra, de brasileiros', 'volta ao mundo', 'volta ao mundo de carro'),
 ('the-blue-nile-moorehead', 'lugar: o Nilo Azul, na Etiópia, por onde pedalou', 'nilo azul', 'nilo azul da etiopia')],
'beto-pandiani': [
 ('the-north-west-passage-amundsen', 'lugar: Passagem Noroeste, da Rota Polar', 'passagem noroeste', 'passagem noroeste'),
 ('northern-passage', 'tema: o Ártico num barco pequeno de vários cascos', 'catamara', 'trimara'),
 ('arctic-labyrinth', 'lugar: Passagem Noroeste', 'passagem noroeste', 'passagem do noroeste'),
 ('passagem-noroeste-2022', 'lugar: a mesma passagem, no mesmo ano', 'passagem noroeste', 'artico canadense')],
'carolina-schrappe': [
 ('the-silent-world', 'tema: mergulho, que ela ensina', 'mergulho autonomo', 'mergulho autonomo')],
'celso-cavallini': [
 ('the-atlantic-forest-marques-grelle', 'lugar: Mata Atlântica, tema da série Parques', 'mata atlantica', 'mata atlantica|floresta atlantica'),
 ('with-broadax-and-firebrand', 'lugar: Mata Atlântica, tema da série Parques', 'mata atlantica', 'mata atlantica')],
'coronel-leite': [
 ('438-days', 'tema: sobrevivência', 'sobrevivencia', '14 meses'),
 ('tocando-o-vazio', 'tema: sobrevivência', 'sobrevivencia', 'rastejando'),
 ('trapped-the-story-of-floyd-collins', 'tema: resgate', 'resgate', 'resgate')],
'cristian-dimitrius': [
 ('the-pantanal-swarts', 'lugar: Pantanal, onde filmou onças', 'pantanal', 'pantanal'),
 ('mammals-of-the-neotropics-central', 'tema: os mamíferos do Brasil central, como a onça', 'oncas', 'onca')],
'danilo-espana-e-luah-galvao': [
 ('the-last-days-of-the-incas', 'lugar: Peru dos incas, da expedição de 2015', 'machu picchu', 'peru'),
 ('mundo-por-terra', 'tema: casal brasileiro em volta ao mundo', 'volta ao mundo', 'casal'),
 ('jupiters-travels', 'tema: volta ao mundo por terra', 'volta ao mundo', 'volta ao mundo')],
'fernando-barros': [
 ('across-east-african-glaciers', 'lugar: Kilimanjaro, que ele subiu', 'kilimanjaro', 'kilimanjaro'),
 ('the-highest-andes', 'lugar: Aconcágua, que ele subiu', 'aconcagua', 'aconcagua'),
 ('innocent-killers', 'lugar: Ngorongoro e Serengeti, onde fez safáris', 'ngorongoro', 'ngorongoro'),
 ('andes-patagonicos', 'lugar: Andes patagônicos, onde fez trekking', 'andes patagonicos', 'patagonia austral')],
'guilherme-kodja': [
 ('the-world-is-blue', 'tema: proteção do oceano', 'proteger o parque marinho', 'oceano'),
 ('abrolhos-capellas', 'tema: baleias-jubarte do litoral brasileiro', 'jubarte', 'jubarte')],
'gustavo-ziller': [
 ('the-ascent-of-everest-hunt', 'lugar: Everest, que ele subiu em 2021', 'everest', 'everest|hillary'),
 ('high-adventure-hillary', 'lugar: Everest', 'everest', 'everest'),
 ('no-ar-rarefeito', 'lugar: Everest', 'everest', 'everest'),
 ('honouring-high-places', 'tema: Sete Cumes; Junko Tabei foi a primeira mulher a completar', '7 cumes|sete cumes|siete cumbres', 'everest')],
'igor-bely': [
 ('rota-polar', 'autor das fotos da expedição', 'rota polar', 'igor bely'),
 ('atlantico-travessias', 'autor das fotos do livro', 'atlantico', 'igor bely'),
 ('travessia-do-pacifico', 'expedição de que participou', 'pacifico', 'catamara aberto'),
 ('travessia-do-drake', 'expedição em que foi apoio', 'passagem de drake', 'passagem de drake'),
 ('rota-boreal', 'expedição em que foi apoio', 'rota boreal', 'groenlandia'),
 ('time-on-ice', 'tema: vida em veleiro na Antártica; o texto do livro cita os Bely', 'veleiro', 'como os bely')],
'karina-oliani': [
 ('savage-summit', 'lugar: K2; as primeiras mulheres no cume', 'k2', 'k2'),
 ('honouring-high-places', 'lugar: Everest; a primeira mulher no cume', 'everest', 'everest'),
 ('the-endless-knot', 'lugar: K2', 'k2', 'k2'),
 ('annapurna-a-womans-place', 'tema: mulheres no Himalaia', 'everest', 'mulheres')],
'liz-parkinson': [
 ('the-world-is-blue', 'tema: defesa dos oceanos', 'oceano', 'oceano'),
 ('into-the-planet', 'tema: mergulho em caverna, em que ela é certificada', 'certificacoes de caverna', 'cavernas submersas'),
 ('the-silent-world', 'tema: mergulho, que ela ensina', 'instrutora', 'mergulho')],
'madhusudan-deepak-patidar': [
 ('the-crystal-horizon', 'lugar: Everest, que ele subiu em 2017', 'everest', 'everest'),
 ('into-the-silence', 'lugar: Everest', 'everest', 'everest'),
 ('no-ar-rarefeito', 'lugar: Everest', 'everest', 'everest'),
 ('across-east-african-glaciers', 'lugar: Kilimanjaro, que ele subiu', 'kilimanjaro', 'kilimanjaro')],
'marcio-lisa': [
 ('serengeti-shall-not-die', 'lugar: Serengeti, onde guia safáris de foto', 'serengeti', 'serengeti'),
 ('the-serengeti-lion', 'lugar: Serengeti', 'serengeti', 'serengeti'),
 ('innocent-killers', 'lugar: Ngorongoro; livro de um fotógrafo de natureza', 'ngorongoro', 'ngorongoro'),
 ('the-pantanal-swarts', 'lugar: Pantanal, onde fotografa onças', 'pantanal', 'pantanal')],
'marco-brotto': [
 ('arctic-dreams', 'lugar: Ártico, das expedições dele', 'artico', 'artico'),
 ('a-woman-in-the-polar-night', 'tema: a noite polar na Noruega ártica', 'noruega', 'noite polar'),
 ('this-cold-heaven', 'lugar: Groenlândia, onde viu a aurora', 'groenlandia', 'groenlandia')],
'marcos-palhares': [
 ('missao-cumprida', 'autor ligado ao perfil: Marcos Pontes fez o prefácio do livro dele', 'prefacio de marcos pontes', 'astronauta brasileiro'),
 ('road-to-the-stars', 'autor ligado ao perfil: Yuri Gagarin', 'gagarin', 'gagarin'),
 ('two-sides-of-the-moon', 'tema: espaço', 'cosmonautas', 'cosmonauta'),
 ('carrying-the-fire', 'tema: espaço', 'apollo', 'apollo 11'),
 ('half-mile-down', 'tema: descer ao mar profundo num submergível', 'submergivel', 'mar profundo')],
'max-fercondini': [
 ('una-isi-kayawa', 'citado no perfil: o Livro da Cura do povo Huni Kuin', 'livro da cura', 'livro da cura'),
 ('cem-dias-entre-ceu-e-mar', 'lugar: a travessia do Atlântico', 'travessias do atlantico', 'travessia do atlantico'),
 ('a-volta-ao-mundo-em-solitario', 'tema: brasileiro que vive da vela', 'veleiro', 'velejador'),
 ('sozinho-ao-redor-do-mundo', 'tema: vida num veleiro', 'veleiro', 'velejando')],
'maximo-kausch': [
 ('the-andes-a-guide-for-climbers', 'lugar: os Andes, onde tem o recorde', 'andes', 'andes'),
 ('the-highest-andes', 'lugar: Aconcágua, onde guia expedições', 'aconcagua', 'aconcagua'),
 ('from-the-alps-to-the-andes', 'autor ligado ao perfil: Matthias Zurbriggen', 'zurbriggen', 'zurbriggen'),
 ('the-endless-knot', 'lugar: K2', 'k2', 'k2'),
 ('k2-lies-and-treachery', 'lugar: K2', 'k2', 'k2')],
'mike-oshea': [
 ('south-shackleton', 'tema: a rota de Shackleton, que ele refez', 'shackleton', 'shackleton'),
 ('a-incrivel-viagem-de-shackleton', 'tema: a rota de Shackleton', 'shackleton', 'james caird'),
 ('the-endurance-caroline-alexander', 'tema: a rota de Shackleton', 'shackleton', 'shackleton'),
 ('the-first-crossing-of-greenland', 'lugar: Groenlândia, que ele cruzou', 'groenlandia', 'groenlandia')],
'roy-rudnick-e-michelle-weiss': [
 ('jupiters-travels', 'tema: volta ao mundo por terra', 'voltas ao mundo|volta ao mundo', 'volta ao mundo'),
 ('o-mundo-ao-lado', 'tema: volta ao mundo por terra, de um brasileiro', 'voltas ao mundo|volta ao mundo', 'volta ao mundo'),
 ('in-siberia', 'lugar: Sibéria, da segunda volta', 'siberia', 'siberia')],
'ruver-bandeira': [
 ('diving-the-thistlegorm', 'tema: fotografia submarina', 'fotografo submarino', 'fotografos submarinos'),
 ('into-the-planet', 'tema: cavernas e mergulho', 'cavernas', 'cavernas submersas'),
 ('great-caves-of-the-world', 'tema: cavernas em fotos', 'cavernas', 'cavernas')],
'sanner-moraes': [
 ('serra-da-canastra-dba', 'lugar: Serra da Canastra', 'serra da canastra', 'canastra'),
 ('voyage-aux-sources-du-rio-de-s-francisco', 'lugar: Serra da Canastra', 'serra da canastra', 'serra da canastra')],
'silvio-martins': [
 ('the-last-days-of-the-incas', 'lugar: o Peru dos incas, para onde leva grupos', 'trilha inca', 'peru'),
 ('antarctica-a-biography', 'lugar: Antártica, onde apoiou o programa brasileiro', 'antartica', 'antartica'),
 ('the-pantanal-swarts', 'lugar: Pantanal, onde criou um projeto', 'pantanal', 'pantanal')],
'valter-patrial': [
 ('the-pantanal-swarts', 'lugar: Pantanal, onde ele guia', 'pantanal', 'pantanal'),
 ('mammals-of-the-neotropics-central', 'tema: os mamíferos do Brasil central, como a onça', 'oncas pintadas|onca pintada', 'onca'),
 ('poesia-completa-manoel-de-barros', 'lugar: Pantanal', 'pantanal', 'pantanal'),
 ('andes-patagonicos', 'lugar: Torres del Paine, onde fotografou pumas', 'torres del paine', 'paine')],
'waldemar-niclevicz': [
 ('the-ascent-of-everest-hunt', 'lugar: Everest, que ele subiu em 1995', 'everest', 'hillary'),
 ('high-adventure-hillary', 'lugar: Everest', 'everest', 'everest'),
 ('my-life-at-the-limit', 'autor ligado ao perfil: Reinhold Messner', 'messner', 'messner'),
 ('k2-lies-and-treachery', 'lugar: K2, que ele subiu em 2000', 'k2', 'k2'),
 ('the-endless-knot', 'lugar: K2', 'k2', 'k2')],
}
