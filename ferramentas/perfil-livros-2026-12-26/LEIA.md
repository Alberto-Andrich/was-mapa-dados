# "Para ler" dos perfis de aventureiros: só livros com relação clara (26/12/2026)

## O problema
A faixa é montada por `v1/livros/perfil-livros-1.0.4.js` (rodapé do modelo Aventureiros). Os títulos vêm da rota `/v1/cms/livros-perfil-1.json` do Worker (`worker/index.js`, função `livrosPerfil`). Três defeitos:
1. **Conta palavras comuns.** Cada palavra de 6 letras ou mais que aparece no perfil e no texto do livro vale 1 ponto: "brasil", "depois", "primeiro", "passou", "retrato". Com 4 pontos o livro entra.
2. **Acha "mar" dentro de outras palavras.** Os trechos de `CAT_EST` são buscados em qualquer lugar do texto. "**Mar**cos" e "Walde**mar**" viram o tema Oceanos e navegação, e todo livro dessa estante ganha 2 pontos. Também: "h**avia**" vira Aviação, "deficiência" vira Ciência, "p**artic**ipações" vira Polos.
3. **Sorteia 4 entre 16**, sem olhar os pontos.

Assim entraram "They Came to Japan" (4 pontos, 2 deles por "Marcos") e "Island of the Blue Foxes" (6 pontos, 2 por "Waldemar").

## Tamanho
Conta refeita aqui (`conta.py`): em **26 dos 32 perfis**, metade ou mais dos livros sorteáveis é fraca; nos 32 há ao menos um. É **estimativa**: as estantes foram adivinhadas e "fraco" é por palavra de tema. Só Marcos Palhares e Waldemar Niclevicz usam a resposta real da rota; neles a estimativa acertou 12 e 14 dos 16 livros.

## A correção
- `v1/livros/perfil-livros-1.0.5.js`: "Para ler" só com a lista abaixo, até 4 por visita. Perfil fora da lista: **a faixa não aparece**. "Livros de <nome>" não muda, e o que está nela não se repete.
- `v1/livros/perfil-para-ler-1.json`: a lista (32 perfis, 114 pares, 77 livros), gerada por `gerar.py` a partir de `relacoes.py`. O gerador para se a prova não estiver no texto do perfil e no do livro.
- Tráfego: os cartões vêm de `/v1/cms/livros-bib-1.json` (Cloudflare, a mesma da Biblioteca), pedida só quando a pessoa chega perto da faixa. É uma resposta maior que a de hoje.
- O Worker não muda. A regra antiga continua na rota, mas o script novo não a usa.

## Onde trocar
1. Enviar ao GitHub os dois arquivos de `v1/livros/` e esperar a Cloudflare.
2. Webflow, rodapé do modelo **Aventureiros**: `perfil-livros-1.0.4.js` vira `perfil-livros-1.0.5.js` (conferir antes qual versão está lá). Se a linha tiver `integrity`: `sha384-NlMqJJkjKQhnnoUERPtE9kyRoAnkuajUxvXN5M+nOrW0UaOEs7+EB0puOcFWZebm`
3. Publicar só no espelho e ver Marcos Palhares, Waldemar Niclevicz e Carolina Schrappe (um livro só), claro e escuro.

Desfazer: voltar a linha para 1.0.4. O modelo Grandes exploradores não usa este script.

## Perfil novo ou livro novo
Acrescentar em `relacoes.py`, mudar o nome do arquivo em `gerar.py` para `perfil-para-ler-2.json` e fazer versão nova do script. Sem isso, o perfil novo fica sem "Para ler".

## Teste
`teste.py`, página montada aqui com os scripts reais: 32 perfis; claro e escuro em 1366, 500 e 390 px; 4 línguas; contraste mínimo 5,7; perfil fora da lista; rotas fora do ar. Tudo certo.
**Não testado:** a página de verdade no Webflow, a rota real com o script novo, as capas e os autores verdadeiros (no teste são substitutos). O texto dos perfis é o das cópias de 26/12, em parte anterior às correções do dia; Gustavo Ziller foi conferido pela cópia em espanhol.

## Perfil x livro x motivo
"Hoje" = livros com relação entre os sorteáveis da regra antiga (estimativa).

| Perfil | Hoje | Livro | Motivo |
|---|---|---|---|
| al-andrich | 5 de 16 | Rota Polar (`rota-polar`) | autor das fotos da expedição |
|  |  | Mundo por Terra: cada canto do mundo (`mundo-por-terra-cada-canto-do-mundo`) | escreveu a apresentação do livro |
|  |  | The Highest Andes (`the-highest-andes`) | lugar: Aconcágua, onde fotografou em 2013 |
|  |  | Arctic Labyrinth (`arctic-labyrinth`) | lugar: Passagem Noroeste, que ele filmou em 2022 |
|  |  | The Pantanal of Brazil, Bolivia and Paraguay (`the-pantanal-swarts`) | lugar: Pantanal, onde documentou o incêndio de 2020 |
| alcides-falanghe-e-tatiana-zanardi | 3 de 16 | The Silent World (`the-silent-world`) | tema: mergulho autônomo |
|  |  | Jacques Cousteau: The Sea King (`jacques-cousteau-the-sea-king`) | tema: viver a bordo filmando o fundo do mar |
|  |  | Mar calmo não faz bom marinheiro (`mar-calmo-nao-faz-bom-marinheiro`) | tema: trocar a terra por um barco a vela |
|  |  | The World Is Blue (`the-world-is-blue`) | tema: proteção do oceano (Projeto Oceano Vivo) |
| ale-dupont | 6 de 16 | Into the Planet (`into-the-planet`) | tema: mergulho em caverna |
|  |  | The Longest Cave (`the-longest-cave`) | tema: a ligação entre duas cavernas, como a que ele fez em Brejões |
|  |  | Beyond Mammoth Cave (`beyond-mammoth-cave`) | tema: a ligação entre duas cavernas |
|  |  | Ten Years Under the Earth (`ten-years-under-the-earth`) | tema: mergulho e exploração de cavernas |
| alexandre-socci | 7 de 16 | Rota Polar (`rota-polar`) | autor das fotos da expedição |
|  |  | A Woman in the Polar Night (`a-woman-in-the-polar-night`) | lugar: Svalbard, onde fotografou o salto de 2012 |
|  |  | Into the Planet (`into-the-planet`) | tema: mergulho em caverna e gelo |
|  |  | Arctic Labyrinth (`arctic-labyrinth`) | lugar: Passagem Noroeste, que cruzou em 2022 |
| allan-piccinin | 3 de 16 | The Living Sea (`the-living-sea`) | autor que o inspirou (Cousteau) e o naufrágio do Thistlegorm |
|  |  | The Silent World (`the-silent-world`) | autor que o inspirou (Cousteau) |
|  |  | Shipwrecks from the Egyptian Red Sea (`shipwrecks-from-the-egyptian-red-sea`) | tema: naufrágios do Mar Vermelho |
|  |  | Diving the Thistlegorm (`diving-the-thistlegorm`) | lugar: o naufrágio do Thistlegorm |
|  |  | The Beak of the Finch (`the-beak-of-the-finch`) | lugar: Galápagos, onde mergulhou em 2026 |
| alvanir-jornada-oliveira | 2 de 16 | The Silent World (`the-silent-world`) | tema: mergulho autônomo, que ele ensina desde 1997 |
|  |  | Jacques Cousteau: The Sea King (`jacques-cousteau-the-sea-king`) | tema: a invenção do equipamento de mergulho |
| arthur-simoes | 1 de 16 | Jupiter's Travels (`jupiters-travels`) | tema: volta ao mundo em duas rodas |
|  |  | Mundo por Terra (`mundo-por-terra`) | tema: volta ao mundo por terra, de brasileiros |
|  |  | The Blue Nile (`the-blue-nile-moorehead`) | lugar: o Nilo Azul, na Etiópia, por onde pedalou |
| beto-pandiani | 7 de 16 | The North West Passage (`the-north-west-passage-amundsen`) | lugar: Passagem Noroeste, da Rota Polar |
|  |  | Northern Passage (`northern-passage`) | tema: o Ártico num barco pequeno de vários cascos |
|  |  | Arctic Labyrinth (`arctic-labyrinth`) | lugar: Passagem Noroeste |
|  |  | Passagem Noroeste 2022 (`passagem-noroeste-2022`) | lugar: a mesma passagem, no mesmo ano |
| carolina-schrappe | 3 de 16 | The Silent World (`the-silent-world`) | tema: mergulho, que ela ensina |
| celso-cavallini | 4 de 16 | The Atlantic Forest (`the-atlantic-forest-marques-grelle`) | lugar: Mata Atlântica, tema da série Parques |
|  |  | With Broadax and Firebrand (`with-broadax-and-firebrand`) | lugar: Mata Atlântica, tema da série Parques |
| coronel-leite | 7 de 16 | 438 Days (`438-days`) | tema: sobrevivência |
|  |  | Tocando o vazio (`tocando-o-vazio`) | tema: sobrevivência |
|  |  | Trapped! The Story of Floyd Collins (`trapped-the-story-of-floyd-collins`) | tema: resgate |
| cristian-dimitrius | 4 de 16 | The Pantanal of Brazil, Bolivia and Paraguay (`the-pantanal-swarts`) | lugar: Pantanal, onde filmou onças |
|  |  | Mammals of the Neotropics, Volume 3 (`mammals-of-the-neotropics-central`) | tema: os mamíferos do Brasil central, como a onça |
| danilo-espana-e-luah-galvao | 0 de 16 | The Last Days of the Incas (`the-last-days-of-the-incas`) | lugar: Peru dos incas, da expedição de 2015 |
|  |  | Mundo por Terra (`mundo-por-terra`) | tema: casal brasileiro em volta ao mundo |
|  |  | Jupiter's Travels (`jupiters-travels`) | tema: volta ao mundo por terra |
| fernando-barros | 4 de 16 | Across East African Glaciers (`across-east-african-glaciers`) | lugar: Kilimanjaro, que ele subiu |
|  |  | The Highest Andes (`the-highest-andes`) | lugar: Aconcágua, que ele subiu |
|  |  | Innocent Killers (`innocent-killers`) | lugar: Ngorongoro e Serengeti, onde fez safáris |
|  |  | Andes patagónicos (`andes-patagonicos`) | lugar: Andes patagônicos, onde fez trekking |
| guilherme-kodja | 2 de 16 | The World Is Blue (`the-world-is-blue`) | tema: proteção do oceano |
|  |  | Abrolhos (`abrolhos-capellas`) | tema: baleias-jubarte do litoral brasileiro |
| gustavo-ziller | 15 de 16 | The Ascent of Everest (`the-ascent-of-everest-hunt`) | lugar: Everest, que ele subiu em 2021 |
|  |  | High Adventure (`high-adventure-hillary`) | lugar: Everest |
|  |  | No ar rarefeito (`no-ar-rarefeito`) | lugar: Everest |
|  |  | Honouring High Places (`honouring-high-places`) | tema: Sete Cumes; Junko Tabei foi a primeira mulher a completar |
| igor-bely | 9 de 16 | Rota Polar (`rota-polar`) | autor das fotos da expedição |
|  |  | Atlântico: Travessias (`atlantico-travessias`) | autor das fotos do livro |
|  |  | Travessia do Pacífico (`travessia-do-pacifico`) | expedição de que participou |
|  |  | Travessia do Drake (`travessia-do-drake`) | expedição em que foi apoio |
|  |  | Rota Boreal: expedição ao Círculo Polar Ártico (`rota-boreal`) | expedição em que foi apoio |
|  |  | Time on Ice (`time-on-ice`) | tema: vida em veleiro na Antártica; o texto do livro cita os Bely |
| karina-oliani | 3 de 16 | Savage Summit: The Life and Death of the First Women of K2 (`savage-summit`) | lugar: K2; as primeiras mulheres no cume |
|  |  | Honouring High Places (`honouring-high-places`) | lugar: Everest; a primeira mulher no cume |
|  |  | The Endless Knot (`the-endless-knot`) | lugar: K2 |
|  |  | Annapurna: A Woman’s Place (`annapurna-a-womans-place`) | tema: mulheres no Himalaia |
| liz-parkinson | 4 de 16 | The World Is Blue (`the-world-is-blue`) | tema: defesa dos oceanos |
|  |  | Into the Planet (`into-the-planet`) | tema: mergulho em caverna, em que ela é certificada |
|  |  | The Silent World (`the-silent-world`) | tema: mergulho, que ela ensina |
| madhusudan-deepak-patidar | 12 de 16 | The Crystal Horizon (`the-crystal-horizon`) | lugar: Everest, que ele subiu em 2017 |
|  |  | Into the Silence (`into-the-silence`) | lugar: Everest |
|  |  | No ar rarefeito (`no-ar-rarefeito`) | lugar: Everest |
|  |  | Across East African Glaciers (`across-east-african-glaciers`) | lugar: Kilimanjaro, que ele subiu |
| marcio-lisa | 4 de 16 | Serengeti Shall Not Die (`serengeti-shall-not-die`) | lugar: Serengeti, onde guia safáris de foto |
|  |  | The Serengeti Lion (`the-serengeti-lion`) | lugar: Serengeti |
|  |  | Innocent Killers (`innocent-killers`) | lugar: Ngorongoro; livro de um fotógrafo de natureza |
|  |  | The Pantanal of Brazil, Bolivia and Paraguay (`the-pantanal-swarts`) | lugar: Pantanal, onde fotografa onças |
| marco-brotto | 3 de 16 | Arctic Dreams (`arctic-dreams`) | lugar: Ártico, das expedições dele |
|  |  | A Woman in the Polar Night (`a-woman-in-the-polar-night`) | tema: a noite polar na Noruega ártica |
|  |  | This Cold Heaven (`this-cold-heaven`) | lugar: Groenlândia, onde viu a aurora |
| marcos-palhares | 7 de 16 | Missão cumprida (`missao-cumprida`) | autor ligado ao perfil: Marcos Pontes fez o prefácio do livro dele |
|  |  | Road to the Stars (`road-to-the-stars`) | autor ligado ao perfil: Yuri Gagarin |
|  |  | Two Sides of the Moon (`two-sides-of-the-moon`) | tema: espaço |
|  |  | Carrying the Fire (`carrying-the-fire`) | tema: espaço |
|  |  | Half Mile Down (`half-mile-down`) | tema: descer ao mar profundo num submergível |
| max-fercondini | 3 de 16 | Una Isi Kayawa: livro da cura (`una-isi-kayawa`) | citado no perfil: o Livro da Cura do povo Huni Kuin |
|  |  | Cem dias entre céu e mar (`cem-dias-entre-ceu-e-mar`) | lugar: a travessia do Atlântico |
|  |  | A volta ao mundo em solitário (`a-volta-ao-mundo-em-solitario`) | tema: brasileiro que vive da vela |
|  |  | Sozinho ao redor do mundo (`sozinho-ao-redor-do-mundo`) | tema: vida num veleiro |
| maximo-kausch | 11 de 16 | The Andes: A Guide for Climbers (`the-andes-a-guide-for-climbers`) | lugar: os Andes, onde tem o recorde |
|  |  | The Highest Andes (`the-highest-andes`) | lugar: Aconcágua, onde guia expedições |
|  |  | From the Alps to the Andes (`from-the-alps-to-the-andes`) | autor ligado ao perfil: Matthias Zurbriggen |
|  |  | The Endless Knot (`the-endless-knot`) | lugar: K2 |
|  |  | K2: Lies and Treachery (`k2-lies-and-treachery`) | lugar: K2 |
| mike-oshea | 13 de 16 | South (`south-shackleton`) | tema: a rota de Shackleton, que ele refez |
|  |  | A incrível viagem de Shackleton (`a-incrivel-viagem-de-shackleton`) | tema: a rota de Shackleton |
|  |  | The Endurance (`the-endurance-caroline-alexander`) | tema: a rota de Shackleton |
|  |  | The First Crossing of Greenland (`the-first-crossing-of-greenland`) | lugar: Groenlândia, que ele cruzou |
| roy-rudnick-e-michelle-weiss | 3 de 16 | Jupiter's Travels (`jupiters-travels`) | tema: volta ao mundo por terra |
|  |  | O Mundo ao Lado (`o-mundo-ao-lado`) | tema: volta ao mundo por terra, de um brasileiro |
|  |  | In Siberia (`in-siberia`) | lugar: Sibéria, da segunda volta |
| ruver-bandeira | 10 de 16 | Diving the Thistlegorm (`diving-the-thistlegorm`) | tema: fotografia submarina |
|  |  | Into the Planet (`into-the-planet`) | tema: cavernas e mergulho |
|  |  | Great Caves of the World (`great-caves-of-the-world`) | tema: cavernas em fotos |
| sanner-moraes | 4 de 13 | Serra da Canastra (`serra-da-canastra-dba`) | lugar: Serra da Canastra |
|  |  | Viagem às nascentes do rio São Francisco (`voyage-aux-sources-du-rio-de-s-francisco`) | lugar: Serra da Canastra |
| silvio-martins | 8 de 16 | The Last Days of the Incas (`the-last-days-of-the-incas`) | lugar: o Peru dos incas, para onde leva grupos |
|  |  | Antarctica: A Biography (`antarctica-a-biography`) | lugar: Antártica, onde apoiou o programa brasileiro |
|  |  | The Pantanal of Brazil, Bolivia and Paraguay (`the-pantanal-swarts`) | lugar: Pantanal, onde criou um projeto |
| valter-patrial | 3 de 16 | The Pantanal of Brazil, Bolivia and Paraguay (`the-pantanal-swarts`) | lugar: Pantanal, onde ele guia |
|  |  | Mammals of the Neotropics, Volume 3 (`mammals-of-the-neotropics-central`) | tema: os mamíferos do Brasil central, como a onça |
|  |  | Poesia completa (`poesia-completa-manoel-de-barros`) | lugar: Pantanal |
|  |  | Andes patagónicos (`andes-patagonicos`) | lugar: Torres del Paine, onde fotografou pumas |
| waldemar-niclevicz | 5 de 16 | The Ascent of Everest (`the-ascent-of-everest-hunt`) | lugar: Everest, que ele subiu em 1995 |
|  |  | High Adventure (`high-adventure-hillary`) | lugar: Everest |
|  |  | My Life at the Limit (`my-life-at-the-limit`) | autor ligado ao perfil: Reinhold Messner |
|  |  | K2: Lies and Treachery (`k2-lies-and-treachery`) | lugar: K2, que ele subiu em 2000 |
|  |  | The Endless Knot (`the-endless-knot`) | lugar: K2 |
