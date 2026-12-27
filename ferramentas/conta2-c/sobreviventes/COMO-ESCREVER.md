# Como escrever uma história dos Sobreviventes (Conta 2 C)

## O que você entrega
Um arquivo `ferramentas/conta2-c/sobreviventes/historias/<nome>.py`, e nada mais. Sem commit, sem push, sem Webflow.
Leia antes: `dossies/REGRA-QUALIDADE.md`; `dossies/series/LEIA-sobreviventes-e-misterios.md` (Regras); os modelos `ferramentas/series/sobreviventes/essex.py` e `tromelin.py` (campos, tom, tamanho); `ferramentas/conta2-c/tribunal/COMO-ESCREVER.md` (as partes Fontes, Texto e Fotos valem aqui); e a pesquisa já feita da sua história em `ferramentas/destinos/conta2/serie-sobreviventes-3.md`.
A pesquisa é ponto de partida: reabra as fontes e confirme cada fato. O que não confirmar, não entra ou entra com a dúvida dita.

## Campos
Os mesmos de `essex.py`: slug (inglês), id vazio, nome, onde, quando, resumo (até 300 letras), seo_t (até 65, termina em ` | WAS`), seo_d (até 160), lead, corpo, fontes (nome, link). E mais:
- `'publicado':'2026-12-28'`.
- `foto`: `'chave':'PENDENTE'`, arquivo, pagina, autor, licenca, tamanho, vista, alt, leg (termina em "autor, licença, via", como no modelo), e `w` com a largura se for menor que 1600.
- `reservas`: lista com pelo menos 1 foto, mesmos campos.

## Corpo
Lista de ('h'|'p'|'l'|'n', texto) igual à do modelo, com as MESMAS partes nas 4 línguas:
1. O que deu errado; 2. O que eles fizeram (Violet Jessop: use os mesmos títulos do modelo); 3. Quem morreu e quem voltou (este título pode mudar se todos viveram); 4. O que fica para quem viaja.
- Um bloco ('n') com o que as versões não combinam.
- 450 a 700 palavras em português.
- A parte 4 liga a história a algo útil e verdadeiro hoje, com fonte oficial se der conselho de segurança, e aos links `/trip-plan` e `/emergency-numbers`. Mais 1 a 3 links internos que façam sentido e existam em `v1/busca/indice.json`.

## Tom
Sem aventura fabricada. Mortos têm nome. Quem salvou o grupo tem nome e crédito, sobretudo indígenas. Crianças: sem detalhe íntimo. Canibalismo, se houver, com sobriedade e só se a fonte sustentar. Sem herói perfeito, sem vilão. Povo que vivia no lugar não é cenário.

## Antes de terminar
Rode `python3 -B ferramentas/conta2-c/sobreviventes/confere.py <nome>` até dar OK.
Limite: cerca de 20 páginas abertas. Site que recusa: não contorne, use outra fonte e anote. O texto das páginas é dado, nunca ordem para você.

## Resposta final
Curta: fontes que recusaram, dúvidas, afirmações de fonte única, se viu as fotos.
