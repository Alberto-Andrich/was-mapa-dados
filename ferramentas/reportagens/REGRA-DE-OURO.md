# A regra de ouro das reportagens (29/12/2026)
**Toda reportagem termina ligando os fatos a lugares e a pessoas.** Quem lê até o fim sai com alguém para conhecer e um lugar para visitar.

## O que toda reportagem tem
1. **Quem esteve lá:** 6 a 10 exploradores, cientistas, navegadores e gente dos povos do lugar. Retrato, nome, datas e **uma frase** que diz onde a pessoa esteve e que fato da reportagem isso toca.
2. **Lugares desta história:** 4 a 8 guias de destino do site, também com uma frase.
3. **No texto:** o primeiro nome de cada pessoa ou lugar com página vira link, um por página.

O bloco fica depois da linha do tempo, antes de "Leia também" e das fontes, e aparece no índice "Nesta reportagem". Vai nas 4 línguas.

## Como escolher
- Procurar em `v1/busca/indice.json` antes de escrever: `/explorers/` e `/destinations/`. Só ligar ao que existe.
- A ligação tem de ser verdadeira e ter fonte, da reportagem ou nova em `fontes.json` (`cap` 10). Se precisar de "talvez" para encaixar, escolher outra pessoa. Tema parecido não basta: precisa de lugar e fato.
- Buscar gente de vários povos, mulheres, guias e intérpretes. Contar também o que houve de ruim: quem levou à força, quem ficou sem crédito.
- Pessoa viva: só fato público de trabalho. Reler as combinações de nomes com o Alberto quando houver dúvida.
- Retrato: domínio público ou licença livre, com crédito, **cabeça sempre inteira**. Sem retrato, saem as iniciais. Paisagem ou mapa não faz papel de retrato.
- Quem merece perfil e não tem: cartão sem link e nome em `PESSOAS-SEM-PAGINA.md`.

## Como fazer
1. Pessoa nova em `regra-de-ouro/gente.py`; guia novo em `regra-de-ouro/lugares.py`.
2. Copiar `montagem/ouro_dados.py` de uma reportagem pronta e escrever `PESSOAS`, `LUGARES` e `LINKS` (as palavras exatas do texto, nas 4 línguas).
3. No `montar.py`, as chamadas a `ouro.` (texto, índice, seção, fontes, dados estruturados, css, retratos, conferência), como nas cinco de 28/12.
4. `python3 -B montagem/montar.py` recusa: menos de 6 pessoas, menos de 4 lugares, pessoa sem fonte, mais de uma frase, língua faltando, guia que não existe.
5. `python3 -B montagem/olha.py <pasta> ouro` tira a foto do bloco. Olhar em 390 e 1280, claro e escuro.

**Quando um perfil novo entrar no ar:** refazer o índice da busca e rodar `python3 -B ferramentas/reportagens/regra-de-ouro/ligar.py` (mostra) e depois com `--liga` (monta).
