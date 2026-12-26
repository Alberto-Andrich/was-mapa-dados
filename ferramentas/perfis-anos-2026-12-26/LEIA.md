# Anos de nascimento: Beto Pandiani (1957) e Flávio Leão (1947), 26/12/2026

Informado pelo Alberto. No site e no repositório entra só o ano. Nada foi gravado no CMS nem publicado.

## Arquivos
| Arquivo | O que é |
|---|---|
| `perfis-anos-2026-12-26.json` | Fila do CMS com trava: 8 itens (2 perfis, 4 línguas), 24 trocas no corpo |
| `gerar_fila.py` | Gera a fila e confere cada "antes" (uma única vez) |
| `aplicar_dados.py` | Dados do mapa. Sem opção: cópias em `saida/`. Com `--valer`: muda `nascimentos.json` e `fichas/fichas.json` |
| `saida/` | Cópias prontas, mais o cartão da categoria e a base nova |

## Onde o ano aparece
| Lugar | Beto Pandiani | Flávio Leão |
|---|---|---|
| Perfil em Grandes exploradores | Sem ano e sem cidade. A fila põe a linha "Nascimento: 1957, Santos (SP)", o item de 1957 na linha do tempo e o dado do Google | 1947 já está certo na ficha, no texto, na linha do tempo e no dado do Google |
| Cartão (campo `kicker-do-card`) | Dizia "velejador brasileiro". Passa a "nascido em 1957", como nos outros | Já diz "nascido em 1947" |
| Mapa dos exploradores | Só "Brasil", sem ponto e sem ano. Passa a Santos, com ponto e 1957 | Certo |
| Categoria Oceanos (`v1/exploradores/cat-5`) | Cartão antigo. Pronto em `saida/oceanos-e-navegacao.json` | Certo (Desertos) |
| Perfil de aventureiro da WAS | Não traz ano nem idade. Nada a mudar | Não achei perfil dele |

Não há "tem X anos" nem "nascimento a confirmar" nos perfis dos dois.

**Santos** não foi inventada: o Alberto disse em 24/12 às 18h53 (`dossies/PENDENTES-ALBERTO.md`). Estava como FEITA em `DECISOES-ALBERTO.md`, mas não aparece no perfil, no mapa nem nas cópias. O ponto é o centro da cidade, o mesmo já usado para Bartolomeu de Gusmão.

## Os anos batem com o texto?
**Flávio, conflito.** O perfil diz que ele "tinha 65 anos" na partida, em 15/6/2011. Quem nasceu em 1947 tinha 63 ou 64. O perfil dizia "segundo ele mesmo conta", então o livro pode repetir isso; não tenho o livro para conferir.
- Partida: a idade sai e entra "nascido em 1947".
- Chegada, em 25/5/2012: 65 anos é possível com 1947. Por isso a idade ficou, mas só ligada à chegada ("completou aos 65 anos"), no cartão, na descrição e no dado do Google. É idade numa data passada e não envelhece.
- "Perto dos 50 anos" em 1995: tinha 47 ou 48. Bate.

**Beto, sem conflito no nosso texto**, que não traz idades. Na imprensa:
- [IstoÉ, 11/3/2022](https://istoe.com.br/velejador-vai-do-alasca-a-groenlandia-para-filmar-os-efeitos-do-aquecimento-global): 64 anos. Bate.
- [Motonline, 3/2/2004](https://motonline.com.br/noticia/iatismo-pandiani-treina-na-rota-do-aco-com-hobbie-cat/): "santista, de 45 anos". Com 1957 seriam 46 ou 47. Diferença pequena; vale o que o Alberto informou.

## Como aplicar
1. Copiar `perfis-anos-2026-12-26.json` para `ferramentas/cms/fila/` e rodar `cms-gravar` em **teste**, depois em **gravar**. Se o corpo atual não bater, nada é gravado.
2. `python3 ferramentas/perfis-anos-2026-12-26/aplicar_dados.py --valer`, depois `gerar_exploradores.py --conferir` e a rotina "Mapa: exploradores". Fazer depois do passo 1, porque o cartão do mapa lê o CMS.
3. Categoria: `cat-5` já está publicada e não se edita. Na próxima pasta (`cat-6` e `catgaleria` nova), usar `saida/oceanos-e-navegacao.json` e partir de `saida/base-2026-12-26-anos.json`.
4. Refazer o índice de busca e as sugestões, que copiam a descrição do Flávio.

Desfazer: gravar de volta o backup que o `cms-gravar` cria; nos dados do mapa, voltar os dois arquivos.

## Falta (fora da fila)
- **Livro Diamante** (`/indicacoes-de-literatura/diamante-a-historia-de-um-caminho`): a descrição diz "a pé, aos 65 anos". Não há cópia do item no repositório, então não deu para travar. Ler no CMS e trocar "O diário de quase mil quilômetros a pé, aos 65 anos, de Ouro Branco..." por "O diário de quase mil quilômetros a pé, de Ouro Branco..., em 29 etapas, concluídas aos 65 anos.". O mesmo em en, es e fr.
- **Dois infográficos do Flávio** trazem "aos 65 anos" na imagem: "Perto de mil quilômetros em 29 etapas" e "Quatro caminhadas, quatro livros". Vi os dois em português; en, es e fr não foram abertos. O segundo ainda mostra "740 km até Lisboa", e o texto já diz 540.

## Conferido
- Os 24 "antes" existem uma única vez na cópia mais nova dos corpos (22/12, antes da otimização de imagens daquele dia; os trechos não incluem imagens). O teste do `cms-gravar` confirma contra o texto no ar.
- O dado do Google continua válido depois das trocas; as descrições têm até 160 caracteres.
- `nascimentos.json` novo: 303 registros, nenhum erro. O gerador do mapa, rodado numa pasta temporária, põe Beto em Santos com 1957 nas 4 línguas.

**Não conferido:** páginas no ar, nos temas claro e escuro. As linhas novas usam as mesmas classes das que já existem.
