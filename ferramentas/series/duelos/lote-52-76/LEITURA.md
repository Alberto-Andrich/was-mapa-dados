# Segunda leitura do lote 52-76 (29/12/2026)
**Veredito: 25 PODE, nenhum SEGURA.** Um pede o olho do Alberto antes: a foto de Taung.

**Como foi conferido:** 45 buscas na web. Li trechos de resultado de busca, não as páginas abertas. Portanto, nem todo fato foi confirmado: o que ficou sem confirmação minha está na última coluna e vem só de quem escreveu. As 4 línguas foram lidas inteiras; ninguém de língua nativa leu.

| Duelo | Veredito | O que corrigi nas 4 línguas | Sem confirmação minha |
|---|---|---|---|
| Airy x Scoresby | PODE | Ele melhorou a agulha da bússola já como pastor, e não antes. Tirei uma fala atribuída a Airy, sem fonte à vista | cordas novas que travavam: só em resumo de imprensa |
| Arago x Dumont d’Urville | PODE | Arago "foi diretor" do Observatório (não necessariamente em 1826) | data em que Arago virou diretor |
| Barcroft x Monge | PODE | A frase das forças reduzidas é do livro de 1925, não do relatório de 1923 | |
| Barrington x Collinson | PODE | Anel de 1912: jornal de março de 1913 diz ave adulta; páginas de hoje, filhote. O texto diz as duas | Mortensen 1899, nome hopi, o que se via no sul da África |
| Cartailhac x Sautuola | PODE | Entrou Harlé, que foi ver em 1881 e também errou. Saiu uma frase feita. 35.600 anos: confirmado | Cubillas, 1868 |
| Cuvier x Anning | PODE | Fontes divergem: dez homens subiram o fóssil pela escada, ou ele não passou e ficou no corredor. O texto diz as duas. Cuvier já estava convencido em abril de 1824 | |
| Douglass x Onesimus | PODE | Nada. Uma fonte dá Jack e Moll como os dois primeiros; a maioria, Jack e o filho | |
| Eddington x Chandrasekhar | PODE | Nada | Paris, 1939 |
| Adubo x Döbereiner | PODE | Foi expulsa com os avós, não "com a família" | indicação ao Nobel em 1997; avanço da soja sobre o Cerrado |
| Geoffroy x Meckel | PODE | Caldwell era escocês | dia 24 de agosto, mil equidnas, relatos desde 1818, Bennett em 1860 |
| Grandidier x Ferrand | PODE | Nada. 1908, Dahl missionário, banjar e ossos: confirmados | |
| Gutenberg x Lehmann | PODE | Núcleo interno é pouco maior que Plutão, não menor. "Primo" virou "parente" | grau de parentesco de quem conta a cena |
| Keith x Dart | PODE (ver foto) | Nada. Águia: confirmada, com fonte nova | |
| Koettlitz x Holst | PODE | Vitamina C: isolada em 1928, provada em 1932 | |
| Lavoisier x Chladni | PODE | Entrou Lichtenberg, que lhe deu a pista | |
| Mangelsdorf x Beadle | PODE | Nada | |
| Millikan x Compton | PODE | "Cinco continentes" virou os 80 mil km da Time. Oito expedições, e ele depois falou em dez. Saiu "uns poucos por segundo", que era pouco | idade do filho, Lattes em Chacaltaya |
| Omori x Imamura | PODE | **Erro de fato:** em 1º de setembro Omori estava em Sydney, não num navio. Nankai teve dois terremotos, 1944 e 1946 | postos pagos do próprio bolso |
| Pettenkofer x Koch | PODE | Nada | tipo sanguíneo, soro oral, visita de abril de 1884 |
| Ptolomeu x Ibn al-Haytham | PODE | Nada | |
| Redfield x Espy | PODE | Nada | Ferrel, 1859; leitura das imagens taínas (o texto já pede cautela) |
| Reiche x Hawkins | PODE | Macaco de 93 m e aranha de 47 m, não "campos de futebol". Tirei "4 em cada 100", que não achei em fonte. Reiche mapeou as figuras a partir de 1946 | |
| Russell x Payne | PODE | Nada | |
| Simpson x Callendar | PODE | Nada | |
| Von Braun x Houbolt | PODE | Seamans não era o número dois. Houbolt já estava fora da NASA e foi convidado a ver o pouso | o agradecimento no centro de controle; Kondratyuk |

Oito duelos ganharam uma fonte nova. O mapa dos 25 foi lido em português e combina com o texto.

## Fotos
47 fichas em `imagens-52-76.json`, todas livres (licença em `../fichas-commons-2026-12-29.json`), olhadas uma a uma. 12 recortes em `recortes/`.
- **Decisão do Alberto: Taung.** A abertura é uma moldagem do crânio, não o osso. Se a regra "sem restos humanos" valer também para réplica, tirar a ficha: a página fica sem foto, porque o único outro retrato é o de Keith.
- Retratos só onde havia os dois lados: Arago, Geoffroy, Pettenkofer, Russell, von Braun.
- **Fora:** bisonte de 1906 (a cópia parece ser de Breuil, morto em 1961: dúvida de direitos fora dos Estados Unidos; entrou María); macaco de Nazca (273 px e direitos da família); esquema do núcleo e capa de 1572 (pequenos demais); ponte de Nihonbashi (406 px); gruta de Guilá Naquitz (o próprio autor não tem certeza do lugar); retratos de um lado só.
- Russell: a única foto livre é de jornal, granulada. Payne "na fila de trás": legenda do Commons que li está cortada antes do nome dela.

## Para integrar
Testado numa cópia em /tmp com a versão 1.2.0: 392 páginas, `OK`, nenhum arquivo faltando. Seis duelos olhados em português, 390 e 1280, claro e escuro: sem rolagem lateral, contraste mínimo 5,19, cabeças inteiras. O mapa não foi carregado no teste; en, es e fr passaram na conferência do programa, não foram olhadas em tela.
1. `textos/*.md` → `../textos/`
2. `mapas-52-76.json` → `../mapas-D1.json` (o nome precisa ter duas letras depois do hífen)
3. linhas de `classe.txt` → no fim de `CLASSE`, em `estrutura/textos.py`
4. `fichas-5.txt` → `estrutura/`, e em `fichas.py` trocar `(1,2,3,4)` por `(1,2,3,4,5)`. Sem isso, o `refaz.sh` apaga estas fichas do `imagens.json`
5. `recortes/*.webp` → `v1/leves-h/`
6. `refaz.sh --ver=1.2.0 --data=...` (se o lote 77-101 entrar junto, uma versão só)
