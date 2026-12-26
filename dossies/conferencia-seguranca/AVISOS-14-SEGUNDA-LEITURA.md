# Segunda leitura dos avisos de risco de 14 guias (26/12/2026)

**Resultado: os 14 podem ser gravados, com as correções abaixo, já feitas na fila** (`ferramentas/cms/fila/avisos-14-2026-12-26.json`, 4 línguas). Nada foi gravado no site. Rodar `gravar.py` em modo TESTE antes.
Onde este arquivo e `AVISOS-14-2026-12-26.md` divergem, vale a fila e este arquivo.

## O que mudou
| Guia | Antes | Agora | Fonte |
|---|---|---|---|
| Tubbataha | Só falava da câmara | Em terra, ir primeiro ao hospital mais próximo, não direto à câmara | DAN |
| Tubbataha | "parada de descompressão" (confunde com a parada de segurança) | "parada de descompressão obrigatória" | DAN |
| Roraima | Hipotermia: aquecer peito e barriga | Aquecer peito, pescoço, cabeça e virilha; é emergência, pedir socorro | CDC |
| Roraima | Malária "em toda a Venezuela" abaixo de 1.700 m | "na Venezuela, abaixo de 1.700 m" | CDC |
| Roraima, Lengai, Karthala | Febre: médico no mesmo dia | Médico na hora, mesmo que tenha tomado o remédio | CDC, Yellow Book 2026 |
| Mont Blanc | "Com alerta alto, não vá" | Escala de 1 a 5; com 3 ou mais, não vá. No 3, uma pessoa já pode soltar a neve em muitas encostas | Serviços europeus de avalanche (fonte nova) |
| Fish River Canyon | Confusão era só "sinal de alerta" | Confusão ou desmaio é emergência: buscar socorro e não dar nada para beber | CDC, 2026 (fonte nova) |
| Fish River Canyon | 96 "retirados, parte de helicóptero" | 96 presos; todos saíram vivos, uns a pé, outros de helicóptero | AllAfrica |
| Montserrat | Tirava o aviso britânico sobre barcos | Mantém a regra do MVO (E e W só de dia, sem parar), diz que a zona V inclui parte do mar e que o Reino Unido fala em permissão | MVO, gov.uk |
| Montserrat | "O que mais mata" (sem fonte) | "O maior perigo" | redação |
| Sagarmatha | 18 mortes em 2015 | "pelo menos 18; algumas contagens passam de 20". O guia do Everest da WAS diz 22 | VOA; outras contagens vistas na busca |
| Makalu | Caminhante morto "em 2025" | Sem o ano: o relato saiu em novembro de 2025 e não diz quando foi | Kathmandu Post |
| Cotopaxi | Blocos de gelo caíram da parede | Uma pedra caiu da parede, quebrou a geleira e soltou o gelo | Primicias |
| Denali | "leia o boletim do dia" (nenhuma fonte aberta fala dele) | "veja a previsão do tempo" | bom senso |

Sem mudança: Huascarán, Kazbegi, Gasherbrum I.

## Conferido e certo
- **Mergulho:** 18 horas no mínimo depois de vários dias; bem mais com descompressão obrigatória; sinais de 15 minutos a 12 horas; telefone +1 919 684 9111. As 24 horas são conselho da WAS, mais seguro que o mínimo.
- **Câmara de Puerto Princesa:** citada pelo barco (17/08/2026) e por jornal (08/02/2025). Não achei prova de que funcione hoje; o guia diz isso.
- **Gases:** gás carbônico sem cor nem cheiro, que se junta em baixadas e pode matar (USGS); sinais e grupos de risco (CDC).
- **Malária:** Venezuela abaixo de 1.700 m, Tanzânia abaixo de 1.800 m, Comores no país todo.
- **Rio cheio:** não passar do joelho, soltar as fivelas da mochila, não cruzar descalço, esperar baixar (NPS).
- **Montserrat:** nível 1, zona V fechada, E e W só de dia (site do MVO, relatório de 11 a 18/12/2026). Rádio 88.3 e 95.5 e teste da sirene ao meio-dia (gov.uk).
- **Fish River:** abriu em 15/05, fechou em 21/06, reabriu em 17/07/2026.
- **Mont Blanc:** "matam todo ano" vem do folheto da Haute-Savoie, que já estava nas fontes do guia, e não do comunicado de 15/05/2023. O telefone de La Chamoniarde confere.
- Datas e números de Denali, Huascarán, Kazbek, Gasherbrum I, Barun e Thame batem com as fontes.

## Conferência por programa
- 56 itens: cada "antes" aparece uma única vez no corpo mais novo do repositório. O do Sagarmatha já inclui as mudanças de hoje.
- HTML bem fechado, links com forma válida, sem travessão longo, `atualizado-em` 26/12/2026 em todos. Mesma estrutura nas 4 línguas; os números só diferem na forma (10 h ou 10am, "trinta").
- Mapa v104: `regras_dos_guias.py --conferir` com os corpos novos deu IGUAL AOS GUIAS. Nenhuma frase do mapa muda.

## O que não deu para conferir
- As páginas foram lidas por ferramenta de resumo, muitas em cópia guardada. Não vi o CMS nem o site: o modo TESTE confirma os "antes".
- **Soufrière Hills:** o corpo do repositório é de 22/12, o mais antigo dos 14. É o que tem mais chance de falhar no TESTE.
- Só imprensa ou montanhismo, sem fonte oficial: avalanches do Makalu, do Gasherbrum e do Kazbek, e os acidentes do Cotopaxi.
- **Parón:** a notícia diz que o Inaigem a vê como a lagoa de maior risco do país. O texto diz menos ("entre as de risco muito alto") e ficou assim.
- Bom senso sem fonte própria, mantido por ser inofensivo: subir a encosta ao ouvir estrondo, não parar embaixo de paredões, não acampar no leito do rio.
- Tema claro e escuro: olhar uma página depois de gravar. Os cartões usam só classes que o guia já tem.
