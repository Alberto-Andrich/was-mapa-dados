# RETORNO: galeria "Um dia em Marrakech" (Conta 2 J para Conta 1, 31/12/2026)
**TEXTOS APROVADOS pelo Alberto em 31/12/2026, 17h28:** abertura, legendas (com a 1 corrigida) e o resto como está. Nada foi gravado nem publicado. No GitHub, só na ramificação conta2-j/marrakech.

## O que mudou (só em `textos.py`; os 3 JSON foram gerados de novo)
- 10 legendas em português: as aprovadas, palavra por palavra (só o apóstrofo e as aspas seguem o padrão do arquivo). Traduzidas para en, es e fr.
- Título da foto 9: "Loja de ervas e especiarias", como na lista aprovada (era "Loja de ervas"), nas 4 línguas.
- Abertura nova, 2 parágrafos, 4 línguas. **Aprovada.**
- Resumo: agora cita Marrakech e o nome do hotel. Tags: entraram especiarias e o nome do hotel.
- Texto alternativo das fotos 1, 4, 6, 8, 9, 10 e 11: refeito para não repetir a legenda. As fotos 2, 5 e 7 ficaram como estavam, menos uma correção em espanhol na 7 ("Estantes blancos").
- Novo: este arquivo. A prévia, `leitura.json` e `LEGENDAS-APROVADAS.md` não estão no repositório: seguem só no zip.

## Conferido
- Legendas e títulos em pt iguais a LEGENDAS-APROVADAS.md, por script, e cada um olhado na foto certa.
- JSON: 4 línguas, 10 fotos em cada, na ordem; nenhuma menção à foto 3; sem travessão nem horário nos textos; o desfazer devolve os valores de `leitura.json`.
- Fotos, os 2 .js, `monta.py` e `leitura.json` iguais aos recebidos (SHA-256).
- Prévia no Chrome, 390 e 1440 px, claro e escuro, 4 línguas: 10 fotos carregadas, sem rolagem lateral. No celular, a legenda mais longa ocupa 7 linhas; no computador, 4.

## Atenção
- Foto 1: a legenda aprovada mudou para "com poltronas de couro capitonê e lareira ao fundo" (era "em volta da lareira"), nas 4 línguas.
- `monta.py` põe um traço em "Alberto Andrich – título" nos dados para buscadores. Não aparece na página e não foi mexido.

## Não testado
- O modelo real do site (mosaico, visor, cartão do guia): legendas de até 7 linhas precisam ser olhadas no visor do celular.
- Trava do CMS, gravação e endereços das fotos no Worker.
- As fontes não foram abertas de novo: os fatos são os da lista recebida. Traduções sem revisão de falante nativo.

## Abertura nova (aprovada)

**pt**

> Um hotel, um jardim, lojas de ervas e uma estação de trem: Marrakech em dez fotos de Alberto Andrich, todas de 5 de fevereiro de 2014. A série começa no hotel Les Jardins de l’Agdal, entre as poltronas de couro da sala e a água azul da piscina.

> Depois vêm os cactos do jardim que o pintor Jacques Majorelle começou em 1923 e o memorial de Yves Saint Laurent, que ajudou a salvar o lugar. Dromedários esperam o próximo passeio, potes e cestos enchem de cor as lojas de ervas e uma mulher passa pela calçada. A última foto é no saguão da estação de trem, com a luz atravessando o arco de vidro.

**en**

> A hotel, a garden, herb shops and a railway station: Marrakech in ten photos by Alberto Andrich, all from 5 February 2014. The series starts at the hotel Les Jardins de l’Agdal, between the leather armchairs of the lounge and the blue water of the pool.

> Next come the cacti of the garden that the painter Jacques Majorelle began in 1923 and the memorial to Yves Saint Laurent, who helped save the place. Dromedaries wait for the next ride, jars and baskets fill the herb shops with colour and a woman walks by on the pavement. The last photo is in the hall of the railway station, with light coming through the glass arch.

**es**

> Un hotel, un jardín, tiendas de hierbas y una estación de tren: Marrakech en diez fotos de Alberto Andrich, todas del 5 de febrero de 2014. La serie empieza en el hotel Les Jardins de l’Agdal, entre los sillones de cuero del salón y el agua azul de la piscina.

> Luego vienen los cactus del jardín que el pintor Jacques Majorelle empezó en 1923 y el memorial de Yves Saint Laurent, que ayudó a salvar el lugar. Los dromedarios esperan el próximo paseo, frascos y cestas llenan de color las tiendas de hierbas y una mujer pasa por la acera. La última foto es en el vestíbulo de la estación de tren, con la luz atravesando el arco de vidrio.

**fr**

> Un hôtel, un jardin, des herboristeries et une gare : Marrakech en dix photos d’Alberto Andrich, toutes du 5 février 2014. La série commence à l’hôtel Les Jardins de l’Agdal, entre les fauteuils en cuir du salon et l’eau bleue de la piscine.

> Viennent ensuite les cactus du jardin que le peintre Jacques Majorelle a commencé en 1923 et le mémorial d’Yves Saint Laurent, qui a aidé à sauver le lieu. Des dromadaires attendent la prochaine promenade, bocaux et paniers remplissent de couleur les herboristeries et une femme passe sur le trottoir. La dernière photo est prise dans le hall de la gare, où la lumière traverse l’arche de verre.

## Abertura anterior (para voltar, copiar em `TEXTO` e rodar `monta.py`)

**pt**

> Alberto Andrich fez estas dez fotos em um só dia, 5 de fevereiro de 2014. A série começa no hotel Les Jardins de l’Agdal.

> Depois vêm os cactos do Jardim Majorelle e o memorial de Yves Saint Laurent. Em seguida aparecem dromedários, potes de vidro, um cesto de pedaços coloridos e uma mulher que passa diante de uma loja de ervas. A última foto é no saguão da estação de trem.

**en**

> Alberto Andrich took these ten photos in a single day, 5 February 2014. The series starts at the hotel Les Jardins de l’Agdal.

> Next come the cacti of the Majorelle Garden and the Yves Saint Laurent memorial. After that come dromedaries, glass jars, a basket of coloured chunks and a woman walking past a herb shop. The last photo is in the hall of the railway station.

**es**

> Alberto Andrich hizo estas diez fotos en un solo día, el 5 de febrero de 2014. La serie empieza en el hotel Les Jardins de l’Agdal.

> Luego vienen los cactus del Jardín Majorelle y el memorial de Yves Saint Laurent. A continuación aparecen dromedarios, frascos de vidrio, una cesta con trozos de colores y una mujer que pasa ante una tienda de hierbas. La última foto es en el vestíbulo de la estación de tren.

**fr**

> Alberto Andrich a pris ces dix photos en une seule journée, le 5 février 2014. La série commence à l’hôtel Les Jardins de l’Agdal.

> Viennent ensuite les cactus du Jardin Majorelle et le mémorial d’Yves Saint Laurent. Puis apparaissent des dromadaires, des bocaux en verre, un panier de morceaux colorés et une femme qui passe devant une herboristerie. La dernière photo est prise dans le hall de la gare.
