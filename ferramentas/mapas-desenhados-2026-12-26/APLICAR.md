# Aplicar os mapas da v145 (nada foi publicado; quem aplica é a conversa principal, depois da segunda leitura)
**Estado:** os 5 arquivos já estão em `v1/mini/`. Falta enviar ao GitHub, conferir que o Worker os entrega e trocar as linhas.

| Arquivo novo em `v1/mini/` | Onde entra | No lugar de |
|---|---|---|
| `mini-mapa-v145.js` | Modelo Grandes exploradores, rodapé | `mini-mapa-v144.js` |
| `mini-mapa-aventureiros-v6.js` | Modelo Aventureiros, rodapé | `mini-mapa-aventureiros-v5.js` |
| `mini-mapa-destinos-v89.js` | Modelo Destinos, rodapé | `mini-mapa-destinos-v88.js` |
| `mini-mapa-expedicoes-v1.js` | Modelo Expedições históricas (`6b1914422cd4eee437582df8`), rodapé | as 3 linhas: `wasexphistmapas-1.11.0`, o script que põe o `data-mm` e o `mini-mapa` (v68 na cópia de 21/12) |
| `mini-mapa-reportagens-v7.js` | Script registrado `wasminimapa`, versão nova (206.0.0, se livre), nas 13 reportagens; e a linha do rodapé em Antártica, Cambridge Bay e Costa Rica | reportagens-v6 (e as versões velhas nas outras 12); v68 em Cambridge Bay e Costa Rica |

## SHA-384 (para o `integrity` ou o registro)
| Arquivo | sha384 |
|---|---|
| `mini-mapa-v145.js` | `sha384-SioDm4nFniIRD8gD11zrhWL7gmo+j0YKNbWIfiF953sYu9dVCJHMKOiAIeyKtzXv` |
| `mini-mapa-aventureiros-v6.js` | `sha384-QaJgNa43oJmYq6CQDn9yY/TS2oePRehsFEvK3v7rA5rzGfl+50c+laDzRz8aGV5B` |
| `mini-mapa-destinos-v89.js` | `sha384-4epFPs/JciaBfaWpRoZexEHiiuvM9ojzsPIEjKMksgCPYYRTBWR0OlLFqF8nYlb1` |
| `mini-mapa-expedicoes-v1.js` | `sha384-nyXcMn2LC1z6TamaHL3pCzKGP0rMLxsLpmcRk/Um3/k/awmYcPvbVl/GrAzCCBiu` |
| `mini-mapa-reportagens-v7.js` | `sha384-Xj3Bdxs4J80vgngk5R6sDzYMFuohNca4PPLZrNqdIwDSnjC185FQ2rXdcdnoPeU4` |

Com `integrity`, a linha precisa também de `crossorigin="anonymous"`. Se a linha de hoje não usa `integrity`, não é preciso acrescentar.

## Passos
1. Conferir os nomes: se a linha de hoje não for a da coluna "No lugar de", parar e comparar antes de trocar.
2. Ler o rodapé atual de cada modelo e salvar a cópia. Só trocar o que está na tabela. **No modelo Aventureiros ficam como estão** a linha `<style>.av2-sub{…}` e o `perfil-livros-1.0.7`.
3. **Antes** da linha do mini-mapa, colar o conteúdo de `espera.html` (uma linha). Sem ela o mapa desenhado ainda pisca enquanto o script chega.
4. A linha do mini-mapa ganha `onerror`, para o aviso aparecer se o arquivo não vier:
   `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/mini-mapa-v145.js" defer onerror="window.wasSemMapa&&wasSemMapa()"></script>`
5. Nas reportagens com script registrado não dá para pôr o `onerror`: se o arquivo não vier, com a linha de espera o leitor ficaria com um quadro vazio. Nelas, **não** colar `espera.html`; o desenho pode aparecer por um instante.
6. Publicar no espelho, olhar, e só então no oficial.

## O que sai da página
- O mapa desenhado de todas as páginas dessas famílias. O arquivo continua no código, escondido: nada a apagar no CMS.
- Flávio Leão: o infográfico das 29 etapas (volta se o mapa não abrir). O outro infográfico, "Quatro caminhadas", fica; ele ainda diz "+ 740 km até Lisboa", e o certo é 540.
- Richard Burton: o segundo mapa. Fica solto, depois do mapa único, o parágrafo sobre o Brasil: está certo e pode ficar.
- Jean-Philippe Lauer: o ponto Alexandria. O texto alternativo do desenho escondido ainda cita Alexandria.
- Mapas históricos (Cantino, Champlain, Rondon-Roosevelt e outros) continuam à vista.

## Olhar no espelho (1 ou 2 páginas de cada, claro e escuro, celular e computador)
Flávio Leão, Richard Burton, Odorico, Te Rangi Hīroa, Waldemar Niclevicz, Kon-Tiki, Costa Rica, Antártica, Aconcágua, Cândido Rondon (o mapa de 1914 tem de aparecer).

**O que olhar em cada uma:** um só mapa na página; nenhum desenho, nem por um instante (nas 13 reportagens com script registrado ele ainda pode piscar); ficha e botões legíveis; satélite carregado (no teste local ele não abre). Em Flávio Leão, tocar em "Diamantes": abre a ficha das etapas 11 a 29. No Waldemar, o ponto Foz do Iguaçu mostra só o ano.

## Depois
O lote 3 (`lote-3/JUNTAR.md`) sai destas versões: ensaiado em pasta de teste sobre a v89 e a v145, trocou 32 e 2 mapas sem erro. Se for logo em seguida, dá para ir direto às versões 90 e 146 nos modelos Destinos e Grandes exploradores e poupar uma publicação.

## Desfazer
Voltar o número anterior da tabela, tirar a linha de espera e publicar.
