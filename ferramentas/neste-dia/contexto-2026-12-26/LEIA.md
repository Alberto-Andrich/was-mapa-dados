# Neste dia com contexto em todo fato (26/12/2026)
Regra do Alberto de 13/12, 18h16. **Nada foi posto em v1/, publicado ou mexido no Webflow.** Tudo está em `para-v1/`, com as mesmas pastas de v1.

## O que muda na tela
Fato com menos de 120 letras (critério nosso) ganha, abaixo da frase, o primeiro parágrafo do texto da Linha do tempo e o link "Ler mais na Linha do tempo" (`/#lt-<id>`, a ficha do fato). Vale na home e na janela do dia do calendário, nas 4 línguas. Os cartões do mês continuam com a frase curta. Sem o arquivo, tudo fica como hoje.

Com o lote `completar-2026-12-26` aplicado são **615** fatos curtos (eram 642): 607 com texto da Linha do tempo e 8 escritos agora, sem link porque não têm ficha.

## Peso
48 arquivos, um por mês e por língua: média 18,8 KB, maior 21,9 KB; compactados, 8,6 e 9,9 KB. A home pede **um**, e outro só se a pessoa virar o mês. O arquivo de 6,8 MB da Linha do tempo não é baixado.

## Arquivos e onde são carregados
| Arquivo | Onde entra | sha384 |
|---|---|---|
| `site/home-registrados-1.0.2.js` | Home (`64deae254b5dc28b31804160`), **script registrado** `homeregistrados`, hoje 1.0.1 | `sha384-Adaxs36kPcLEJV2iDgx9FDGIWZfr6HwmoEeZ1BvwRpIIIzWAUkLAux/9VGaM0iMr` |
| `neste-dia/neste-dia-1.1.8.js` | ninguém troca à mão: o `home-registrados` pede; se falhar, usa a 1.1.7 | `sha384-nXPHws2lbqdzU52R46CaonDjfBPUfss3tE7lgI9a3vYY1TEwhiGhFppwmUsPqLoD` |
| `neste-dia/calendario-1.2.4.js` | `/on-this-day` (`6b0a3068afb3fe157194a78a`), **rodapé da página**, hoje 1.2.3 | `sha384-avADKx4xd8w1RvvTnvEASdo4Vv9sHZASbeUdfm2PbjfCXhv+5JuKnjAY0HkZcZRf` |
| `neste-dia/contexto/MM-<língua>.json` | pedidos pelos dois scripts | |

As versões "hoje" vêm dos registros do repositório, não do site. Conferir antes de trocar.

## Passo a passo
1. Aplicar antes o lote `completar-2026-12-26` (os textos mudam e a chave também).
2. `python3 -B ferramentas/neste-dia/contexto-2026-12-26/gerar.py`: deve dizer 615 fatos e "sem contexto nenhum".
3. `cp -r ferramentas/neste-dia/contexto-2026-12-26/para-v1/. v1/` (só arquivos novos). Commit, push, esperar o Worker responder `v1/neste-dia/contexto/01-pt.json`.
4. Guardar em `backup-webflow/` o rodapé de `/on-this-day` e a lista de scripts da Home.
5. Home: registrar `homeregistrados` 1.0.2 com o sha384 acima e aplicar, mantendo os outros scripts e a ordem.
6. `/on-this-day`: no rodapé, trocar `calendario-1.2.3.js` por `calendario-1.2.4.js` (se a linha tiver `integrity`, trocar junto).
7. Publicar e olhar, claro e escuro, no celular e no computador: a home e `/on-this-day#05-20`, uma vez também em `/fr`.

**Depois disso:** quem mudar o Neste dia ou a Linha do tempo roda `gerar.py` com a saída em v1: `gerar.py v1 v1/neste-dia/contexto`. Se esquecer, o contexto do fato mudado some; nunca aparece trocado.

Desfazer: `homeregistrados` 1.0.1 e `calendario-1.2.3.js`.

## Os 8 textos novos e as fontes (`textos8.py`)
| Fato | Fontes | Data |
|---|---|---|
| Salvador, 29/03/1549 | [IBGE](https://biblioteca.ibge.gov.br/visualizacao/dtb/bahia/salvador.pdf), [Correio](https://www.correio24horas.com.br/salvador-477-anos/por-que-salvador-faz-aniversario-em-29-de-marco-entenda-como-a-data-foi-escolhida-0326), [UNESCO](https://whc.unesco.org/en/list/309) | dia simbólico, escolhido em 1949: dito no texto |
| Gago Coutinho e Sacadura Cabral, 17/06/1922 | [Marinha portuguesa](https://cultura.marinha.pt/en/museumarinha_web/exposicoes_web/exposicoes_online/Pages/centenario-travessia-aerea-atlantico-sul.aspx), [Wikipédia](https://en.wikipedia.org/wiki/First_aerial_crossing_of_the_South_Atlantic) | sem dúvida |
| Lei Spooner, 28/06/1902 | [Encyclopedia.com](https://www.encyclopedia.com/history/encyclopedias-almanacs-transcripts-and-maps/panama-canal-purchase-act-1902), [Departamento de Estado](https://history.state.gov/milestones/1899-1913/panama-canal), [lei](https://www.govinfo.gov/link/statute/32/481) | algumas fontes: 29/06, dito no texto |
| Faisal I, 08/09/1933 | [Museu Nacional Suíço](https://blog.nationalmuseum.ch/en/2025/09/the-day-a-king-died-in-bern/), [Wikipédia](https://en.wikipedia.org/wiki/Faisal_I_of_Iraq) | sem dúvida |
| Lesseps, 19/11/1805 | [Napoleon.org](https://www.napoleon.org/histoire-des-2-empires/biographies/lesseps-ferdinand-de-1805-1894-ingenieur/), [Wikipédia](https://en.wikipedia.org/wiki/Ferdinand_de_Lesseps), [Canal de Suez](https://en.wikipedia.org/wiki/Suez_Canal) | sem dúvida |
| Lesseps, 07/12/1894 | [EBSCO](https://ebsco.com/research-starters/history/ferdinand-de-lesseps), [Wikipédia](https://en.wikipedia.org/wiki/Ferdinand_de_Lesseps); os 22 mil mortos e a pena anulada, só na Wikipédia | sem dúvida |
| Transplante, 03/12/1967 | [artigo médico](https://pmc.ncbi.nlm.nih.gov/articles/PMC4200566/), [governo do Cabo Ocidental](https://westerncape.gov.za/your_gov/70/documents/public_info/C/19638) | sem dúvida |
| Canal do Panamá, 31/12/1999 | [Departamento de Estado](https://history.state.gov/milestones/1977-1980/panama-canal), [Wikipédia](https://en.wikipedia.org/wiki/Panama_Canal) (meio-dia e 5.600 mortos só nela) | sem dúvida |

A frase curta da Lei Spooner diz "comprar da Colômbia os direitos". O dinheiro era para a companhia francesa; com a Colômbia se negociava a faixa de terra. O contexto explica; a frase merece conserto.

## Testado (`teste.py`, Chromium local, tema 1.1.44)
- Home em 390, 768 e 1440 e calendário em 390 e 1440, nas 4 línguas, claro e escuro: sem erro de script nem estouro de largura; contraste mínimo 6,59 (o padrão pede 4,5); link com 44 px de altura.
- Ano inteiro no calendário: 615 fatos curtos, 615 com contexto na tela.
- Virada de mês, falta do arquivo (fica como hoje) e clique na home, que abre a ficha de Colombo na Linha do tempo.
- Telas em `telas/`. **Não testado:** o site real, Safari e Firefox. Li só parte dos 607 parágrafos que vêm da Linha do tempo; eles já estão no ar lá.

## Visto no caminho
O francês chama a Linha do tempo de "Chronologie" no Plantão; usei o mesmo nome no link.
