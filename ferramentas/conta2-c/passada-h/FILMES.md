# Links dos filmes do portal (Conta 2 H, 29/12/2026)
Os 215 títulos de `/content/film-library` (corpo 1.1.0), os 12 vídeos que tocam dentro da página e os 14 da Filmoteca. Um por um em `partes/filmes-resultado.tsv`. **Nada foi mudado no site e nenhum vídeo foi tocado.** Tudo foi lido de fora do Brasil.

| Resultado | Dos 215 | O que quer dizer |
|---|---|---|
| CERTO | 123 | a página abriu com o título certo. Em 45 delas o texto não mostra o vídeo: falta apertar o play |
| CERTO (API) | 38 | a lista oficial da NASA+ (31) ou do YouTube (7) confirma o título; a página em si não foi aberta |
| BLOQUEIO POR PAÍS | 2 | ver abaixo |
| NÃO ABRIU | 52 | **não quer dizer quebrado**: o site recusou a leitura automática, ou o endereço não apareceu na busca |

Nos 215, **nenhum link quebrado nem trocado foi visto**. Na Filmoteca, os 14 arquivos existem no Wikimedia Commons.

## Consertar
| Título | Problema | O que fazer |
|---|---|---|
| **Mapping Mammoth Cave**, o vídeo que toca dentro da página | **QUEBRADO**: no lugar do vídeo aparece uma mensagem de erro do Serviço de Parques (visto 2 vezes) | Tirar o player `https://www.nps.gov/media/video/embed.htm?id=AEE5DD73-BABF-4F9C-947F-37EE77F2D784` e deixar o link oficial, que abre com vídeo: https://www.nps.gov/media/video/view.htm?id=AEE5DD73-BABF-4F9C-947F-37EE77F2D784 |
| **Lisboa, Outras Formas de Vida** (RTP Play) | A página diz "Exclusivo para Portugal" | Tirar do ar, ou avisar no cartão. Não achei substituto |
| **Camino de la medicina ancestral** (RTVCPlay) | "No disponible en tu país", visto de fora do Brasil | Abrir do Brasil; se repetir, tirar. O filme de **Chiribiquete** leva ao mesmo site e pode ter o mesmo aviso |

## Trocar por um endereço melhor (oficial, aberto e conferido)
| Título | Hoje | Trocar por |
|---|---|---|
| Amazônia, Arqueologia da Floresta | https://sesc.digital/categorias/originais-sesctv (só a categoria; a série não aparece no texto) | https://sesctv.org.br/programas-e-series/amazonia-arqueologia-da-floresta |
| The Languages of Animals (1973) | https://rigb.org/node/4642 (não testado) | https://www.rigb.org/christmas-lectures/watch/1973/the-languages-of-animals |

Só se o de hoje falhar no navegador: **In the Heart of CERN in 1967**, https://home.cern/resources/video/cern/heart-cern-1967 ; **Cerro Torre**, https://www.redbull.tv/pt_BR/page/rrn:content:films:4832e156-b64e-5a19-91ea-21b9f68769e7/cerro-torre
Em **En las riberas del Igará Paraná** e **Na Misak** só vi o trailer: conferir se o filme inteiro toca.

## Falta abrir à mão, do Brasil
Primeiro os 9 vídeos em arquivo que tocam dentro da página (5 da ESO e 4 do serviço geológico dos EUA): não abri para não baixar. É apertar o play em cada um. Depois, os 52:

**arquivos.rtp.pt** (21): [Gago Coutinho: O Almirante com Alma de Tenente](https://arquivos.rtp.pt/conteudos/gago-coutinho-o-almirante-com-alma-de-tenente/); [Homens e Aviões: Gago Coutinho](https://arquivos.rtp.pt/conteudos/gago-coutinho-2/); [Serpa Pinto, o Toque do Clarim](https://arquivos.rtp.pt/conteudos/serpa-pinto-o-toque-do-clarim/); [O Infante de Sagres](https://arquivos.rtp.pt/conteudos/o-infante-de-sagres/); [A Grande Aventura](https://arquivos.rtp.pt/programas/a-grande-aventura/); [A Passagem para o Índico](https://arquivos.rtp.pt/programas/a-passagem-para-o-indico/); [Por Mares Nunca Dantes Navegados](https://arquivos.rtp.pt/conteudos/por-mares-nunca-dantes-navegados-parte-i-3/); [De Portugal à Índia](https://arquivos.rtp.pt/conteudos/a-rota-do-cabo/); [Um Vulcão Não Pára a Vida](https://arquivos.rtp.pt/conteudos/um-vulcao-nao-para-a-vida/); [Ilhas de Vulcões e Baleeiros](https://arquivos.rtp.pt/conteudos/ilhas-de-vulcoes-e-baleeiros/); [Baleia à Vista](https://arquivos.rtp.pt/conteudos/baleia-a-vista/); [Missão Açores](https://arquivos.rtp.pt/programas/missao-acores/); [Ilhas de Bruma](https://arquivos.rtp.pt/programas/ilhas-de-bruma/); [O Mar e a Terra](https://arquivos.rtp.pt/programas/o-mar-e-a-terra/); [Biologia Marítima](https://arquivos.rtp.pt/conteudos/biologia-maritima/); [Lynx Pardinus, Lynx Perdidus?](https://arquivos.rtp.pt/conteudos/lynx-pardinus-lynx-perdidus-parte-i/); [Viagem Philosophica](https://arquivos.rtp.pt/conteudos/viagem-philosophica-episodio-1/); [As Lágrimas Amargas da Amazónia](https://arquivos.rtp.pt/conteudos/as-lagrimas-amargas-da-amazonia-parte-i/); [Avenida Brasil](https://arquivos.rtp.pt/conteudos/avenida-brasil-ep-02-parte-i/); [Tropicália](https://arquivos.rtp.pt/programas/tropicalia/page/2/); [Açores, Prodígio da Natureza](https://arquivos.rtp.pt/conteudos/acores-prodigio-da-natureza/)

**videosaude.icict.fiocruz.br** (5): [Oswaldo Cruz na Amazônia](https://videosaude.icict.fiocruz.br/filmes/oswaldo-cruz-na-amazonia/); [Baniwa: Uma história de plantas e curas](https://videosaude.icict.fiocruz.br/filmes/baniwa-uma-historia-de-plantas-e-curas/); [Saúde! Velho Chico](https://videosaude.icict.fiocruz.br/filmes/saude-velho-chico/); [Eu + 1: uma jornada de saúde mental na Amazônia](https://videosaude.icict.fiocruz.br/filmes/eu-1-uma-jornada-de-saude-mental-na-amazonia/); [Entre benzeiros e canoas: os agentes de saúde da Amazônia](https://videosaude.icict.fiocruz.br/filmes/entre-benzeiros-e-canoas-os-agentes-de-saude-da-amazonia/)

**www.biointeractive.org** (4): [The Origin of Species: The Beak of the Finch](https://www.biointeractive.org/classroom-resources/origin-species-beak-finch); [Great Transitions: The Origin of Humans](https://www.biointeractive.org/classroom-resources/great-transitions-origin-humans); [Selection for Tuskless Elephants](https://www.biointeractive.org/classroom-resources/selection-tuskless-elephants); [Surveying Gorongosa’s Biodiversity](https://www.biointeractive.org/classroom-resources/surveying-gorongosas-biodiversity)

**sesctv.org.br** (3): [Expedições](https://sesctv.org.br/programas-e-series/expedicoes/); [Interdependence](https://sesctv.org.br/programas-e-series/interdependence/); [Territórios de Resistência: Florestanias, Sertanias, Ribeirias](https://sesctv.org.br/programas-e-series/territorios-de-resistencia/)

**videos.cern.ch** (3): [The Story of CERN: a 50 Year Journey to the Heart of Matter](https://videos.cern.ch/record/809062); [In the Heart of CERN in 1967](https://videos.cern.ch/record/43113); [CERN Underground 3D](https://videos.cern.ch/record/1640987)

**www.canal-u.tv** (3): [Arctique](https://www.canal-u.tv/video/cerimes/arctique.9064); [Le Karthala, un volcan méconnu ?](https://www.canal-u.tv/chaines/universite-numerique-de-la-reunion/le-karthala-un-volcan-meconnu); [L’île Maurice, un volcan oublié](https://www.canal-u.tv/chaines/universite-numerique-de-la-reunion/l-ile-maurice-un-volcan-oublie)

**revistapesquisa.fapesp.br** (2): [Pesquisadores chegam pela primeira vez à Serra do Imeri](https://revistapesquisa.fapesp.br/pesquisadores-chegam-pela-primeira-vez-a-serra-do-imeri/); [Os segredos da floresta](https://revistapesquisa.fapesp.br/os-segredos-da-floresta/)

**www.inrap.fr** (2): [Les esclaves oubliés de Tromelin](https://www.inrap.fr/les-esclaves-oublies-de-tromelin-9513); [L’archéologue et le bulldozer](https://www.inrap.fr/l-archeologue-et-le-bulldozer-9517)

**www.redbull.com** (2): [Cerro Torre: A Snowball’s Chance in Hell](https://www.redbull.com/br-pt/escalada-filme-cerro-torre-o-maior-desafio); [Pororoca](https://www.redbull.com/br-pt/surf-filme-pororoca)

**rigb.org** (1): [The Languages of Animals (Christmas Lectures 1973)](https://rigb.org/node/4642)

**sesc.digital** (1): [Amazônia, Arqueologia da Floresta](https://sesc.digital/categorias/originais-sesctv)

**www.biodiversidad.gob.mx** (1): [Bios, Naturaleza y Sociedad](https://www.biodiversidad.gob.mx/bios/)

**www.redbull.tv** (1): [Lunag Ri 2nd Attempt](https://www.redbull.tv/en/page/page:rrn:content:films:dfa9eb78-4e8f-58a4-9ed1-55b9e9b7ed14/lunag-ri-2nd-attempt)

**www.rtp.pt** (1): [Meia Milha Para Baixo](https://www.rtp.pt/play/p16106/meia-milha-para-baixo)

**www.youtube.com** (1): [Human](https://www.youtube.com/channel/UC4mGRD3WLYVVc4JI5LrXxUw)

**www12.senado.leg.br** (1): [Brasil no Olhar dos Viajantes, episódio 4](https://www12.senado.leg.br/tv/programas/documentarios/2013/02/brasil-no-olhar-dos-viajantes-episodio-4)
