# Segunda leitura das fichas de vulcões v4 e cumes v3, e mini-mapa v137 (24/12/2026)

Leitor que não escreveu as fichas. Nada publicado, nada ligado. Os textos valem como estão no gerador `ferramentas/mapa/vulcoes_v4.py`; onde diferem de `VULCOES-V4.md`, vale o gerador. As trocas no JS do mapa continuam as de lá.
"aberta" = li a página pela ferramenta de leitura (muitas vezes cópia guardada). "busca" = só vi o trecho do resultado.

## A. O que mudou
| Ficha | Problema | Agora | Fonte |
|---|---|---|---|
| **Ijen** | dizia que a descida à cratera "pode estar proibida: só vá se os guardas liberarem" | é proibida, mesmo no nível normal; "O que se vê" fala do fogo azul visto da borda | posto de observação com regra do PVMBG, 27/07/2026: https://www.merdeka.com/peristiwa/read/8256029/jangan-terkecoh-status-normal-kawah-ijen-masih-simpan-ancaman (aberta); 24/02/2026, beritajatim (busca) |
| **Villarrica** | não dizia que o vulcão entrou em alerta em 2026 | alerta amarelo em setembro, nível 1 de 5 em dezembro, cume sem confirmação oficial de abertura | SENAPRED até 20/10 e La Tercera (busca); nível 1 em dezembro: volcano-guide.com, não oficial (busca). Página da CONAF (aberta) não diz se o cume abriu |
| **Aso** | regra certa, mas sem dizer que está fechado agora | nível 2 em 18/12/2026, borda fechada; só abre no nível 1, e nem sempre | JMA (aberta). "Nem sempre": acesso restrito desde acidente de 20/01/2026 (busca) |
| **Rinjani** | sem a data | fechado de 1º/1 a 31/3/2027 | chefe do parque, Antara, 24/12/2026 (aberta) |
| **Ol Doinyo Lengai** | "é proibido descer à cratera": não achei quem proíbe | "não desça à cratera" (conselho) | nenhuma regra oficial achada |
| **Cho Oyu** | atribuía ao Reino Unido a exigência de guia licenciado; o Reino Unido diz guia ou carregador local | só os Estados Unidos citados | EUA, 04/09/2026, e Reino Unido (abertas) |
| **Yasur, Acatenango, Fimmvörðuháls** | "não vá" escrito em "Como fazer" | viraram aviso (campo `al`), na caixa vermelha; no mini-mapa, antes, não apareceria nada | as mesmas, reabertas |

### Avisos novos em cumes
O mapa trata todo `al` igual: some "Como fazer" e os meses. Por isso o texto já diz o essencial de como ir.
- **K2, Broad Peak, Gasherbrum I e II, Nanga Parbat:** estrada do Caracórum entre Mansehra e Chilas. Reino Unido, atualizado em 23/12 e válido em 24/12/2026 (aberta); Canadá, 19/10/2026 (aberta); Estados Unidos, nível 3, 16/06/2026 (aberta). Voos e licença: Reino Unido, regional-risks (aberta). Licença para caminhar no Baltoro: cknp.org (busca). A montanha em si não está fechada, e o texto não diz que está.
- **Shishapangma:** ExplorersWeb (aberta; imprensa, não há página oficial); regra do Tibete: Reino Unido (aberta).
- **Pico de Orizaba:** caminho de Nuevo Jacal fechado pela Proteção Civil de Calcahualco, 13/11/2026: Deep Arrival (aberta; imprensa que cita La Silla Rota e Hora Cero). Não achei o ato oficial, a reabertura nem a situação do lado de Puebla: a ficha manda confirmar.

### Conferidas e mantidas
Reabri a fonte e a regra bate: Etna (Ordem 135), Stromboli (Ordem 16; não achei outra mais nova), Teide, Hekla (2021), Puy de Dôme, Piton de la Fournaise (cópia do comunicado, não o site da prefeitura), Mount St. Helens, Crater Lake (trilha; barcos por busca), Paricutín, Iztaccíhuatl (reserva; 12 km por busca, dezembro de 2026), Licancabur, Pichincha, Pico da Neblina.
Só por busca hoje: Bromo (nível II, 1 km, 06/11/2026), Krakatoa (nível II, 2 km, 28/11/2026), Agung, Pinatubo, Masaya, Osorno, Sierra Negra. Cerro Negro: a página geral da Nicarágua abriu, a de segurança não foi reaberta.
As 4 línguas: li as frases e comparei os números por programa. Dizem o mesmo.

### Não conferido
- MAGMA (Indonésia), CENAPRED, INETER, SERNAGEOMIN e SENAPRED não foram lidos na fonte. Nível de alerta do Agung em dezembro: não achado.
- Fase do Etna hoje: não achada. A temporada do Fimmvörðuháls (meados de setembro a junho fora) só aparece em site não oficial.
- Fuego proibido: CONRED, 09/08/2026, e Estados Unidos (este aberto); boletim 407 não aberto.

## FALHA QUE FICA: o cartão do guia no Mapa da aventura não tem aviso
No v99, buscar K2, Yasur ou Orizaba abre primeiro o cartão do **guia**, que vem de `guias-1-<língua>.json` e não mostra aviso. O do Yasur convida: "borda da cratera ao anoitecer". O aviso só aparece na ficha do vulcão ou cume, um clique depois.
Guias ligados a ficha com aviso e sem aviso próprio (campo `a`): `mount-yasur`, `fimmvorduhals-eyjafjallajokull`, `k2`, `cho-oyu`, `nanga-parbat`, `gasherbrum-i`, `broad-peak`, `pico-de-orizaba`, `pico-da-neblina-national-park`.
O texto dos cartões do Pico da Neblina e do Fimmvörðuháls já cita o aviso, sem a caixa. Outros cartões também convidam: Hekla ("subida de verão até o topo") e Villarrica ("subida com crampons até uma cratera com lava").
Conserto: `guias-2-*.json` com o aviso (4 arquivos), ou, sem arquivo de dados novo, na próxima versão do JS, o cartão do guia herdar o `al` da ficha ligada.

## B. Mini-mapa
`v1/mini/mini-mapa-v137.js` = v136 + `ferramentas/mini/gerar_v137.py`. Mudou só:
1. Vulcões v4, cumes v3 e as outras seis camadas que já tinham versão com aviso (destaques v2, mergulho e trekking v2, camadas2 v2, fauna e atividades v2, naufrágios v2, cavernas v4). Mesmos pontos e nomes. Sem a reserva no Webflow, que é a cópia antiga sem aviso.
2. Traduções `dados-v2-*`, com a antiga de reserva.
3. Caixa de aviso na ficha, nas 4 línguas, com fontes e data. Ficha com aviso não mostra "Melhores meses".

### Trocas de rodapé (lista exata)
Base dos endereços: `https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/`. **Antes de qualquer troca, os JSON novos têm de estar no ar** (`mapa-vulcoes-v4`, `mapa-cumes-v3`, `dados-v2-{en,es,fr}`); sem eles o mini-mapa não abre.
| # | Lugar | Tirar | Pôr |
|---|---|---|---|
| 1 | Rodapé do modelo **Destinos**, página `6b0837c91c01a8c7356ac753` | `mini-mapa-destinos-v81.js` | `mini-mapa-destinos-v82.js` |
| 2 | Rodapé do modelo **Grandes exploradores**, página `6b0837c0a87db1ef502abea0` | `mini-mapa-v136.js` | `mini-mapa-v138.js` |
| 3 | Registro `wasminimapa` 201.0.0, nas 13 páginas de reportagem | `mini-mapa-reportagens-v1.js` | `mini-mapa-reportagens-v2.js`, registro novo (ex.: 202.0.0), hash `sha384-NcG7IEs4+OBOwM3Q2zroAn+WrvriOgosgKy/OYXp7dRnYMWSAHqFLzoWkl4OiIWb` |
| 4 | Rodapé da página da reportagem **Antártica**, `6b08b0ee1969eb7b674378a0` | `mini-mapa-reportagens-v1.js` | `mini-mapa-reportagens-v2.js` (se a linha tiver `integrity`, o hash acima) |

**Burocracia: não trocar.** O burocracia-1.0.23 monta o mapa com `so:1` e sem pontos: nenhuma ficha de lugar aparece, então o v133 serve.
A lista vem dos registros do repositório, não do Webflow: reler cada rodapé antes. Desfazer: voltar ao arquivo da coluna "Tirar".
O v137 não entra em nenhuma página; é a base do v138.

### Arquivos desta segunda parte
- **destinos-v82** (`gerar_v137.py destinos`): o mesmo do v137 e, na ficha de vulcão com regra e sem aviso, a caixa "Regras e riscos" com o texto inteiro. O dado é o campo novo `rg` em 24 fichas de `mapa-vulcoes-v4.json`, posto por `vulcoes_v4.py`; o mapa grande não lê esse campo. Os meses ficam, porque o lugar não está fechado. Usei `rg` e não `al` porque `al` apagaria "Como fazer" e os meses no mapa grande.
- **reportagens-v2** (`gerar_v137.py reportagens`): a v1 mostrava, sem aviso, Canaima e Virunga nas reportagens com a camada Destaques; a de Virunga convidava a dormir na borda do Nyiragongo.
- **v138** (de outro assistente): fora as configs das páginas, o código é idêntico ao do v137, com os mesmos JSON e traduções. Não tem a caixa "Regras e riscos"; nenhum perfil usa a camada de vulcões.

### Teste
Playwright local, com ladrilhos lisos no lugar do satélite e página de teste no lugar da do Webflow: 4 línguas, claro e escuro, 1280 e 390 px. Gasherbrum I, Broad Peak, Nanga Parbat, Fimmvörðuháls, K2, Yasur, Cho Oyu, Nyiragongo, Acatenango, Shishapangma, Orizaba, Bwindi e Jeita: aviso certo, sem meses, sem erro de JS, sem rolagem lateral. Contraste mínimo 7,3. Imagens olhadas: 5. Nem toda ficha foi vista em toda combinação.
Mapa da aventura v99: ficha de Acatenango e de Shishapangma com o aviso em português claro (computador) e francês escuro (celular).

Segunda parte, mesmo método: destinos-v82 com K2, Etna, Yasur, Bromo, Ijen e Stromboli (4 línguas, 390 e 1280 px, claro e escuro alternados) e Acatenango pela API (não tem página própria); reportagens-v2 em Pantanal, com Virunga e Canaima, nas 4 línguas; v138 em 4 perfis, em português e francês. Sem erro de JS. O v138 não foi testado em inglês nem espanhol.

### Limites
- Nas páginas de explorador em francês, a camada inteira aparece no mapa (nas outras línguas, só os lugares citados): a regra do código esquece o `/fr/`. Já era assim no v136.
- No computador, a foto ocupa a ficha e o aviso pede rolagem.
- `WASmini.destroi()` deixa a ficha antiga na página; já era assim no v136.
