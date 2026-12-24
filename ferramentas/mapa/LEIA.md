# Mapa da aventura: guias de destino no mapa (v94, 24/12/2026)

Pedido do Alberto (24/12/2026): o mapa reflete o portal todo, se atualiza sozinho, e o clique num lugar abre o card dele. Esta é a ETAPA 1 (guias). **Nada foi aplicado nem publicado.**

## Como funciona
| Peça | O que faz |
|---|---|
| `ferramentas/mapa/gerar_guias.py` | Lê os guias publicados nas 4 línguas (API do CMS, 22 chamadas, nenhuma página aberta) e grava `v1/mapa-aventura/guias/guias-1-{pt,en,es,fr}.json` (cerca de 96 KB cada, comprimido) |
| `.github/workflows/mapa-guias.yml` | Roda todo dia às 5h50 de Brasília, depois de cada “Guias: totais” e à mão. Só grava se mudou |
| `v1/mapa-aventura/mapa-aventura-v94.js` | Cópia do v93 com a camada “Guias de destino”, o card, o filtro por categoria, os grupos e os avisos. O CSS continua o v11 |
| `ferramentas/mapa/aviso_fichas.py` | Gerou as versões novas dos JSONs feitos à mão, com o aviso oficial em 20 fichas |
| `ferramentas/mapa/guias-log.txt` | Resultado da última rodada: guias fora do mapa, pontos a conferir e todas as ligações ficha → guia |
| `ferramentas/mapa/paises-50m.json.gz` | Contorno dos países (Natural Earth 1:50m, domínio público). O `v1/mapa-base-natural-earth.json` tem terra e fronteiras, mas não diz qual país é qual |

- **Coordenada:** a que o próprio guia traz nos dados para o Google (`geo`); na falta, a do mini mapa (`data-mm`). O programa confere se cai no país do guia. Se não cair, o guia fica fora do mapa e vai para o log. Dez lugares (ilhas pequenas, mar aberto, Bering, Saara Ocidental) foram conferidos à mão e estão em `CONFERIDO`.
- **Mesmo lugar, um ponto só:** a ficha antiga e o guia são ligados no gerador por nome e distância. A ficha ganha o botão do guia, e o pino do guia só aparece se a camada da ficha for desligada. As exceções conferidas à mão estão em `A_MAO`. A tabela `LUGPAG` do código ficou só de reserva.
- **Alerta:** `a:2` é “não viaje” (lista `FORA` de `servicos/quando/coleta.py`, ou guia que abre dizendo para não ir); `a:1` é cautela (lista `ESCONDE`, ou alerta máximo no país). O card mostra o aviso, sem resumo e sem meses, e o botão diz “Ler a situação e os avisos”. O texto sai do guia e de `v1/alerta/alertas.json`, relidos todo dia. Toda ficha antiga ligada a um guia com alerta perde “o que fazer” e meses sozinha.
- **Cache:** nome fixo, como `v1/guias` e `v1/quando`. O Worker entrega com `max-age=0, must-revalidate` e ETag: o navegador pergunta se mudou e, se não mudou, recebe só um 304. Não precisa de número novo nem de `?v=`. Se o **formato** mudar, subir `N` no gerador e o nome no mapa.
- **Se o arquivo de guias falhar:** o mapa abre como antes, sem a camada, e as 20 fichas continuam com o aviso.
- **Link direto:** `/world/adventure-map?f=guias` abre só os guias. Quem vem da página de um guia cai no ponto dele.

## Como aplicar (nesta ordem)
1. Enviar ao GitHub: `ferramentas/mapa/`, `.github/workflows/mapa-guias.yml`, `v1/mapa-aventura/guias/`, `mapa-aventura-v94.js` e os 9 JSONs novos (`cumes-v2`, `destaques-v2`, `mergulho-trekking-v2`, `camadas2-v2`, `vulcoes-v3`, `fauna-ativ-v2`, `castelos-v3`, `cavernas-v4`, `naufragios-v2`).
2. **Rodar “Mapa: guias” uma vez antes de trocar a página.** O arquivo atual foi feito com cópias locais do CMS (textos das 9h45 de 24/12): em parte dos guias o resumo é a descrição para o Google, e faltam alguns continentes.
3. Esperar o Worker responder 200 em `v1/mapa-aventura/mapa-aventura-v94.js` e em `guias/guias-1-pt.json`.
4. No rodapé da página do Mapa da aventura (id `6b072e4ec1da4130bfc80325`), trocar **só** esta linha:
```html
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-aventura-v93.js"></script>
```
por:
```html
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/mapa-aventura-v94.js"></script>
```
O tutorial continua **antes** dela. As outras linhas não mudam.
5. Publicar e olhar uma vez em cada tema.

**Desfazer:** voltar a linha para `mapa-aventura-v93.js`. Os JSONs antigos não foram tocados. Para parar a rotina, apagar `mapa-guias.yml`.

## Ao cadastrar
- Guia novo entra sozinho no dia seguinte (ou na hora, rodando “Mapa: guias”). Precisa de `geo` nos dados para o Google e de país.
- Guia que virar “não vá”: pôr em `FORA`, em `coleta.py`. O mapa lê a mesma lista.
- Categoria nova do CMS vira filtro sozinha.

## Testes (24/12/2026)
Playwright, com o mesmo HTML e os mesmos scripts da página, 4 línguas, claro e escuro, 390 e 1440: 456 verificações certas (pt 120, en 112, es 112, fr 112), mais 9 à parte (grupos, globo, link, volta do guia, cronológico, falta do arquivo). Abertura igual à do v93 dentro da variação da máquina. **Não visto:** satélite da NASA e da EOX (trocado por uma cor lisa), celular de verdade, e o menu do site por cima do mapa.

## ETAPA 2 (plano, nada feito)
1. **Camadas alimentadas pelo cadastro.** Hoje são 496 fichas em 9 JSONs à mão. Primeiro, um gerador por coleção do CMS que já exista, no molde deste. O que não tem coleção (naufrágios, cavernas, castelos, cumes) precisa de uma: decisão do Alberto, porque ocupa itens do CMS. A alternativa é um arquivo único no repositório.
2. **Um cadastro, várias etiquetas.** Ficha única `{id, nome, x, y, etiquetas:[…]}`; a camada é um filtro de etiqueta. A baleia entra em “mamíferos aquáticos” e em “migrações” sem repetir a ficha.
3. **Camada de migrações:** aves, mamíferos terrestres, baleias, raias-manta oceânicas e tartarugas. Cada ficha com rota, meses por trecho e fonte. Reaproveita os 44 pontos de baleias e as linhas de `mapa-rotas.json`. Pesquisa e segunda leitura antes de entrar.
4. **Página própria por tema, com mapa só dele.** O mesmo script, aberto por filtro. Falta aceitar categoria no link (hoje só `?f=guias`) e uma versão leve, sem as 10,5 mil áreas protegidas. Começar pelas 12 categorias dos guias, que já têm página.
5. “Animais gigantes” foi só exemplo do Alberto: não criar sem ele decidir.
