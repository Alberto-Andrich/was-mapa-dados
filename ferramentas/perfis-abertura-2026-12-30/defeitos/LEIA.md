# Defeitos dos perfis: índice sem destino e Laços com nome cru (30/12/2026)
**Nada foi aplicado.** Conferido nos corpos lidos do Webflow em 30/12 (383 + 41 itens, só os publicados: 376 + 25, 4 línguas) e no código de `v1/`. O espelho não abriu deste ambiente (rede bloqueada): falta ver na tela.

## 1. Laços de aventura
- **Causa:** `v1/lacos/lacos-1.0.9.js` monta todo link com `/explorers/` e busca nome e foto só na lista dos Grandes exploradores (`exploradores-home-1.json`). Igor Bely e Beto Pandiani são da outra coleção: o nome não vem e o código mostra o slug. No cartão do Igor também falta a foto.
- **No ar, nas 4 línguas:** al-andrich e alexandre-socci (Igor e Beto), igor-bely (Beto), beto-pandiani (Igor). Em rascunho: alcides-falanghe-e-tatiana-zanardi (Beto). Os outros laços apontam para perfis publicados da coleção certa.
- **Correção:** `v1-novo/`, três arquivos novos. Nenhum arquivo publicado muda. A 1.0.10 só mexe nesses 7 laços: nome, link e, no Igor, a foto e o crédito que `wassugestoes09.json` já usa.

| Novo (copiar para `v1/`) | No lugar de | Quem chama |
|---|---|---|
| `lacos/lacos-1.0.10.js` | 1.0.9 | ajustes |
| `ajustes/ajustes-1.0.59.js` | 1.0.58 | tema |
| `tema/tema-1.1.47.js` | 1.1.46 | head do site, no Webflow (única troca à mão) |

- **Antes:** "igor-bely", `/explorers/igor-bely`, sem foto. **Depois:** "Igor Bely", `/aventureiros-e-exploradores/igor-bely`, com foto. Em en, es e fr, com o prefixo da língua.
- **Aplicar:** copiar os três para `v1/` e esperar o Worker servir; só então trocar `tema-1.1.46.js` por `tema-1.1.47.js` no head do site. **Desfazer:** voltar o head para `tema-1.1.46.js`.
- **Depois:** passar a mudança para `ferramentas/lacos/dados.py` e `modelo.js`; senão a próxima geração por `gerar.py` traz o defeito de volta.

## 2. Índice com âncora sem destino
| Perfil | Línguas | Item | Causa | Correção |
|---|---|---|---|---|
| al-andrich | 4 | Vídeos | o corpo não tem a seção; o bloco `#videos` do modelo depende dos campos `link-de-video-1` a `6`, todos vazios | tirar o item do índice |
| roy-rudnick-e-michelle-weiss | 4 | Vídeos | igual | igual |
| alexander-von-humboldt | 4 | Feitos, Linha do tempo, Legado (sem destino); A viagem, Orinoco, Chimborazo, A teia da vida, Mapa (seção errada) | seções sem `id`; o `wasancoras-1.0.0.js` adivinha pelo título e erra | `id` nas 8 seções |
| charles-darwin | en, es | todos os 6 | as seções perderam a caixa e o `id`; pt e fr estão certos | `id` na caixa interna de cada seção |

- **Filas:** `fila-indice-aventureiros.json` (8 itens, 8 trocas) e `fila-indice-exploradores.json` (6 itens, 48 trocas). Formato de `ferramentas/cms/fila/`, com `trocas` e `antes_sha256`. Não estão na fila.
- **Antes:** `<a href='#videos' class='dw-nav-a'>Vídeos</a>`. **Depois:** nada. Nos exploradores só entra o atributo `id`; nenhum texto muda.
- **Aplicar:** copiar para `ferramentas/cms/fila/`; `gravar.py` em `teste`; `ferramentas/uma-foto/confere_trava.py`; gravar só com PODE GRAVAR. **Desfazer:** trocar `depois` por `antes`, ou regravar a cópia que o `gravar.py` faz.
- **Outra saída para o Alberto e o Roy:** preencher os campos de vídeo em vez de tirar o item. É decisão do dono; se for esse o caminho, não usar a primeira fila.

## Não é defeito
Outros 324 itens (perfil e língua) dos Grandes exploradores têm índice sem `id` no corpo, mas o `wasancoras` cria a âncora ao abrir. Ele só roda nesse modelo, não no dos Aventureiros.

## Visto e NÃO corrigido
- **Índice leva à seção vizinha** (o `wasancoras` erra e desloca os itens seguintes): bartolomeu-dias (pt, en, es), matthew-henson e robert-peary (4 línguas). Pode haver outros casos em que ele casa a palavra certa com a seção errada: não procurei um a um. A saída é a mesma: `id` no corpo.
- **Darwin, en e es:** sem as caixas `dw-section` e `dw-alt`, some também a alternância de fundo. Aqui só entram os `id`.
- **Links do corpo para perfis em rascunho:** ruver-bandeira (allan-piccinin, alcides-falanghe-e-tatiana-zanardi), vicente-albanez (alcides-falanghe-e-tatiana-zanardi, alvanir-jornada-oliveira), coronel-leite e waldemar-niclevicz (karina-oliani). `oleg-and-sophie-belly` ainda usa `igor-belly`, que o ajustes conserta ao abrir.
- **Crédito da foto do Beto:** nos Laços é "acervo pessoal"; em `wassugestoes09.json` é "Alberto Andrich / World Adventure Society". Mesma foto. O dono deve dizer qual vale.

## Testes
- `node teste-lacos.js`: 4 perfis, 4 línguas, página simulada, 1.0.9 contra 1.0.10: 24 cartões, 0 falhas.
- Filas aplicadas aos corpos da cópia: cada `antes` existe uma vez e todo item do índice acha a sua seção.
- A conta do `wasancoras` foi refeita em Python com as mesmas regras; não rodou em navegador.
- Refazer: `python3 -B gerar.py <pasta da cópia particular>`.
