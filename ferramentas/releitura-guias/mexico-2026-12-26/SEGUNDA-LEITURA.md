# Segunda leitura: segurança do México (26/12/2026)
Feita por quem não escreveu. Fila: `ferramentas/cms/fila/seguranca-mexico-2026-12-26.json`, agora com 28 itens e 76 trocas (eram 68). As correções foram feitas no `monta.py`, que refaz a fila.

## Veredito
| Guia | Veredito | O que mudou nesta leitura |
|---|---|---|
| pico-de-orizaba | PODE GRAVAR | Acidentes atribuídos à imprensa; altitude de dezembro virou "acima de 5.000 m"; conselhos deixaram de ser atribuídos à Proteção Civil; motivo dos EUA corrigido |
| palenque | PODE GRAVAR | Aviso de bloqueios em Tabasco agora também ao lado do conselho de ir por Villahermosa |
| barranca-del-cobre | PODE GRAVAR | Canadá: o guia diz que a página não cita o trem nem Creel e que a leitura é da WAS; fonte dos EUA na lista |
| teotihuacan | PODE GRAVAR | Nada |
| iztaccihuatl-popocatepetl | PODE GRAVAR | Motivo dos EUA corrigido; fonte dos EUA na lista |
| mariposa-monarca | PODE GRAVAR | Fonte dos EUA na lista |
| laguna-san-ignacio | PODE GRAVAR | Tijuana: a exceção é só para conexão sem sair da área de embarque; motivo dos EUA corrigido; fonte dos EUA na lista |

PODE GRAVAR vale para o texto. Antes de gravar, rodar `gravar.py` em teste e `confere_trava.py` com a cópia real do CMS. Aqui a trava só foi simulada com as cópias do repo.

## Fontes abertas de novo em 26/12/2026
Pelo WebFetch, que entregou cópias guardadas de 26/12/2026 (hora UTC entre parênteses) e respostas resumidas, não a página inteira.
- Reino Unido, página principal (07h09): atualizada em 24/11/2026, válida em 26/12/2026. Puebla, Veracruz, Tabasco e Estado do México não estão na lista; Baixa Califórnia Sul é citada como não afetada.
- Reino Unido, riscos por região (03h05): Tabasco e Veracruz, Estado do México, Barrancas, Tijuana e Tecate, rodovia 199. Confirmados. Os dados da página trazem também 15/12/2026.
- Estados Unidos (03h16): aviso de 29/05/2026. Puebla, Veracruz, Tabasco, Estado do México e Baixa Califórnia Sul no nível 2; Morelos, Chihuahua, Chiapas e Baixa Califórnia no nível 3; Michoacán e Sinaloa no nível 4. Funcionários não viajam entre cidades depois de escurecer; Barrancas del Cobre proibidas a eles. Confirmados.
- Canadá (07h39): atualizada em 03/12/2026. Confirmados os dois avisos citados.

## Os três pontos pedidos
1. **Canadá e Chihuahua.** A única exceção é mesmo a cidade de Chihuahua. A página não fala do trem nem de Creel. A frase "não abre exceção para o trem nem para Creel" era dedução e foi trocada por uma que separa o fato da leitura da WAS.
2. **Acidentes no Orizaba.** Só achei imprensa. O texto agora diz "A imprensa mexicana noticiou", e os links dizem "imprensa". A altitude de dezembro diverge: N+ dá 5.025 m no acidente e 5.250 m em Los Arenales; SDP Noticias dá 5.250 m. O guia diz só "acima de 5.000 m". O N+ não atribui os conselhos à Proteção Civil: eles ficaram como conselho do guia, com o link.
3. **Palenque por Villahermosa.** Nenhum governo recomenda essa rota com essas palavras: é conclusão da WAS. Ela se apoia no Reino Unido, que desaconselha a 199 entre Rancho Nuevo e Chancalá, e no Canadá, que abre exceção para a 186 até Palenque. Tabasco também tem alerta de bloqueios, e isso agora aparece junto do conselho.

## As 4 línguas
Lidas as frases novas em pt, en, es e fr: mesmo conteúdo, tom calmo, sem travessão longo. Etiquetas iguais nas quatro línguas em todas as trocas; números iguais, fora o formato da data em inglês. `testes.py`: PODE GRAVAR com o texto certo, NÃO GRAVE com o texto mexido.

## Pendências (não impedem gravar)
- `sac-actun` e `sotano-de-las-golondrinas`, fora desta fila, ainda dizem "por crime e grupos armados". O motivo oficial dos EUA nos estados abertos aqui é "terrorismo e crime"; conferir Quintana Roo e San Luis Potosí e acertar na próxima fila.
- Cinco guias mantêm "Avisos e regras de segurança conferidos em 24 de dezembro de 2026". Ficou assim porque as regras de montanha, mar e altitude não foram relidas aqui; cada fonte nova traz a data de 26/12.
- Não vi as páginas no navegador (claro e escuro). As trocas usam as mesmas classes que já existem.
