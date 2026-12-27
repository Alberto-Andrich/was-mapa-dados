# Segunda leitura das filas `respostas-1944-*` (26/12/2026, noite)
Feita por quem não escreveu. Nada foi gravado. Nenhuma correção foi necessária nas filas.

## Veredito e ordem
| Ordem | Fila | Veredito |
|---|---|---|
| 1 | `respostas-1944-reservada` | PODE GRAVAR |
| 2 | `respostas-1944-aconcagua-perfil` | PODE GRAVAR |
| 3 | `respostas-1944-aconcagua-galeria` | PODE GRAVAR |
| 4 | `respostas-1944-aconcagua-guia` | PODE GRAVAR |
| 5 | `respostas-1944-aconcagua-historia` | PODE GRAVAR (o texto está certo; é opcional, o Alberto não citou esta página) |
| 6 | `respostas-1944-credito-socci` | PODE GRAVAR |

Vale para o texto. Antes de cada gravação continua a trava: `gravar.py` em teste, `confere_trava.py` na cópia do teste, e gravar só se ela disser PODE GRAVAR.

## Reservada (Waldemar Niclevicz)
- Procurei a data completa, em memória e sem mostrar, na fila, em `ferramentas/cms/` e nas duas pastas desta tarefa: não está. O mesmo padrão acha a data 4 vezes em cada língua no texto antigo, portanto a busca funciona.
- Depois da troca, as 4 línguas ficam só com o ano nos 4 lugares (caixa, texto, linha do tempo e dados estruturados). As frases ficam corretas e os dados estruturados abrem.
- Nenhum outro campo de texto da cópia tem a data, e nada no corpo deixa deduzir o dia.
- A soma do texto mascarado bate nas 4 línguas. A fila não diz o tamanho do trecho.
- **Continua público fora desta fila:** a data ainda está nos mini-mapas de `v1/mini/` (ver `LEIA.md`). Gravar a fila não resolve isso.
- Esta gravação não se desfaz pela cópia, de propósito.

## Aconcágua
- As 4 páginas dizem que o helicóptero atingiu 7.000 m durante o voo. Onde há espaço, o cume vem ao lado, com 6.961 m. A descrição curta da história não cita o cume, mas diz "atingiu 7.000 metros no voo".
- O "talvez" e o motivo (o piloto Horacio Freschi) estão no perfil, na galeria e na história. O guia não faz essa afirmação, só dá as altitudes.
- Não sobrou "cerca de 7 mil metros" em nenhum texto do CMS que temos em cópia.
- **Altura do cume, fonte oficial aberta em 26/12/2026:** Instituto Geográfico Nacional da Argentina, tabela de máximas alturas, 6961 m, página sem data (https://www.ign.gob.ar/NuestrasActividades/Geografia/DatosArgentina/MaximasAlturas). A notícia do mesmo instituto dá 6.960,8 m, com medições de 2011 e 2012 (https://www.ign.gob.ar/Novedades/NuevaAlturaAconcagua). Outros sites do governo argentino e da província de Mendoza ainda usam 6.962 m. Fica 6.961 m, do órgão que mede.
- Altitude do voo: só o relato do Alberto. Não achei registro independente.
- **Pergunta aberta, não impede gravar:** a Airbus publicou que, em 2019, Freschi nunca tinha estado lá em cima (https://www.airbus.com/en/newsroom/stories/2020-01-aconcagua-paying-tribute-to-the-mountain-gods-in-the-h145). Li só o trecho no resultado da busca. Pode ser sobre o cume em si. Vale perguntar ao Alberto se há foto do painel ou GPS da câmera.

## Crédito no perfil do Socci
A foto do cartão é a `rp-arctic-bay`. No perfil do Beto Pandiani, a legenda da mesma foto já diz "Igor Bely / WAS / Rota Polar". O acréscimo está certo nas 4 línguas.

## Todas
- Mesmo conteúdo em pt, en, es e fr; português do Brasil correto; nenhum travessão longo novo; etiquetas HTML iguais às de antes; nenhum link muda.
- `python3 -B testes.py`: tudo certo. As 6 filas passam na trava, gravam "igual" e, na segunda vez, são recusadas (a reservada aceita, mas o texto não muda).

## Não conferido
- O CMS de hoje: só as cópias do repositório. A trava decide.
- A tela, no claro, no escuro e no celular. No perfil do Alberto, olhar o número em destaque, porque a frase ficou mais longa.
- A fila `respostas-1944-conferir-creditos-livros` não estava no pedido. É só leitura: não gravar.
