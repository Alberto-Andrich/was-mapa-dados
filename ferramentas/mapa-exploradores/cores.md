# Cores e ícone da camada Exploradores (24/12/2026)

A cor está em `cores.json`, que o gerador copia para os arquivos do mapa. São 12 cores: as 11 categorias do CMS e **Heróis Invisíveis**, porque 27 perfis não têm categoria principal no CMS (25 publicados e 2 duplas em rascunho).

| Categoria | Cor | Contraste com branco | Contraste com o fundo escuro `#11161d` | Distância da cor de camada mais próxima |
|---|---|---|---|---|
| Polos | `#5d71d1` | 4.4 | 4.1 | 10 |
| Oceanos e navegação | `#2a00c0` | 11.3 | 1.6 | 31 |
| Montanhas | `#7a7764` | 4.5 | 4.0 | 13 |
| Desertos e grandes travessias | `#874800` | 7.1 | 2.6 | 12 |
| Ciência | `#12615c` | 7.3 | 2.5 | 26 |
| Aviação | `#5e0dff` | 7.1 | 2.6 | 22 |
| Sertão e povos indígenas | `#7a0112` | 11.4 | 1.6 | 14 |
| Rios e grandes descidas | `#109eab` | 3.2 | 5.6 | 9 |
| Espaço e estratosfera | `#130f58` | 17.0 | 1.1 | 38 |
| Cavernas e mundo subterrâneo | `#40355a` | 11.2 | 1.6 | 25 |
| Selvas e florestas tropicais | `#909612` | 3.2 | 5.7 | 11 |
| Heróis Invisíveis | `#b21b91` | 6.1 | 3.0 | 18 |

## Regras de uso
- **Ícone branco sobre a cor.** Todas passam de 3:1 com o branco, o mínimo para ícones na WCAG 2.1.
- **Anel branco de 2 px sempre, e sombra escura de 1 px por fora.** Várias cores são escuras e somem no tema escuro e no satélite sem o anel. No tema claro, a própria cor já se destaca do fundo.
- **No filtro e na legenda**, a bolinha da cor também leva o anel branco no tema escuro.
- **A cor nunca vai sozinha.** O card, o filtro e o texto para leitor de tela dizem o nome da categoria.
- **Texto:** não escrever com estas cores sobre fundo escuro.

## Quem não vê bem as cores
Menor diferença entre duas cores do conjunto (OKLab × 100; acima de 8 dá para separar lado a lado):

| Visão | Menor diferença | Par mais parecido |
|---|---|---|
| visão comum | 13.3 | Desertos e grandes travessias e Sertão e povos indígenas |
| deuteranopia | 9.5 | Ciência e Heróis Invisíveis |
| protanopia | 9.5 | Oceanos e navegação e Heróis Invisíveis |
| tritanopia | 8.3 | Oceanos e navegação e Ciência |

Doze cores estão no limite do que se distingue num mapa. Por isso o nome da categoria é obrigatório. As contas são simulações; falta o teste com uma pessoa daltônica e a conferência no celular, sobre o satélite.

Nenhuma cor repete as camadas do mapa v97. O vermelho da WAS (`#b90000`) ficou só para os Destaques.

## Ícone de pessoa
`icone-pessoa.svg`, desenho próprio: cabeça redonda e ombros, branco, sem traço fino, para ler bem a 14 px. No mapa: círculo de 22 px com a cor da categoria, ícone de 14 px no meio, anel branco. Área de toque de pelo menos 24 px (44 px no celular, se couber).

- **Região ou origem disputada** (`p` = `r` ou `d`): mesmo círculo, com anel branco tracejado. O card mostra a nota.
- **Grupo:** o círculo com o total, já aprovado pelo Alberto, em cor neutra quando mistura categorias.
