# Ícone do cabeçalho dos Grandes exploradores (13/12/2026, 15h05–15h25)

## O que mudou
Campo `icone-do-cabecalho` da coleção Grandes exploradores (6b0837c0a87db1ef502abe95). O campo é localizado, então foi preenchido em PT, EN, ES e FR. Nenhum outro campo foi alterado.

Usei os ícones "perereca" que já existiam nos assets do site, um por categoria principal (`categoria-principal`):

| Categoria | Ícone | Perfis |
|---|---|---|
| Polos | perereca-polo | 31 |
| Oceanos e navegação | perereca-bussola | 31 |
| Ciência | perereca-descobertas | 16 |
| Montanhas | perereca-cume | 13 |
| Desertos e grandes travessias | perereca-travessia | 13 |
| Sertão e povos indígenas | perereca-trekking | 9 |
| Aviação | perereca-aviao | 7 |
| Rios e grandes descidas | perereca-caiaque | 6 |
| Cavernas e mundo subterrâneo | perereca-caverna | 5 |
| Espaço e estratosfera | perereca-globo | 4 |
| Selvas e florestas tropicais | perereca-folha | 3 |

São 138 perfis nas 4 línguas.

Também completei EN, ES e FR de 4 perfis novos que só tinham o ícone em PT:
- Edward Wilson e Frederick Cook, com o ícone polo;
- Steve Fossett e Semyon Dejnev, com o ícone expedição.

## O que ficou de fora
- **Já tinham ícone e não mexi:** Daniel Boone, Francisco Pizarro e os 4 perfis novos acima, em PT.
- **Eratóstenes:** é Heróis Invisíveis e não tem categoria principal.

## Backup
`antes-pt.json` guarda o valor anterior do campo em PT. Todos eram nulos, menos os 6 citados acima. As outras línguas também eram nulas, como se viu nas páginas publicadas.

O plano por perfil está em `plano.json`.

## Como desfazer
1. Para cada perfil de `plano.json`, esvazie `icone-do-cabecalho` (null) nas 4 línguas, com `update_collection_items`.
2. Publique só o espelho.

Nada foi apagado. Os arquivos SVG continuam nos assets.
