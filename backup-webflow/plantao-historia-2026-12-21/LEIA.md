# Plantão: História automática "Há X anos" (21/12/2026, chat "WAS Inicial 64")

Pedido do Alberto (fila do chat 63, item 3): notas de História automáticas pelo Neste dia e pela Linha do tempo, "Há X anos", com link interno.

## Como funciona
- `ferramentas/plantao/historia_auto.py` roda em cada execução do workflow `plantao.yml` (a cada 2 h; passo "História automática" e de novo no laço de publicação, idempotente).
- Lê `v1/neste-dia/neste-dia-dados.json` (+ `neste-dia-fr.json`) e `v1/linha-do-tempo/` (dados, detalhes, fr). Pega os fatos do dia (horário de Brasília), pontua por tipo (expedição, descoberta, espaço, voo, cume, naufrágio, vulcão = 3; nascimento/morte = 1), aniversário redondo (+3 em múltiplo de 50, +2 de 25, +1 de 10) e importância na Linha do tempo. Até 3 notas por dia; as fracas (<2) só entram se não houver outra.
- Nota: id `ha-AAAA-MM-DD-<ano>`, categoria historia, `auto: 1`, data = 00h0x de Brasília do dia, título "Há X anos: …" nas 4 línguas, resumo = data por extenso + texto do Neste dia (+ detalhe da Linha do tempo) + frase com o nome da seção. Fonte "WAS · Linha do tempo" ou "WAS · Neste dia".
- Link interno: `/#lt-<id>` (Linha do tempo da aventura, no embed da home; abre direto no cartão) ou `/on-this-day#MM-DD`. Campo `int` = lt | nd.
- Foto: a cópia leve do Neste dia (`v1/leves-c/<chave>-480/960.webp`) é copiada para `v1/plantao/img/<id>-*.webp`; crédito do Neste dia.
- Não repete efeméride feita à mão (nota de História cujo id termina no mesmo ano, ex.: h-challenger-1872). Notas "ha-" com mais de 10 dias são apagadas, com as fotos.

## Scripts (só no espelho, publicado 01h53)
- Página /news-now (6b2863c78efc6ecc106fde90), rodapé: plantao-1.0.20 → **plantao-1.0.21** (link interno na língua da página, mesma aba, "Ver na Linha do tempo →"/"Ver no Neste dia →"; o destaque prefere nota que não seja de História).
- Home (64deae254b5dc28b31804160): wasplantaohome 1.0.5 → **1.0.6** (os 2 destaques grandes não usam notas de História; elas ficam no card História). SRI conferido no navegador (CONFERE).

## Conferido no espelho (temas escuro e claro; tema voltado para escuro)
- 21/12: nota "Há 93 anos: Morre Knud Rasmussen…", foto e link /#lt-n715 abrindo o cartão certo da Linha do tempo. Destaque em "Tudo" segue sendo notícia (astronautas). Home: destaques Oceanos/Oceanos, card História = Rasmussen.

## Desfazer
- Tirar os 2 passos "historia_auto.py" de .github/workflows/plantao.yml; rodapé da página de volta para plantao-1.0.20.js; wasplantaohome de volta para 1.0.5; publicar só o espelho.
