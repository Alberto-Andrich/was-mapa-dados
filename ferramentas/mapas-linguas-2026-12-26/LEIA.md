# Mapas dos guias em inglês, espanhol e francês com texto em português (26/12/2026)

Nada publicado. Nada mudou em `v1/` nem em `worker/`.

## Causa
São três, separadas:
1. **O que se viu em Komodo (es)**: é o mapa estático antigo, um `.svg` com as letras em português dentro do desenho. O mesmo arquivo serve às 4 línguas. Ele aparece antes de o mapa abrir e quando o aparelho não abre o mapa (o navegador da nuvem não abre). O texto do mapa interativo de Komodo em espanhol já está certo. O `.svg` não está no repositório e não foi aberto: isto é dedução pelo código e pelos textos vistos. São **123 guias** com `.svg` igual nas 4 línguas.
2. **Nomes gravados só em português** no `data-mm` do guia ou na tabela `CFG` do script. O francês sofre mais: 24 guias têm texto em português só em fr. Komodo é um deles (5 nomes).
3. **Camadas**: "Cavernas" nunca teve francês (`mapa-cavernas-v4.json` só traz en e es); e o continente na ficha dos Destaques WAS ("América do Sul") não tem tradução em nenhuma língua. Os Destaques são a camada de 400 guias.

As categorias ("Mergulho", "Trekkings"...) já estavam traduzidas nas 4 línguas.

## Números (503 guias, pela cópia mais nova de cada corpo no repositório)
| | en | es | fr |
|---|---|---|---|
| Guias com nome, rota, rótulo ou legenda em português | 132 | 127 | 157 |
| Textos traduzíveis diferentes | 608 | 484 | 687 |

- Em pelo menos uma língua: 168 guias pelos nomes; 200 somando o `.svg`. Fora da conta: as camadas do item 3.
- `tabela.csv`: um guia por linha, com a contagem em cada língua e exemplos.
- `citadelle-laferriere` não tem cópia em en, es e fr no repositório: não contado.
- `nomes-proprios.json`: 221 nomes com cara de português ou espanhol que ficam como estão (São Paulo, Praia do Forte, Baía do Sancho, Morro do Pai Inácio...). São escolha minha, vale uma olhada.

## Conserto
- `v1/mini/mini-mapa-destinos-v87.js` = v86 + dicionário único de 915 textos, usado só na hora de desenhar. Em português nada muda. Em en, es e fr o `.svg` não aparece mais: no lugar, o quadro liso e, se o mapa não abrir, a caixa com aviso e botão, como já é nos guias com foto. **Perda:** nesses 123 guias, quem não consegue abrir o mapa em en, es ou fr deixa de ver o desenho em português e a legenda dele.
- Peso: +25 KB comprimidos (868 para 893 KB).
- `v1/site/conhecendo-alts-1.1.0.js` = 1.0.0 + as 3 fotos da Educação.

## Onde trocar
| Onde | De | Para | sha384 |
|---|---|---|---|
| Rodapé do modelo Destinos, `6b0837c91c01a8c7356ac753` | `mini-mapa-destinos-v86.js` | `mini-mapa-destinos-v87.js` | `sha384-3TfJS9vFpOh51W6qUR+t+isR2vEJaA5JzLh8leEYEXbsI1/0OR6+XSj7V4cDMGF2` |
| Rodapé de `/about/meet-the-was` | `conhecendo-alts-1.0.0.js` | `conhecendo-alts-1.1.0.js` | `sha384-xjbUl/Qc7JeyqZ4xnLaHCuVOtAJnSACuuWuuVi8qwbw9XIjHdT5tmausWxWTN/5X` |

Copiar os dois arquivos para `v1/mini/` e `v1/site/`, esperar o Worker responder 200 e só então trocar as linhas. Antes, ver se a linha ainda está na v86: se já houver outra versão, mudar a base em `gerar_v87.py` e gerar de novo.

**Desfazer:** voltar as linhas para `mini-mapa-destinos-v86.js` (`sha384-GCj/1G2dvoIm2QInQsoyBSLOM/Y81DZOKvFjpn6KlJKbue7HMZyzQ6sgYWfWVm8X`, copiado do dossiê) e `conhecendo-alts-1.0.0.js`.

## Camadas (arquivos novos, feitos por `gerar_camadas.py`)
Não têm integrity no site (são lidos por fetch); o sha384 é só para conferir a cópia. Os scripts publicados não se editam: é preciso versão nova do script com o endereço trocado.
| Arquivo novo | O que muda | Onde trocar o endereço | sha384 |
|---|---|---|---|
| `v1/mapa-aventura/mapa-cavernas-v5.json` | = v4 + francês | `mapa-aventura-v104.js`, linha `cv:` de `URLS` (versão nova v105); depois, sem pressa, `mini-mapa-reportagens-v5.js` e `mini-mapa-v142.js` | `sha384-fg9ceSqXlZJw+zcEUgqknf+7u9CNY/GRmIeEtafKbBY8QM5N1ZBSeSjeo+LrKZIm` |
| `v1/i18n/dados-v5-en.json` | = v4 + 9 continentes e regiões | `mini-mapa-reportagens-v5.js` e `mini-mapa-v142.js`, linha `DICD` (`dados-v4-` por `dados-v5-`) | `sha384-qZ/YmxP1hpKB2w35ypWDvg93xRjtn8luhCeAre3bLjYqAOmBXY1ezL+w5Pab1S4l` |
| `v1/i18n/dados-v5-es.json` | idem | idem | `sha384-0X5qEkRjljADvfoNjyvWTlPm9LV2FDMkeAdBVv+dh9I/ln6rjpcU8v5P13XCUm3I` |
| `v1/i18n/dados-v5-fr.json` | idem | idem | `sha384-kX/mhfxsc6KopEMOEGr1eS9dcby/n2YpQZAS/13YH3CHfwnLB1R5IM58roirF2Fl` |

O continente dos Destaques sai em português só nos mini-mapas. No Mapa da aventura a v104 já o traduz na tela (dicionário `D`). A v87 dos guias resolve as duas coisas sozinha e não depende destes arquivos.

## Fotos da Educação
Nenhum script do repositório escreve "Leave No Trace" nas 3 divs. Deve ser atributo posto à mão no Webflow (não conferido). A 1.1.0 troca o texto pelo número do arquivo de fundo. Os nomes vêm da legenda da própria página e do nome do arquivo, não do rosto.
| Arquivo | pt |
|---|---|
| 64e3b4eca | Alunos de uniforme vermelho e verde assistem a uma palestra numa sala de aula em Katmandu; três adultos estão sentados perto de um projetor |
| 64e3bb101 | Sunil C. Sharma, da WAS Nepal, dá uma palestra diante de uma tela com o emblema da WAS sobre montanhas |
| 64e3b9055 | Jiajian Koh, da WAS Singapura, de boné e casaco pretos, aponta para a tela enquanto fala a estudantes sentados |

En, es e fr estão no arquivo.

## Conferido (Chromium local, sem abrir o site)
- 16 guias x 4 línguas x computador e celular = 128 aberturas, cada uma em claro e escuro: nenhum erro, nenhum texto do dicionário sobrou em português, sem barra horizontal, e o português saiu idêntico ao da v86. Depois disso mudaram só 2 traduções (lago Vitória e rio Iguaçu); Iguaçu e Serengeti foram refeitos, 16 de 16.
- Sem WebGL, com um `.svg` de mentira: a v86 mostra o português em es, en e fr; a v87 mostra a caixa.
- Legenda com o tema real (tema-1.1.38): olhada em Iguaçu, fr, legível nos dois temas.
- As 3 descrições: conferidas numa página de teste, não na página verdadeira.

## Não conferido
- O site no ar, os azulejos de satélite e os `.svg` verdadeiros.
- Segunda leitura das traduções feita em 26/12/2026: `SEGUNDA-LEITURA.md`. Falta segunda leitura só dos 215 textos franceses novos de `cavernas-fr-resto.txt`.

## Achados fora da tarefa
- **Mapa que não deve abrir em 3 guias, nas 4 línguas**: apóstrofo reto quebra o `data-mm` em `mayotte` (N'Gouja), `saint-helena-island` (Diana's Peak) e `giants-causeway` (Giant's Causeway). É assim na última cópia do repositório. Conserto: trocar ' por ’ no CMS, como em `backup-webflow/minimapa-apostrofo-2026-12-19/`.
- **Mapa da aventura em francês**: a mesma camada Cavernas sai em português (322 textos). Pronto: `v1/mapa-aventura/mapa-cavernas-v5.json` (ver "Camadas" abaixo).
- A legenda de Iguaçu e do Serengeti repete itens também em português. Já era assim.

## Refazer
`extrai.py`, `levanta.py`, `gera_dic.py`, `tabela.py`, `gerar_v87.py`, nessa ordem. Depois `gerar_camadas.py`. Traduções à mão em `termos.txt` (pt|en|es|fr; `=` igual ao português; `guia#texto` vale só naquele guia). Testes em `teste/` (pedem o MapLibre 5.24 em `/tmp/ml/package`).
