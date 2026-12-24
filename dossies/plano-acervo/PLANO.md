# Plano do acervo da WAS (24/12/2026, refeito depois da decisão do Alberto das 07h37)

**Decisão que manda:** as metas de quantidade são secundárias. Primeiro a satisfação, o bem-estar e a segurança de quem usa o site, sem risco com o Google nem com aviso de segurança errado.

**Em resumo**
1. Abrir em 31/12 com o que está no ar, relido. Nenhuma página nova é necessária para abrir.
2. Até lá, o trabalho é reler: 212 dos 481 guias lidos por programa não citam aviso oficial dos Estados Unidos nem do Reino Unido. Ordem e critérios em `releitura.md`.
3. Página nova: no máximo um lote pequeno por dia, conferido por quem não escreveu. Até 31/12, recomendo zero.
4. O crescimento vem em 2027, em ritmo constante. As listas estão nesta pasta.
5. No teaser, números verdadeiros, sem alvo: "mais de 480 destinos, 240 exploradores, 480 livros, 580 fotos em galerias e 300 rotas". Refazer a conta no dia.

## 1. Como cada tipo entra no site
Tamanhos medidos nos arquivos do repositório, somando as 4 línguas.

| Tipo | Hoje | Tamanho por item | Escrito e julgado por alguém | Dá para automatizar | Gargalo |
|---|---|---|---|---|---|
| Destino | 482 no índice (24/12) | 52 a 68 KB no `e*.py` | pesquisa, avisos, preços, texto, escolha da foto e dos pinos | fotos leves, montagem do corpo, dados estruturados, filas, atlas, alerta | conferir segurança e preço em página oficial |
| Explorador | 246 | 27 a 62 KB no perfil | vida, o que é certo e o que se discute, linha do tempo, mapa, foto e licença | corpo, SVG, mini mapa | fontes e retrato livre |
| Livro | 486 | cerca de 2 KB a 4 KB (estimativa pelos geradores) | por que ler, análise, ano e edição certos | dígito do ISBN, card, ligação com perfis | conferir a edição e não escrever sobre livro que ninguém leu |
| Foto e galeria | 589 fotos (número do pedido), 30 galerias | cerca de 1 KB por foto | olhar a foto, legenda, licença | versões leves, criação dos itens | olhar e conferir licença uma a uma |
| Rota | 301 | cerca de 10 KB, espalhados em vários arquivos | paradas, datas, trechos sem prova, texto | quilometragem, caixa, linha do tempo e globo | datas e pontos com fonte livre |

**Campos obrigatórios**
- **Destino** (`e*.py`, modelo e191 ou e83 quando mandam não viajar): slug, país, ponto, continente, foto com autor, licença e página, pinos e caixa do mapa, meses e legenda, fontes, corpo, resumo, título e descrição de busca. Entra pela receita `ferramentas/destinos/lote/LEIA.md`.
- **Explorador** (`ferramentas/exploradores/perfis/*.py`, `build.py`): nome, datas, ofício, categoria (11), abertura, seções, certezas e dúvidas, feitos, linha do tempo, legado, `mapa.spec`, fotos com crédito.
- **Livro** (coleção Indicações de literatura): nome, autor, ano, estante (8), por que ler, análise, idiomas, atividades, foto do card com crédito (nunca a capa), ordem, exploradores ligados.
- **Foto e galeria:** galeria com slug, tipo, capa em três formatos; cada foto com assunto, legenda, licença, crédito e link, nas 4 línguas, e ordem.
- **Rota** (`mapa-rotas.json`, `rotas-indice.json`, `mapa-paradas.json`, `rotas-paradas.json`, linha do tempo): id, categoria, nomes, período, quem, texto, dados, traçado e paradas. Depois `rotas_derivados.py` e `globo_tempo.py`.

**Nunca automatizar:** nível de aviso, vacina, visto, altitude, telefone, preço, legenda de foto, data histórica e tradução sem releitura.

**O que o ritmo passado ensina.** O Andamento da conta 2 mostra cerca de 105 guias (e158 a e262) entre 14h22 e 22h22 de 23/12, com até 4 assistentes: uns 13 por hora. Escrever depressa é possível. Mas quase todos trazem "sem confirmar", muitas páginas oficiais foram lidas em cópia guardada, e o mapa não foi olhado. **O limite é conferir, não escrever.**

## 2. Limites técnicos
### Itens do CMS
- O plano atual do Webflow, Premium, inclui **20.000 itens, 40 coleções e 50 GB por mês**: https://help.webflow.com/hc/en-us/articles/51059955082387 e https://webflow.com/pricing
- O plano deste site é dedução minha: 50 GB, e já passa de 2.000 itens. Confirmar no painel, em Site settings > Plans.
- **As línguas contam? A documentação oficial que li não responde.** Ela diz que cada língua tem o seu próprio conjunto de itens (https://help.webflow.com/hc/en-us/articles/33961252209171-Localize-Collection-content). E, no limite de 100 por pedido da API, um item em três línguas vale três (https://developers.webflow.com/data/v2.0.0/docs/working-with-the-cms/create-items). Isso é outro limite, não o do plano. **Perguntar ao suporte** antes de crescer; rascunhos e arquivados também.

| Conta (aproximada, sem rascunhos) | Itens | × 4 línguas |
|---|---|---|
| Hoje: páginas de coleções no índice, fora da busca, e 589 fotos | cerca de 2.540 | cerca de 10.150 |
| Com as metas antigas (1.000, 400, 1.000, 2.000 fotos) | cerca de 5.190 | cerca de **20.700** |
| Metas antigas, com as fotos novas fora do CMS | cerca de 3.770 | cerca de 15.100 |

Se as línguas não contam, cabe com folga. **Se contam, as metas antigas estouram o plano**; com as fotos novas no Worker, cabem.

### Outros
- **Cloudflare:** até 100.000 arquivos no plano pago e 20.000 no gratuito (https://developers.cloudflare.com/workers/platform/limits/). Hoje são cerca de 18.800, no Workers Paid. Há espaço, mas o plano pago não pode cair.
- **Listas do Webflow mostram 100 itens.** Antes de crescer, testar a página dos exploradores (era lista de 100 mais 100, e já são 246), as estantes e os cards de categoria.
- **Dados que o visitante baixa:** o índice da busca tem 2,5 MB, as rotas 1,1 MB e 0,9 MB (sem compressão). Crescem com cada item. Dividir por língua ou tipo antes de dobrar o acervo.

### Tráfego do Webflow
- Dezembro está em 264,69 GB para 50 GB. Um mês acima não é cobrado; **dois seguidos sobem o plano sozinho** (https://help.webflow.com/hc/en-us/articles/42067001590163). O ciclo de 4/1 a 3/2 decide.
- Um guia pesa cerca de 12 KB transferidos. Mil páginas novas em 4 línguas dariam perto de 50 MB por leitura completa. **Conta minha:** 30 leituras por mês, de vários robôs, somam cerca de 1,5 GB. O peso está nos robôs e nas publicações, não na página em si.
- Agrupar as correções e publicar uma ou duas vezes por dia. Exceção: erro que pode ferir alguém sai na hora.

### Google
- **Conteúdo em escala** é criar muitas páginas principalmente para mexer na posição da busca, sem ajudar quem lê, feitas por IA ou não. A pena possível é cair ou sair dos resultados: https://developers.google.com/search/docs/essentials/spam-policies
- O Google pede conferir à mão o que a IA escreve, inclusive título, descrição, dados estruturados e texto alternativo, e sugere contar como o conteúdo foi feito: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- Segurança e saúde recebem exigência maior. São sinais ruins: muito conteúdo sobre muitos temas, automação extensa, resumir os outros sem acrescentar, e mudar a data sem mudar o texto: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- **Respondendo ao Alberto:** o Google não publica um número seguro de páginas por dia. O risco não é a velocidade sozinha; é página sem valor próprio. Fomos rápido, e por isso a conferência vem agora. Ninguém pode garantir risco zero.

**O que recomendo pôr no site:** uma página "Como fazemos" (quem escreve, que usamos IA, quem confere, como avisar um erro) e, em cada guia relido, a data da conferência com as fontes. Só com a conferência feita de verdade.

## 3. Listas para 2027
Menores e com mais cuidado: `destinos.md` (50), `exploradores.md` (30), `livros.md` (50), `galerias.md` (20), `rotas.md` (50). Cada uma diz o que foi conferido e o que não foi.

## 4. Trabalho de 24/12 à noite até 30/12
**Não há alvo de quantidade.** A ordem importa; o que não couber continua em janeiro. Se um dia render menos, a fila anda, não se corre.

**Quem faz o quê** (2 contas, até 4 assistentes cada)
- Em cada conta: 2 assistentes conferem na fonte e 2 conferem o trabalho dos outros. Ninguém confere o que escreveu.
- As contas trocam: a conta 1 revê o que a conta 2 corrigiu, e o contrário.
- A conta 2 só prepara arquivos. **Gravar no CMS, dar push e publicar é só da conta 1.**
- Lote de 5 guias por assistente. Acabou, passa ao revisor. Dúvida que envolve ferimento, doença ou mar: decide a conversa principal.

| Quando | Conta 1 | Conta 2 |
|---|---|---|
| 24/12, noite | Aplicar `correcoes-lote11.md`, se faltar algo. Os "primeiros, um a um" de `releitura.md`: Irã, Congo, Etiópia, Egito e Jordânia | Terminar o que já começou (e292 a e307) e **guardar sem publicar**. Depois, vacina de febre amarela: os 10 guias |
| 25/12 | Rever as correções da conta 2; Paquistão e Nepal | Grupo A: África |
| 26/12 | Grupo A: Ásia e Américas; rever a África. Print do tráfego | Grupo A: o que sobrar; rever Paquistão e Nepal |
| 27/12 | Mar e mergulho; telefones de emergência com fonte única | Vulcões e altitude (grupo B) |
| 28/12 | Páginas fracas da parte 5; vistos e documentos | Resto do grupo B; conferir as 4 línguas dos corrigidos |
| 29/12 | Teste geral: 4 línguas, 2 temas, celular e computador (CHECKLIST) | Grupo C, começando por parques com bicho, água ou neve |
| 30/12 | **Congelar.** Reabrir os avisos de maior risco. Só entra correção de erro | Reabrir a outra metade; anotar o que mudou |
| 31/12, manhã | Últimos avisos; última publicação à tarde, como já combinado | De prontidão para conferir |

**Se um guia do grupo A não for conferido até 30/12:** pôr no começo uma frase simples, com ligação para as duas páginas oficiais, dizendo que o aviso ainda está em conferência. Se o lugar tiver risco sério e nada puder ser confirmado, voltar para rascunho. Voltar para rascunho é decisão do Alberto.

**Lote novo, só depois de 31/12:** até 5 guias num dia, e só se o grupo A estiver pronto. Os 20 guias de e288 a e307 são os primeiros da fila. Um guia só sai com as 8 conferências de `releitura.md`, foto e mapa olhados, e aprovação de quem não escreveu.

**Honestidade sobre o que cabe:** o grupo A tem 83 guias, e espero que caiba até 30/12. O grupo B (49) talvez. O grupo C (80) provavelmente entra em janeiro. É estimativa: não há medição de uma releitura completa com segunda pessoa. Medir no dia 25 e refazer a conta.

## 5. Páginas mais fracas ou parecidas
Medido por programa nos textos em português. Quem decide juntar, tirar ou esconder é o Alberto. Nada foi mudado.

### Melhorar
| Página | Por quê | O que fazer |
|---|---|---|
| broad-peak e gasherbrum-i | Os mais parecidos do site: mais da metade do texto distintivo é comum | Separar o que é de cada montanha; pôr a parte do Baltoro num só lugar, com ligação |
| Guias russos (altai, lena-pillars, kizhi, kamchatka, putorana) | 23% a 25% em comum, em boa parte o bloco de avisos | Aceitável por segurança; encurtar o bloco e pôr mais do lugar |
| cape-chelyuskin e northeast-passage; vernadsky e port-lockroy | 20% em comum | Dar a cada um a sua história |
| cho-oyu, lhotse, makalu, dhaulagiri | 13% a 16% em comum | Trocar trechos gerais por fatos da montanha |
| marajo-island, abuko, loango, odzala-kokoua, vallee-de-mai, ganvie, lake-assal, outamba-kilimi, tai, mlilwane, djoudj, kola-superdeep-borehole | Os mais curtos: 900 a 940 palavras (a mediana é 1.587) | Curto não é ruim; ver se respondem reserva, custo, época e segurança |
| salar-de-uyuni, chimborazo, la-rinconada, dead-sea, lake-baikal | Só 2 a 4 ligações externas distintas | Pôr fontes |
| mungo-park, alexandra-david-neel, joshua-slocum, aurel-stein, xuanzang | Os perfis mais curtos, de gente de muita procura | Ampliar com fonte |
| Rotas e caminhos (/world/routes-and-trails) | A descrição diz "mais de 130 rotas"; são 301 no mapa | Corrigir ou tirar o número |
| Expedições históricas (/world/historic-expeditions) | A descrição diz "doze expedições"; o índice tem 40 | Corrigir |
| 27 livros sem descrição ou com menos de 70 letras | Aparecem mal na busca | Escrever uma frase própria |

### Juntar ou manter
- **Duplas de exploradores** (Mallory e Irvine 45%, Susi e Chuma 44%, Herzog e Lachenal 39%, Harila e Tenjen 38% e outras): a repetição é a regra do Alberto de 16/12, cada um com a sua página. **Manter**, encurtando a parte comum e aumentando a vida de cada um.
- Não achei par de destinos que deva virar uma página só. Se broad-peak e gasherbrum-i continuarem iguais depois de reescritos, juntar.
- A mesma história em duas seções: conferir sempre em /mishaps e /survivors antes de publicar.

### Tirar da busca do Google, sem apagar (noindex)
| Páginas | Por quê | Recomendo |
|---|---|---|
| 158 fichas de /staff sem descrição | Páginas quase vazias, em 4 línguas; são de pessoas | noindex até terem texto. Rever também se cada pessoa quer a ficha pública |
| 16 de /historico-de-atividades com descrição curta | Notas de eventos | Melhorar as que contam algo; noindex nas outras |
| 12 de /parceiros-institucionais | Descrição curta | noindex ou uma frase para cada |
| /departamentos, /especialidades-do-staff, /temas (164) | Listas; já estão fora da nossa busca | Ver se também estão fora do Google |
| 42 textos de /conteudo-geral e /historias | Só têm português no índice | Não oferecer EN, ES e FR ao Google até haver tradução. **O texto em português fica:** é experiência própria, o que o site tem de mais raro |

**Defeito achado de passagem:** nas fichas de /staff, o índice da busca guarda um pedaço de código (`'+esc(n)+'`) no lugar do nome. Conferir como aparece na busca do site.

## 6. Ritmo proposto para 2027
| Tipo | Por semana | Antes de entrar |
|---|---|---|
| Destinos | 3 a 5 | 8 conferências, outra pessoa ou assistente aprova |
| Exploradores | 1 | três fontes boas, licença do retrato lida |
| Livros | 2 ou 3 | edição conferida na editora ou biblioteca |
| Rotas | 1 ou 2, começando pelas 21 do lote 3 | duas fontes por data, pontos livres |
| Galerias | 1 a cada duas semanas | 20 fotos aprovadas antes de começar |
| **Releitura** | **pelo menos o dobro dos guias novos** | risco alto todo mês; o resto uma vez por ano |

Nesse passo, mil destinos levam de dois a três anos. Está certo assim. **Só aumentar** se a releitura estiver em dia, o Search Console não mostrar queda nem aviso, e o tráfego do Webflow ficar abaixo de 50 GB.

O que mostra se está bom: erros avisados pelos leitores e tempo até corrigir; guias de risco com conferência em dia; páginas indexadas e visitas vindas da busca. Não o total de páginas.

## 7. O que falta saber
1. Plano do Webflow e uso de itens, no painel; e a resposta do suporte sobre as línguas.
2. Search Console: páginas excluídas e avisos. Não tive acesso.
3. Procura real por destino. A ordem da lista é julgamento.
4. As páginas ao vivo. Trabalhei só com os arquivos do repositório.
