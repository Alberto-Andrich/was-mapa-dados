# Quatro guias do Ártico russo sem viagem (27/12/2026)
Decisão do Alberto (27/12, 17h12): em **murmansk, northeast-passage, wrangel-island e cape-chelyuskin**, tirar roteiro, "como chegar" e custos, e só contar o lugar, no modelo de Yamal, nas 4 línguas. O "não viaje" fica no começo. Nada foi gravado nem publicado por este trabalho.

## 1. Ordem
1. **Primeiro a `seguranca-A-1.json`** (o histórico do repositório mostra a gravação às 17h25 de 27/12). Sem ela, a trava recusa estas filas (testado).
2. Enviar ao GitHub e rodar: `bash ferramentas/cms/trava-e-grava.sh artico-russo-murmansk.json artico-russo-northeast-passage.json artico-russo-wrangel-island.json artico-russo-cape-chelyuskin.json`. As quatro não dependem uma da outra.
3. Publicar só o espelho e olhar, nos dois temas e no celular: `/destinations/murmansk`, `/en/destinations/northeast-passage`, `/es/destinations/wrangel-island`, `/fr/destinations/cape-chelyuskin`. Ver a coluna de fotos em Natureza e o mapa. **Eu não vi as páginas na tela.**
4. Rodar "Mapa: guias" (cartão, aviso e legendas das fotos) e a Busca (descrição).

Cada fila tem 4 itens (pt, en, es, fr). O corpo vai em 3 trocas grandes, e o `gravar.py` só grava se cada "antes" existir uma vez. O `confere_trava.py` confere ainda a soma do texto inteiro.

## 2. Teste
- `monta.py confere`: refaz as filas e compara com as gravadas.
- `confere.py`: fotos, menu, etiquetas, ligações, dados do Google e palavras de viagem que sobraram.
- `teste_gravar.py`: o `gravar.py` de verdade contra um CMS de mentira (fora de ordem, em ordem, repetido, desfeito).

Hoje: tudo certo nos três. Para mudar uma frase: `textos.py`, depois `monta.py`.

## 3. Desfazer
`python3 -B desfaz.py murmansk` (ou os outros slugs) cria `artico-russo-<slug>-DESFAZER.json`, com trava. Volta o texto que a A-1 deixou, inteiro em `antes-completo.json.gz`.

## 4. O que muda na página
| Parte | Como fica |
|---|---|
| Aviso curto no começo | igual ao da A-1 |
| Situação atual (nova, como em Yamal) | o aviso comprido da A-1, as regras do lugar e a caixa com as datas: EUA 29/12/2025, Reino Unido 1/12/2026, Canadá 19/11/2026 |
| O que fazer | virou "O que torna este lugar único": mesmos 9 cartões e fotos, sem "visite", "navegue", "mergulhe" |
| Rotas, Melhor época, Como chegar, Custos, Dicas de segurança | saem |
| Natureza | ganha "O ano em...", com o clima que estava em Melhor época, e a foto que estava em Como chegar |
| História e linha do tempo | mais longas |
| Caixa de fatos | saem acesso, temporada e regras |
| Mapa | fica; mudam 2 pontos: Montes Khibiny (trilhas, esqui) e Khatanga (voos ao cabo) |
| Por perto, Parecidos | ficam; 11 cartões ganham ligação para guias que já existem |
| Galeria | fica igual |
| Dados para o Google | "atração turística" vira "lugar" (Murmansk, "cidade"); sai o público-alvo; não havia perguntas e respostas |
| CMS | `resumo` (mais uma frase com o aviso), `descricao-seo` nova, `atualizado-em` |

O CMS desses guias não tem campo de custo, dificuldade, época ou tempo de viagem.

**Erros antigos corrigidos:**
- Os náufragos do Karluk ficaram quase seis meses na ilha; a linha do tempo dizia nove.
- Murmansk fica a cerca de 100 km da fronteira com a Noruega; dizia 200.
- Os mamutes de Wrangel: saiu "500 a mil animais"; entrou o estudo de 2024 (no máximo oito no começo, 200 a 300 depois).
- Em espanhol, Wrangel chamava a Passagem Nordeste por outro nome.

## 5. Fatos novos e fontes (busca de 27/12/2026; as fontes foram lidas só no resumo da busca, e a página diz isso)
| Página | Fato | Fonte |
|---|---|---|
| murmansk | fundação em 4/10/1916, nome antigo, três quartos dos prédios destruídos | Biblioteca Presidencial da Rússia |
| murmansk | ataque de 18/6/1942 | Store norske leksikon |
| murmansk | Arktika no Polo Norte, 1977 | Sociedade Geográfica Russa |
| murmansk | sámi, Lovozero, menos de 2 mil pessoas | DOBES; Lukas Allemann |
| northeast-passage | Brusilov, 1912 | Wikipedia |
| northeast-passage | Taimyr e Vaigach, 1914-1915 | Woods Hole |
| northeast-passage | Sibiryakov, 1932; Chelyuskin, 1934 | Wikipedia; Hidden Europe |
| northeast-passage | Amundsen, 1918-1920 | página da WAS |
| wrangel-island | DNA dos mamutes | Cell Press, 27/6/2024 |
| wrangel-island | colônia de 1926 e famílias yupik; vila deserta em 2003 | Études/Inuit/Studies; Wikipedia |
| wrangel-island | obras militares desde 2015 | One Earth |
| wrangel-island | Karluk e Ada Blackjack | páginas da WAS |
| cape-chelyuskin | Severnaya Zemlya, 1913 | Biblioteca Presidencial da Rússia |
| cape-chelyuskin | Tessem e Knutsen, 1919 | William Barr, revista Arctic; Wikipedia |
| cape-chelyuskin | nganasans, cerca de 700 | Wikipedia |

## 6. Quem ainda cita as quatro páginas
| Onde | Situação |
|---|---|
| "Aonde ir em cada mês" (`v1/quando/meses-3-*`) | já não traz nenhuma; estão na lista FORA de `coleta.py` |
| `v1/quando/meses-2-*` | trazia as quatro; versão antiga, sem uso no `quando-1.0.1.js` |
| Atlas da home, calculadoras, plano, calendário | nenhuma |
| `v1/mapa-aventura/guias/guias-1-*` e `fotos/` | marcadas "não viaje", com texto antigo; a rotina "Mapa: guias" refaz |
| `v1/busca/indice.json` | descrição antiga ("como chegar"); a rotina da Busca refaz |
| `v1/guias/mais-*-1.json` | Wrangel na lista do Patrimônio Mundial: é lista de guias, pode ficar |
| Recordes, Neste dia, linha do tempo, globo, rotas, exploradores | só história |
| `mini-mapa-destinos-v93.js` e `mini-mapa-v150.js` | guardam o texto velho de Khatanga ("voos ao cabo"), que não aparece: vale o da página. Limpar na próxima versão |

Nenhum arquivo de `v1/` precisa de versão nova.

## 7. Para decidir
1. **lake-baikal e kola-superdeep-borehole** são os únicos outros guias da Rússia que ainda têm Quando ir, Como chegar e Custos. Passar ao mesmo modelo?
2. `v1/fichas/RU.json`: a ficha do Parque Khibiny sugere esqui e trilhas. Vale para todas as fichas de parques russos; não mexi.
