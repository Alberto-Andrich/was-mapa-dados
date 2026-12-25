# Segunda leitura do lote W75b (24/12/2026)
Feita por quem não escreveu os perfis. Fontes abertas por WebFetch (lidas por trechos, com resumo automático) e buscas. Nenhum livro foi lido inteiro. Correções nas 4 línguas.

## Correções
- **Zakaria Goneim:** por regra do Alberto, só "morreu em 1959", em texto, ficha, linha do tempo e dados estruturados. Nasser era primeiro-ministro em junho de 1954, não presidente. O "Imhotep" do muro vem sem título: pode não ser o arquiteto de Djoser. Somado um achado que faltava: as oito esfinges de Luxor, em 1949 (Nature, 1949, trecho; The Art Newspaper; Al-Fanar Media). Sarcófago de "cerca de" 4.600 anos.
- **Alonso de Hojeda:** o Requerimento tem forma oficial de 1513; em 1509 só pode ter sido um texto do mesmo tipo (Biografías y Vidas diz que ele leu o Requerimento). Pessoas escravizadas: Markham diz 200; Vespúcio, na carta de julho de 1500, diz 232, umas 30 mortas na travessia, as outras vendidas (lido em texto que cita a tradução de Ober). Os 300 homens e 60 vivos são de Pedro Mártir, agora citado no texto. A prisão de Caonabó ficou sem ano. A deportação de Curaçao não foi obra dele, e o texto diz isso. Saiu "belas de contar".
- **Ootah e companheiros:** em 1906 quem foi com Peary ao ponto mais ao norte foram Henson e Ootah; Egingwah e Seegloo estavam no grupo de apoio de Clark (Peary, The North Pole). O texto punha Seegloo no lugar de Henson. Nascimento de Ootah: 1875 a 1890, conforme a fonte. Medalha e convite de Nova York: "consta que" (só Wikipédia em alemão). Somado: o direito de voltar foi negado em 2003 (Suprema Corte da Dinamarca).
- **Duarte Pacheco, preço de pessoas:** o Esmeraldo (Kimble, capítulo 26) diz dez ou doze por um cavalo ruim em outros tempos e seis no dele, e não "seis ou sete".
- **Duarte Pacheco, Cochim:** de 50 mil (Kerr, que resume um cronista português) a 84 mil (Wikipédia). O texto dizia que as crônicas esquecem os soldados de Cochim; elas dizem que muitos fugiram e que chefes locais ficaram. Agora está assim, como versão de um lado só.
- **Irmãos Wright:** a patente saiu em maio de 1906 e eles só voltaram a voar em 1908: esperavam também contratos. Inglês dizia que mandaram fazer o motor; as outras línguas, que construíram. "Debate sobre" Santos-Dumont, e não "com" ele. Balança igual à do Tribunal.
- **Laming-Emperaire:** a missão é de 1971 a 1976; saiu "até morrer". Saíram as causas do acidente: as fontes divergem. Nasceu 16 dias antes da revolução bolchevique.
- **Wally Herbert:** a recusa de Gill está no jornal The Press de 17/9/1968 (que reproduz o The Times): agora "segundo a imprensa da época". A carona foi pelas Américas, desde Montevidéu. Inverno no acampamento, não "na barraca".
- **Odorico:** nenhum erro achado. 117 manuscritos na Wikipédia, cerca de 80 no Museo Galileo: "mais de cem" fica.

## Conferido, sem mudança
Goneim: diploma em 1934, Aswan 1939, inspetor 1946, Saqqara 1951, 31/5 e 26/6/1954, 21 pulseiras, base de 115 m. Wright: 105 voos e 49 minutos em 1904, 39 km em 1905, patentes com resultado misto. Hojeda: 9/4/1494 (Las Casas), 24/8/1499, Turbaco (Pedro Mártir). Ootah: 34 anos, irmão de Egingwah, 16 e 37 dias, 5 trenós e 40 cães, 116 pessoas em 1953, desculpas em 1999. Herbert: 21/2/1968, 5 ou 6/4/1969, 26 a 29/5, 476 dias, 40 cães, 7 entregas aéreas. Laming: CNRS 1946, Patagônia 1951, crânio em 1975. Pacheco: Príncipe 1488, Tordesilhas, Mina 1519, prisão 1522, impressão 1892. Odorico: 1318 a 1330, 1755, 1513, exame do corpo em 2002.

## Dúvidas que restam
- Fonte única: pais diplomatas de Laming (Wikipédia em inglês); medalha de Ootah (Wikipédia em alemão); morte de 30 pessoas na travessia de 1499 (Vespúcio); recusa de Gill (The Press); o motivo da busca de Lauer pelo vaso (Wikipédia e Heritage Key, talvez da mesma origem).
- Não reconferidos: Samuel Wilson sobre Caonabó; Imiina, em 1967; a promessa de casamento de Ooqueah além do livro de Peary; 20 mil batismos de Odorico; "A experiência é mãe das coisas" (só Wikiquote); uso atual das medidas de Koerner.
- Não abertos: livros de Goneim, tese de Laming, obituário de Lavallée, Castanheda no original.
- **Fotos: as 7 que faltam baixar ninguém viu inteiras.** Os `alt` são pela descrição. Página montada em claro e escuro: não vista.

## Sequência: Mariette primeiro, depois W75b
O lote W75 já está na base (`base-2026-12-24-w75.json`, 283 perfis, pasta `cat-2`). O lote Mariette não mexe nas categorias. Por isso o `ids` do W75b junta tudo: W75 + Mariette + W75b = `base-2026-12-24-w75b.json` (292 perfis) e a pasta nova `cat-3`.
1. Mariette: os 4 mapas dele estão só em `lote-mariette/mapas`, e a fila aponta para `v1/exploradores/mapas`. Copiar antes: `cp ferramentas/exploradores/lote-mariette/mapas/*.svg v1/exploradores/mapas/`.
2. Mariette: criar o item, gravar `lote-mariette/ids.json` (`{"auguste-mariette": {"id": "..."}}`), rodar o `ids` dele e a fila.
3. W75b: baixar as 7 fotos, olhar uma por uma, rodar `montar.py` sem `--rascunho`.
4. W75b: criar os 8 itens, gravar `lote-w75b/ids.json`, rodar `montar.py ids`. Sem o `ids.json` da Mariette o programa para e não grava nada.
5. As páginas de categoria leem `cat-2`: para `cat-3` são precisas versões novas de `categorias-exploradores` e `catgaleria`.

Testado numa cópia, com ids falsos: 283 perfis antigos iguais, 9 novos, sem repetição; sem o `ids.json` da Mariette, para. Data: 24/12/2026, das 12:17 às 12:24, depois da Mariette (12:16).
