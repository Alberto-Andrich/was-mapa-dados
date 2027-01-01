# Mini-mapa leve (v158): motor pequeno + um arquivo por página
Nada foi enviado, gravado no Webflow nem publicado.

| | Antes (v157) | Depois (v158) |
|---|---|---|
| Arquivo do motor | 3.855.106 bytes, 1.173.350 em gzip | 152.149 bytes, 57.773 em gzip |
| Dados da página | dentro do motor | mediana 2.090 bytes em gzip; o maior (Roy Rudnick e Michelle Weiss) 21.305 |
| Total num perfil | 1,17 MB | uns 60 KB (95% menos) |

Conta só o mini-mapa. MapLibre, mapa-base, relevo e camadas continuam iguais.

## Como funciona
- `saida/v1/mini/mini-mapa-v158.js`: o código do v157, sem os mapas, com um índice `IDX` (página -> versão).
- `saida/v1/mini/dados-1/<chave>-<8 letras>.json`: 555 arquivos. As 8 letras são o começo do sha256: mapa mudado é arquivo novo.
- O arquivo só é pedido quando o mapa chega a 400 px da tela, junto com o MapLibre. Página sem mapa não pede nada.
- Se não vier em 2 tentativas: `window.wasSemMapa()`. Se a página também tiver figura com `data-mm`, só as outras mostram a caixa.
- `textos-en|es|fr-*.json` (uns 375 KB em gzip cada): traduções que o v157 tirava dos mapas das outras páginas. Só descem, fora do português, quando uma figura com `data-mm` vem sem a língua da página.

## Publicar, nesta ordem
1. Copiar `saida/v1/mini/` para `v1/mini/` (1 motor e 558 JSON) e enviar. Sugestão: levar junto `dividir.py`, `somar.py`, `comum_mini.py` e `prova.js` para `ferramentas/mini/leve/`.
2. Recomendado, em `_headers` (o nome nunca se repete, então o navegador pode guardar por um ano):
```
/v1/mini/dados-1/*
  Cache-Control: public, max-age=31536000, immutable
```
3. Esperar 200 no Worker em `v1/mini/mini-mapa-v158.js`, em `v1/mini/dados-1/matthew-flinders-XXXXXXXX.json` (ver o nome na pasta) e nos 3 `textos-*`. **Só depois** trocar o Webflow: sem os dados no ar, nenhum mapa abre.
4. Trocar no Webflow (tabela) e publicar. Abrir uma página de cada tipo: La Pérouse, Flinders em inglês no tema claro, Cherry-Garrard no celular.

## O que trocar no Webflow
| Onde | Sai | Entra |
|---|---|---|
| Rodapé do modelo dos exploradores, `6b0837c0a87db1ef502abea0` | `v1/mini/mini-mapa-v157.js` | `v1/mini/mini-mapa-v158.js` |

É a única troca: o v157 só aparece nesse modelo. Manter `defer`, o `onerror` e a linha do `espera-1.0.1.js` antes. A linha de hoje não tem `integrity`; se quiser pôr: `sha384-eawkNpDh6YsJsy3bKdOseinsKi3VbKGPTRD4yfHYNKSEj4yqc/nuCha+ljP1Ac5b` com `crossorigin="anonymous"`.
Ler antes o que está lá: isto veio dos LEIA e das cópias do repositório, não do Webflow.

**Não trocar por este motor** (outras séries, com código ou mapas próprios):

| Onde | Arquivo | gzip | |
|---|---|---|---|
| Modelo dos guias de destino | `mini-mapa-destinos-v93` | 931 KB | 53 dos 308 mapas em comum são diferentes, e tem tabela de traduções própria |
| Modelo dos aventureiros | `mini-mapa-aventureiros-v9` | 875 KB | 17 de 298 diferentes; camadas antigas |
| `/travel-requirements` e páginas de país | `mini-mapa-v133` | 889 KB | só usa `WASmini.monta`, sem nenhum mapa de página: um motor sem dados resolve |
| Modelo das expedições históricas, `6b1914422cd4eee437582df8` | `mini-mapa-expedicoes-v2` | 150 KB | |
| Reportagens (o `worker/porteiro.js` troca v8 por v9) | `mini-mapa-reportagens-v9` | 134 KB | |
| Séries Encontros e Duelos | `mini-mapa-reportagens-v8` | | |

Os três primeiros são o próximo ganho: a mesma divisão vale, um por vez, com prova própria. `dividir.py` para com erro se o código não for o esperado.

## Desfazer
Voltar a linha do modelo para `mini-mapa-v157.js` e publicar. O v157 fica no lugar, completo. Não apagar `dados-1/`: motores novos e páginas guardadas em cache usam os mesmos arquivos.

## Próximos lotes: somar.py
```
python3 -B somar.py novos.json --mini v1/mini --saida $P/saida/v1/mini --guia $P
```
- `novos.json` = `{"slug": config}`; config é o que `mapas.monta(n, P)` já devolve. `--trocar` para mudar mapa que já existe.
- Sai um motor com o número seguinte (uns 30 bytes a mais por página), um arquivo por mapa e até 3 `textos-*` pequenos. Mostra o `integrity`. Não muda nenhum arquivo que já existe.
- **O `gerar_mini.py` e o `conferir.py` dos lotes antigos param com erro depois do v158**, porque procuram `const CFG=` no mini-mapa de maior número. No próximo lote, trocar `gerar_mini.py` por `somar.py` e ler os mapas de `dados-1/`. As conferências de texto daquele script (aspas, números nas 4 línguas) não estão no `somar.py`: manter no lote.

## Provas
- `node prova.js` (45 s): roda os dois motores inteiros, sem navegador. 555 páginas x 4 línguas = 2.220 iguais; tabela de textos igual; 372 casos de figura com `data-mm` iguais; falta de dados e página sem mapa.
- `somar.py`: o v156 dividido + os 26 mapas de 1/1 deu o mesmo índice e os mesmos textos do v157 dividido.
- `python3 -B medir.py`: tamanhos.
- `python3 -B teste/servidor.py` e abrir http://127.0.0.1:8158/: velho e novo lado a lado.
- `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers python3 -B teste/fotos.py`: 6 casos (os 3 perfis pedidos, em 5 combinações de língua, tema e largura, e Amundsen), 0 pixel diferente, duas vezes. Fotos em `teste/fotos/`.
- `teste/plano.py`: La Pérouse passa sozinho do globo para o Plano quando o mapa termina de carregar; já era assim no v157, e no mesmo tempo. Foto tirada antes ou depois disso sai diferente nos dois motores.
