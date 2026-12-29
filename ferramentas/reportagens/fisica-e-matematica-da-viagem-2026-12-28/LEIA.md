# "Física e matemática da viagem": como publicar (28/12/2026)
Nada foi publicado, gravado no Webflow nem enviado ao GitHub. Endereço proposto: `/world/physics-and-mathematics-of-travel`, igual nas 4 línguas.
**Falta a leitura de alguém de física ou matemática.** O aviso já está no pé de cada língua.

## Arquivos
| Arquivo | O que é |
|---|---|
| `TEXTO-{PT,EN,ES,FR}.md` | o texto. `[palavras](#id)` aponta para `fontes.json` |
| `fontes.json` | as 71 fontes; o campo `lida` diz se a página foi aberta ou se só se leu o trecho da busca |
| `FOTOS.txt` | as 9 fotos: arquivo exato no Commons, crédito, licença, chave |
| `publicar/` | corpo das 4 línguas, css, js, foto de compartilhamento |
| `montagem/contas.py` | **todas as contas do texto e dos desenhos.** Rodar para conferir |
| `montagem/montar.py` | gera `publicar/`. `rotulos.py`: SEO, legendas, mapa, cartões, data. `info.py`: os 3 infográficos |
| `montagem/criar-pagina.json` | título, SEO, head, footer e línguas da página |
| `montagem/olha.py` | página simulada, com o tema de verdade |

## 1. Fotos (antes de tudo)
Só `katherine` ainda não existe na versão leve. `eratostenes` e `trieste` têm a de 1600 e não a de 800; funcionam assim, mas a fila gera a que falta.
```
cat ferramentas/reportagens/fisica-e-matematica-da-viagem-2026-12-28/montagem/lista-leves.txt >> ferramentas/fotos-leves/commons-capas-2.txt
```
Subir e esperar o "Fotos leves" gerar `-1600` e `-800`. Foto que faltar no ar some sozinha, com a legenda.

## 2. Montar de novo e copiar
Mudar `DATA` e `DIA` em `rotulos.py` para o dia da publicação.
```
python3 -B ferramentas/reportagens/fisica-e-matematica-da-viagem-2026-12-28/montagem/montar.py
mkdir -p v1/reportagens/fisica-da-viagem && cp ferramentas/reportagens/fisica-e-matematica-da-viagem-2026-12-28/publicar/* v1/reportagens/fisica-da-viagem/
```
Tem de dizer OK nas 4 línguas. Subir e esperar o Worker. **Depois de subir, não reescrever:** mudar `VER` em `montar.py` e `olha.py`.

## 3. Página no Webflow
Copiar a de "Onde é o fim do mundo?" (`6b315ecd7763a844f1d0e099`), em rascunho, e usar `montagem/criar-pagina.json`: `criar`, `h1` (conferir o id do elemento na cópia), `head`, `footer` e `linguas`. O head e o footer da cópia têm de ser **trocados**, não somados. Não registrar mapa nem assinatura: já vêm no corpo.

## 4. Corpo no código da página (busca)
Em `worker/corpos.js`, dentro de `CORPOS`:
```
'/world/physics-and-mathematics-of-travel': ['was-fisica-da-viagem', '/v1/reportagens/fisica-da-viagem/corpo-1.1.0-']
```

## 5. Depois do ar
Menu "Conhecimento": trocar o "em breve" pelo endereço. "Índice da busca" com o endereço novo; data em `ferramentas/rss/datas.json`.

## Desfazer
Página em rascunho e tirar a linha de `CORPOS`. Os arquivos podem ficar.

## Para o leitor da área olhar primeiro
1. **Pressão no fundo das Marianas.** A nossa conta (fórmula da Unesco de 1983, invertida) dá 1.112 atmosferas a 10.916 m. A cifra mais repetida na internet é 1.086 bar, ou 1.071 atmosferas. O desenho mostra "1.100" e a nota explica a diferença. É o número que mais precisa de confirmação.
2. **Sustentação e vela.** O texto explica as duas pelo desvio do ar (Newton) e não entra em Bernoulli. Ver se a simplificação é honesta, no texto e no desenho do barco.
3. **Calor da reentrada:** "sobretudo ar espremido, menos atrito". A fonte aberta é de divulgação (ScienceABC); o artigo de Allen, de 1964, está na lista e não foi lido.
4. **Everest, os dois pés a mais.** As seis alturas vêm do Himalayan Journal, lidas em resumo automático de um texto digitalizado com falhas. A média (29.002,3) é conta nossa e contraria a história conhecida. Conferir a tabela no original antes de publicar.
5. **"A mais de 160 quilômetros"** e os 2 mil metros escondidos pela curvatura: conta sem refração. Uma fonte diz mais de 100 milhas; a outra tem o número ilegível.
6. **Al-Biruni:** "menos de 1%" é o valor atribuído, com a ressalva. A conta de 6% por minuto de arco usa um morro de 321,5 m (GeoGebra).
7. **H4 na Jamaica:** os 5 segundos já descontam o atraso diário declarado. As fontes divergem sobre Barbados; por isso o texto não dá o número.
8. **Pedro Nunes:** em 1537 ele achava que a curva chegava ao polo e em 1566 corrigiu. O texto diz só "em direção ao polo".
9. **Tupinambás e a maré:** a leitura é de Germano Afonso sobre Claude d'Abbeville, por uma página do Cimi. O original de 1614 não foi aberto.
10. **Sensação de 34 graus negativos:** conta nossa com a fórmula de 2001. O experimento de Siple e Passel é datado de 1940 pelo diário de Passel.
11. **"Primeira mulher":** Kamalu ("de que se tem notícia", National Geographic), Sullivan e Jeannette Piccard (Guinness). **"Primeiros na estratosfera"**, Piccard e Kipfer: FAI.
12. **Gauss e a Antiguidade:** um artigo de 2025 lembra que geômetras antigos já sabiam que a esfera não se aplaina sem deformar. A página sobre Gauss é da Wikipédia: trocar por fonte melhor.

## Fontes que não foram abertas
Das 71, 33 foram abertas, e lidas em resumo automático, não no original inteiro.
**As outras 38 foram lidas só no trecho que a busca mostrou:** APS News, Eratosthenes Measures the Earth (2006); Newlyn Walkup, Eratosthenes and the Mystery of the Stades (MAA, 2005); Christián Carman e James Evans, The Two Earths of Eratosthenes; GeoGebra, Biruni’s measurement near Nandana Fort; Wikipedia, João Faras; Naval Historical Society of Australia, Longitude and Chronometers of the 18th Century; Open Plaques, Mary Edwards, Ludlow; World History Encyclopedia, John Harrison e o H4; PBS, Wayfinders: Hokule’a; On the Marinus-Ptolemy and Delisle-Euler conical maps (arXiv, 2025); Wikipedia, Theorema Egregium; Encyclopedia EBSCO, Mercator Publishes His World Map; União Europeia, Data visualisation guide: map projections; W. G. L. Randles, Pedro Nunes’ Discovery of the Loxodromic Curve (1997); The Wire Science, Radhanath Sikdar e o pico XV; National Geographic, How do you measure Everest? (2020); Bryon Anderson, The physics of sailing (Physics Today, 2008); Encyclopedia.com, Jangada; Wikipedia, Jangada; Flávia Lima e Ildeu Moreira, Tradições astronômicas tupinambás; Douglas Paschoaleti, modelagem da Baía de São Marcos (USP, 2023); Universidade McGill, Archimedes’ principle; Museu da Marinha dos EUA, Trieste: A Balancing Act; Earth Magazine, Humans reach the deepest point on Earth; WorldAtlas, The Deepest Point in the Ocean; Guinness World Records, First woman to reach the Challenger Deep; The Weather Channel, Old wind chill, new wind chill; National Park Service, Caribou Skin Clothing; FAI, 90 anos do voo de Auguste Piccard (2021); Encyclopædia Universalis, Histoire de l’aviation; FAI, 12 November 1906: The first flight by Santos-Dumont; Space Daily, a queda contínua da Estação Espacial, com dados da NASA; H. Julian Allen, The Aerodynamic Heating of Atmosphere Entry Vehicles (NASA, 1964); National Park Service, Places of Hidden Figures; Neil Ashby, Relativity in the Global Positioning System (2003); NASA Earth Observatory, New View of the Deepest Trench; Universidade de Potsdam, Tupaia’s Map (Eckstein e Schwarz); Knowable Magazine, Reading a Pacific navigator’s mysterious map (2021).
Três são da Wikipédia (`faras`, `gauss`, `bolina`): trocar quando houver melhor. `iss` e `issinfo` repetem números da NASA; o ideal é apontar para a NASA. Sem fonte própria, só com ligação para o portal: o eclipse de Sobral, a forma da Terra e o voo de Gagarin (inclusive o salto de paraquedas, na legenda). Os nomes Chomolungma e Sagarmatha vêm das páginas sobre o Everest.

## Fotos: escolhas
Licença, autor e tamanho de cada arquivo lidos na API do Commons em 28/12/2026. A pintura de Strozzi é imaginação de 1635, e a legenda diz isso. No Commons, a foto de Katherine Johnson traz como autor quem a restaurou; a foto é da NASA. O barco da capa aparece escuro atrás do título; as velas ficam à vista.

## Conferido
4 línguas, 390 e 1280 px, claro e escuro, com o `tema-1.1.46.js`: sem rolagem lateral, sem texto sobre texto nos infográficos, contraste mínimo de 5,93 no texto em HTML, um H1. Vistos com os olhos: página inteira em português (1280 escuro e metade do 390 claro), infográficos em português e francês, mapa em português, 1280 px, claro e escuro. Ligações internas conferidas em `v1/busca/indice.json`; são as mesmas nas 4 línguas. As contas foram rodadas em `contas.py`.
**Não conferido:** a página real no Webflow; o relevo de satélite do mapa (sem rede aqui); a foto de Katherine Johnson, que nos testes é um quadro cinza; leitor de tela; leitura por falante nativo.

## Versão 1.1.0 (29/12/2026): a regra de ouro
Entrou o bloco "Quem esteve lá" e "Lugares desta história" antes de "Leia também", uma linha dele no índice, links nos primeiros nomes do texto e fontes novas (agora são 73, as do bloco com `cap` 10). Dados em `montagem/ouro_dados.py`; guia em `../REGRA-DE-OURO.md`; pessoas sem página em `../PESSOAS-SEM-PAGINA.md`.
`publicar/` traz os arquivos 1.1.0 e os retratos (`retrato-*-1.1.0.webp`), ao lado dos 1.0.0. **Ao publicar:** copiar os 1.1.0 para `v1/`, trocar para `corpo-1.1.0-` em `worker/corpos.js` e usar o `head` e o `footer` novos de `montagem/criar-pagina.json`.
As fontes novas foram lidas no trecho que a busca mostra, não na página inteira.
