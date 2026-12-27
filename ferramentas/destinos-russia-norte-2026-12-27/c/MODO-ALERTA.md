# Modo alerta: o que copiar para as pastas a e b (27/12/2026)
Desenho: `build.corpo_guerra`, o mesmo de Putorana e Lena. Seções: Situação atual, Alternativas, O que ver quando for possível, Mapa, Natureza, História, Parecidos no mundo, Galeria, Fontes.

## gerar.py (4 mudanças; compare com `diff a/gerar.py c/gerar.py`)
1. `dados()`: bloco `ge = build.G['es']`: textos fixos do modo alerta em "tú", e espaços certos em francês. `D['legend']` só é lido se existir.
2. Função nova `corpo(build, D, l, img)`: usa `corpo_guerra` quando `D['modo'] == 'guerra'`. Troca o fundo de "Fontes e créditos" para `ds-sec-alt`; assim a galeria entra com o outro fundo e as cores alternam.
3. `itens_de()`: `comum.reserva(corpo(build, D, l, img), l)` no lugar de `build.corpo(...)`.
4. `conferir()`: ordem das seções, fundos alternados, links do menu, quadro do aviso, 3 ou 4 alternativas, pontos dentro do mapa.

À parte: `licenca()` aceita CC BY, CC BY-SA 2.0 a 4.0, IGO e domínio público ('PD'), e `galeria()` a usa.

## comum25.py (do comentário "Rússia, 27/12/2026" até o fim)
`AVISO`, `F_AVISO`, `SEG_RU`, `PRATICO`, `CURTO`, `AVISO_F`, `SRC_RU`, `ASIA` e a função `alerta(D, LOCAL, RISCOS)`, que preenche `note`, `aviso_p` e `aviso_f`. `FRIO`, `CANADA` e `CDC`: só para quem falar de frio extremo.
As pastas a e b já têm textos próprios no comum25.py delas: junte, não cubra, e veja se há nomes repetidos.

## Em cada guia
- Em `D`: `modo='guerra'`; tire `months` e `legend`.
- Em cada língua: tire `when`, `get_p`, `get`, `cost` e `safe`. Acesso e permissão vão para `LOCAL`; perigos do lugar, para `RISCOS`; clima, para `nature`.
- Ponha `alt_h`, `alt_p`, `alts` (3 ou 4) e `world_p`, `world`. Cartão: (link, 'País · Continente', nome, frase). Em `world`, link '' faz cartão sem link.
- `kick` precisa terminar no continente ("· Ásia"): este modo não o acrescenta.
- `intro`: primeiro o lugar, depois `CURTO[língua]`.
- No fim do arquivo: `LOCAL = {língua: texto}`, `RISCOS = {língua: [textos]}`, `alerta(D, LOCAL, RISCOS)`.
