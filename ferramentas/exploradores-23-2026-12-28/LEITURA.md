# Segunda leitura da montagem dos 23 (28/12/2026, 14h)

Lidos: `mapas.py`, `eventos.py`, `ajustes.py`, `mapa_exploradores.py`, legendas e textos alternativos nas 4 línguas, contra os 23 perfis em português e, por termos, contra os textos em inglês, espanhol e francês. Nenhum `.py` das pastas de origem mudou.

**Resultado: PODE subir N, A, C e D.** Tudo foi gerado de novo: 92 itens, todas as fotos existem, sem erro.

## Pontos no mapa
| Perfil, ponto | Antes (lon, lat) | Depois | Motivo e fonte |
|---|---|---|---|
| Serpa Pinto, Lialui | 22.68, -15.22 | 23.02, -15.22 | Estava a uns 37 km, perto de Kalabo. [Lealui](https://en.wikipedia.org/wiki/Lealui) |
| Capelo, rio Cuango | 16.7, -7.4 | 17.1, -7.4 | Estava uns 40 km fora do rio. Rio e fronteira em `v1/mapa-base-natural-earth.json` |
| Ivens, rio Cunene | 16.9, -15.6 | 14.9, -16.7 | Estava a mais de 150 km do rio. Humbe, à beira do Cunene (GeoNames); o [artigo das amostras de 2021](https://repositorio.lneg.pt/bitstreams/9c851bad-5457-4220-be90-77b00c6c0d4c/download) cita Humbi e o rio Caculuvar |
| Maupertuis, Käymäjärvi | 22.6, 67.55 | 22.95, 67.38 | A pedra fica a 26 km a noroeste de Pajala. [Käymäjärvi inscriptions](https://en.wikipedia.org/wiki/K%C3%A4ym%C3%A4j%C3%A4rvi_inscriptions). Segue como aproximado |
| Hooker, Chungthang | 88.53, 27.6 | 88.65, 27.6 | [Chungthang](https://www.wikipedia.org/wiki/Chungthang) |
| Hooker, passo Donkia | 88.77, 28.02 | 88.77, 27.99 | [Dongkha La](https://en.wikipedia.org/wiki/Dongkha_La) |
| Caton-Thompson, Hureidha | 48.45, 15.6 | 48.18, 15.6 | [Ḩurayḑah](https://www.geodatos.net/en/coordinates/yemen/huraidha) |
| Chagas, Manguinhos | -43.2, -22.91 | -43.24, -22.88 | Estava no centro do Rio. Ponto posto por mim, sem fonte aberta |
| Meggers, rio Napo | -75.9, -0.9 | -75.53, -0.79 | Tiputini, base da expedição (GeoNames) |
| Müller, Teresópolis | sem aviso | "Ponto aproximado", 4 línguas | Não achei a coordenada da antiga colônia |

As **linhas** passam pelos pontos novos (`ROTA`, em `mapas.py`). A travessia de 1884 e 1885 tinha dois traçados diferentes, um em Capelo e outro em Ivens; agora é o mesmo.

## Datas
| Perfil, ponto | Antes | Depois | Fonte |
|---|---|---|---|
| Meggers, rio Napo | Anos 1950 (de memória) | 1956 (o autor da montagem já tinha trocado) | Confirmado: trabalho de campo de outubro a dezembro de 1956, a partir de Tiputini. [Smithsonian](https://repository.si.edu/items/7270e7a7-9b8e-42d4-90e3-0484d99600f6) |
| Capelo, Duque de Bragança | 1878 e 1879 | 1879 | Chegaram em 30 de março de 1879. [Capello e Ivens, vol. 2](https://archive.org/stream/frombenguellatot02cape/frombenguellatot02cape_djvu.txt) |
| Müller, Blumenau | 1852 a 1897 | 1852–1856 e 1867–1897 | Perfil: de 1856 a 1867 ele viveu em Desterro |
| Chagas, Sena Madureira | 1913 | 1912 e 1913 | O perfil só data a viagem inteira |
| Roosevelt, Pedra Pintada | 1991 e 1992 | 1988, 1991 e 1992 | Perfil: Sadeck a levou à caverna em 1988; a escavação veio depois. O texto do ponto agora separa as duas coisas |

Datas que não estão no corpo do perfil e foram **confirmadas**, sem mudar: Maclay em Buitenzorg, Ambon (1874) e Johor ([ADB](https://adb.anu.edu.au/biography/mikluhomaklai-nicholai-nicholaievich-4198)); Hooker em Calcutá, 12/1/1848 ([Himalayan Club](https://himalayanclub.org/hj/16/7/sir-joseph-hooker-k-g-s-i-m-d-d-c-l-f-r-s)); Faium 1924 a 1928 e Kharga 1930 a 1933 ([Encyclopedia.com](https://encyclopedia.com/women/encyclopedias-almanacs-transcripts-and-maps/caton-thompson-gertrude-1888-1985)); Uhle em Ica, 1901 ([Muse](https://muse.jhu.edu/books/9781587292231/9781587292231-6.pdf)) e em Arica, 1916 a 1919 ([Indiana](https://journals.iai.spk-berlin.de/index.php/indiana/article/download/1837/1475/3795)); Haeckel no mar Vermelho, 1873 ([Bölsche](https://projekt-gutenberg.org/authors/wilhelm-boelsche/books/ernst-haeckel/chapter/9)).

Os 28 fatos da Linha do tempo e do Neste dia e as 23 fichas (nascimento, morte, lugar, feito) batem com os perfis. Nenhuma data mudou neles.

## Texto
| Onde | Antes | Depois | Motivo |
|---|---|---|---|
| Haeckel, mar Vermelho | Outra das viagens de estudo dele. | Foi ver os bancos de coral de Tur, no Sinai. | Dizia pouco; mesma fonte da data |
| Hooker, texto alternativo | aos 38 anos | em 1855 | Fez 38 só em 30 de junho; o desenho só garante o ano |
| Inglês | Kwango, Torne valley, base line, Faiyum | Cuango, Tornio valley, baseline, Fayum | Como nos perfis |
| Espanhol | raja, Fayún, Manaus, Santa Barbara, laklãnõ, yakut y evenki, Glaciar de Unteraar | rajá, Fayum, Manaos, Santa Bárbara, Laklãnõ, yakutas y evenkis, Glaciar del Unteraar | Como nos perfis |
| Espanhol, ficha de Agassiz | era del hielo | edad de hielo | Como no perfil |
| Francês | Kwango, vallée de la Tornio, Sames, iakoutes, les Ticuna, hommes bhotias, Sherpas, baie Rensselaer, glacier d’Unteraar | Cuango, vallée du Tornio, Samis, yakoutes, les Ticunas, les Bhotias, sherpas, baie de Rensselaer, glacier de l’Unteraar | Como nos perfis |
| Francês | ère glaciaire | âge glaciaire (Roosevelt), âge de glace (Agassiz) | Como nos perfis |
| Francês | au Santa Catarina; au fond du Minas | dans le Santa Catarina; de (ou dans) l’intérieur du Minas | Mais natural |

Sem travessão longo. O aviso "números diferentes" do `gerar_mini.py` (Taperinha, Arica, Papeete) é só "7 mil" em português contra "7,000" nas outras: certo.

## Fotos
- **Hooker, cartão e corpo:** cabeça inteira; legenda e texto alternativo combinam.
- **Hooker, gravura Wellcome:** todas as pessoas inteiras; flores, coletores e o carregador com o cesto estão lá.
- **Chagas, Moléstia "Carlos Chagas":** ele está de pé, ao fundo, lendo. Ampliada: os cartazes atrás dele não deixam reconhecer ninguém. O retrato do cartão está inteiro.
- Os 23 cartões foram vistos juntos: nenhuma cabeça cortada.

## `mapa_exploradores.py aplicar`
**Funciona no repositório real.** Faltava na cópia `ferramentas/guias/gerar_totais.py`, que `ferramentas/mapa/gerar_guias.py` importa; no repositório ele existe. Rodei numa cópia completa, em pasta temporária: 333 registros viram 356, "sem erro", repetir não duplica, e `desfazer` deixa os 3 arquivos idênticos. Na mesma cópia, `instalar.py copiar`, `aplicar-eventos.py aplicar` (28 fatos; repetir soma 0) e `variantes.py aplicar` também foram até o fim.

## Não conferido
- A página montada e o mapa interativo na tela, claro e escuro, celular e computador.
- Os ids no Webflow: só que são 23, válidos e sem repetição.
- Os textos dos perfis em inglês, espanhol e francês não foram relidos inteiros; valem as LEITURA.md de origem.
- A latitude em que Capelo e Ivens chegaram ao Cuango: o ponto está no rio, mas a altura é aproximada.
