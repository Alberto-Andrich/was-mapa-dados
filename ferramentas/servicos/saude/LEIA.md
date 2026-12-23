# Saúde do viajante: dados por país (conferido em 23/12/2026)

Arquivos desta parte: `paises.json`, `vacinas.json`, `divergencias.json`, `fonte_cdc.py`, `fonte_oms.py`, `observacoes.py`, `gerar.py`, `validar.py`.
Refazer: `python3 gerar.py && python3 validar.py` (sem rede). (`LEIA-pagina.md` e os demais arquivos são da página.)

## Fontes
| Fonte | Data dela | Como foi lida |
|---|---|---|
| CDC Yellow Book 2026, tabela febre amarela e malária por país | base de 23/04/2025; blocos revistos até 17/11/2026 (Panamá) | texto integral, no navegador, opção "Show All Countries" |
| OMS, International Travel and Health, Anexo 1 | 18/11/2022, revisto em 03/01/2023 (a mais recente que o site da OMS mostra) | cópia do Instituto Pasteur, por leitor automático (WebFetch) |
| CDC Yellow Book 2026, capítulos encefalite japonesa, meningocócica, encefalite por carrapato, febre amarela | 2025 | por leitor automático |
| OMS, Malaria fact sheet | dez/2026 | trecho da busca |
| Base do repo `v1/burocracia/v2` (TravelRequirements.info, CC BY 4.0) | out/2026 | avisos nacionais; Uganda e Benin reabertos na fonte em 23/12/2026 |

## Regras
- `fa_risco`: lista da OMS. `parte` = risco só em parte do país. `false` = a OMS não aponta risco; não quer dizer que a vacina seja dispensada na entrada.
- `fa_exige`: tabela da CDC. `todos` na Guiné vale para o aeroporto de Conacri (ver `obs`).
- `fa_idade` e `fa_transito_h`: se CDC e OMS diferem, vale o valor mais exigente. As diferenças estão em `divergencias.json`.
- **`fa_transito_h`: 0 = qualquer trânsito, mesmo curto, conta. null = a fonte não cita trânsito. Não confundir os dois no código.**
- `malaria`: `sim` = todo o país; `parte` = algumas áreas, mesmo com casos raros; `nao` = sem transmissão segundo a CDC.
- `vacinas`: lista COMPLETA da CDC para o destino, ou null. **null não quer dizer "nenhuma vacina".**
- `vacinas_parcial` (campo a mais, fora do esquema pedido): vacinas que os capítulos da CDC ligam àquele país. Nunca apresentar como lista completa. Valem para alguns viajantes (estadia longa, área rural, estação seca, peregrinos).

## Lacunas
- `vacinas` só existe para Israel e Palestina (cópia sem data da página da CDC). As páginas de destino `wwwnc.cdc.gov/travel` proíbem leitura automática (robots), e isso não foi contornado. Hepatite A, tifoide, raiva e hepatite B por país só aparecem lá ou em mapas de imagem.
- Palestina: a tabela da CDC não a cita; febre amarela e malária null. Síria: malária null (a CDC escreve "N/A"). Geórgia do Sul: exigência não declarada. Wallis e Futuna: só na OMS, malária null.
- A lista de países da OMS (2022) cita exigência de vacina contra a pólio também em Brunei, Egito, Geórgia, Maldivas, Catar, Filipinas, Índia e São Cristóvão e Névis. Ficou fora de `obs`: é antiga e não foi conferida em fonte atual.
- Capítulo de encefalite japonesa: fora da lista Rússia e Singapura (vacina não rotineira) e Paquistão (risco "unknown"). Carrapato: fora os países de situação "unclear".

## Para revisar à mão (fontes oficiais em conflito)
Uganda, Benin, Bolívia, Colômbia, Equador, Chade, Guiné Equatorial, Libéria, Nigéria, São Cristóvão e Névis, Ilhas Marshall (ver `obs`); Iraque e Jordânia (a CDC cita exigência, a lista da OMS não).

Nenhuma dose, remédio ou esquema de profilaxia entra nestes arquivos: `validar.py` barra os termos.
Revisão: mensal para febre amarela e malária. Para atualizar, corrigir `fonte_*.py` e `observacoes.py` e rodar de novo.
