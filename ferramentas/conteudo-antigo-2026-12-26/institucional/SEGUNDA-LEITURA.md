# Segunda leitura (26/12/2026)
Feita por quem não escreveu as trocas. Nada foi gravado nem publicado.

## Resultado
| O quê | Decisão |
|---|---|
| Fila `historico-a-revisao-2026-12-26.json` (12 itens-língua) | **PODE GRAVAR** |
| Fila `autores-a-revisao-2026-12-26.json` (6 itens-língua) | **PODE GRAVAR** |
| Conhecendo a WAS: pt, es, fr | **PODE GRAVAR** |
| O que fazemos: pt, es, fr | **PODE GRAVAR** |
| Quem somos: pt, en, es, fr | **PODE GRAVAR** |
| Onde estamos: en, es, fr | **PODE GRAVAR** |
| Newsletter: pt | **PODE GRAVAR** |
| `pt-blocos-antigos.json` | **NÃO**, até alguém confirmar que esses blocos aparecem na página |
| `formulario-newsletter.json` | **NÃO**, até ver se um script da página já traduz o formulário |
| `PROPOSTA-sete-cumes.json` | Bem escrita; espera o sim do Alberto |

No CMS: rodar o `gravar.py` em teste e a trava com o backup novo antes de gravar. As decisões acima valem para o texto lido em 26/12.

## O que corrigi nos dados
1. **Baleias, pt:** "baleias jubarte" virou "baleias-jubarte" no título, no nome curto e nos dois textos. O subtítulo e o resto do site já usavam o hífen. O endereço da página não muda.
2. **Mike O'Shea, es:** "Conozca" e "Haga clic" viraram "Conoce" e "Haz clic". O site trata o leitor por "tú".
3. **Vários fotógrafos, es:** "verifique" virou "verifica", pelo mesmo motivo.
4. **Conhecendo a WAS, aba Empresas, pt:** "participar de ações de voluntariado, projetos de conservação, e contribuir" virou "participar de ações de voluntariado e de projetos de conservação e contribuir". O sentido é o mesmo. As outras línguas já estavam certas.
5. **Blocos antigos, pt:** "Amanha Andrich" virou "Amanda Andrich", e "Zimbabwe" virou "Zimbábue", como no bloco novo.

Por causa do item 4, os nós com formatação passaram de 7 para 8.

## O que conferi
- Os textos inteiros dos 8 itens do Histórico, do Sete Cumes, dos 5 autores e das 5 páginas, nas 4 línguas. No `texto-html`, li por inteiro onde ele difere do texto principal e só as diferenças onde é quase igual.
- Nenhuma troca mudou fato, data, número ou nome de pessoa, nem criou promessa. "Consenso unânime" perdeu só a palavra repetida: o texto continua dizendo "por todos os especialistas".
- Etiquetas, links e negritos: iguais antes e depois em todos os campos e nós.
- Testes do CMS e das páginas: passaram. Trava com os backups das 12h27 e 12h30: PODE GRAVAR nas duas filas e na proposta.

## Sete Cumes (proposta)
Clara, no passado e igual nas 4 línguas. Dois pontos para o Alberto ou para quem gravar:
- "Já encerrada" (a campanha) é dedução pela data de 2017. Ninguém abriu a página da campanha.
- "Naquele ano" aparece duas vezes seguidas, nas 4 línguas. Não é erro. O recorde "o mais jovem indiano" segue em dúvida (pergunta 2).

## Aplicar o português: `paginas/APLICAR-PT.json`
- `sem_formatacao`: 17 nós, prontos para trocar o texto inteiro.
- `com_formatacao`: 8 nós. Trocar o nó inteiro apagaria negrito ou quebra de linha. Usar `por_partes`.
- Refazer: `monta_paginas.py` e depois `monta_aplicar_pt.py`.

## O que não conferi
- As páginas no ar, os temas claro e escuro e os links (não abri nada na internet).
- Se a ferramenta aceita os ids dos pedaços de texto, que vêm da árvore de 25/12.
- Se trocar o português mexe nas traduções. Começar por um nó só e reler as 4 línguas.
- Fatos e recordes dos textos e a grafia dos nomes de pessoas: seguem em `PERGUNTAS.md`.
- A página Contato (sem cópia nova) e a frase de SEO dos 43 países no modelo, da qual só li o texto.
