# Releitura humana dos 503 guias de destino (26/12/2026)

Regra do Alberto: "quaisquer que sejam as possibilidades de perigos e/ou riscos existentes, devemos avisar no guia". Nada aqui muda o site.

| Arquivo | O que é |
|---|---|
| `guias.csv` | A planilha: 503 guias, um por linha, do mais urgente ao menos |
| `FALTAM-AVISOS.md` | Guias em que falta aviso, por gravidade, e o que falta |
| `riscos.txt` | Riscos esperados e nível de cada guia, feitos à mão |
| `faltas.txt` | O resultado da leitura, feito à mão. É dele que sai o FALTAM-AVISOS |
| `corpos.py`, `auditoria.py`, `gerar.py` | Juntam os textos, procuram os avisos e geram os dois arquivos |

**O repositório é público.** Nome de leitor não entra aqui. As colunas Leitor, Data da leitura, Situação e Observações ficam vazias neste arquivo; preencher só na cópia particular do Alberto. Não rodar `gerar.py` por cima de uma planilha já preenchida.

**Para abrir:** o arquivo é UTF-8 com vírgulas. No Google Planilhas, usar Arquivo > Importar. No Excel, usar Dados > De Texto/CSV e escolher UTF-8.

## Prioridade
| | Critério | Guias |
|---|---|---|
| A | A atividade do lugar mata quando dá errado (montanha alta, geleira, mergulho fundo, cratera, enxurrada, calor extremo, animais grandes) ou há alerta de governo que pesa no lugar | 256 |
| B | Risco sério, mas comum (mar, trilha, calor, mosquito), ou alerta no país sem peso direto no lugar | 187 |
| C | Risco baixo (cidade, museu, caverna com passarela) | 60 |

- Entram em A: nível 2 ou 3 no `riscos.txt`; todo país no grau máximo do alerta do site; país com alerta em que conflito, crime ou minas estão entre os dois primeiros riscos do lugar; e 7 guias com alerta só da região (lista em `gerar.py`).
- Dentro de cada letra, a ordem soma o nível de risco, o alerta e o aviso que falta. Por isso os casos graves do FALTAM-AVISOS vêm no começo.
- O nível é julgamento de uma pessoa só, sem fonte aberta. Pode ser corrigido no `riscos.txt`.
- A tem mais da metade dos guias. Se for muito para começar, seguir a coluna Ordem.

## Colunas
- **Alerta de viagem:** "sim" em 115 guias. É o que está em `v1/alerta/alertas.json` de 26/12/2026 (só avisos de governo, não epidemia nem terremoto), mais os 7 regionais. "Não" quer dizer que o país não está nessa lista, não que o lugar seja seguro.
- **Última conferência de segurança:** a data escrita no próprio guia. Em 255 guias só existe a data geral das informações práticas, marcada "(geral do guia)". `port-lockroy` e `vernadsky-station` não têm data nenhuma. É a data que a página diz; não refiz a conferência.
- **Principais riscos:** até 12 palavras, do mais grave ao menos. São os riscos do lugar, não os avisos que o guia já tem.

## Conferência
- 503 linhas, nenhuma repetida. Os endereços são os mesmos do índice da busca e do arquivo de guias do Mapa da aventura (503 e 503).
- **Atlas da Home, só em parte:** a lista inteira dele vem ao vivo do Worker (`/v1/cms/destinos-home-1.json`) e não está no repositório. Os 256 guias escritos dentro de `destinos-atlas-1.0.40.js` estão todos na planilha.
- Textos: cópias do CMS no repositório, somadas às filas gravadas depois. A fila `kgari-2026-12-30` ainda não vale e ficou fora.
- O site não foi aberto. Só o português foi lido.
