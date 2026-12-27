# Correções soltas do conteúdo antigo (26/12/2026, noite)
**Nada foi gravado nem publicado.** Tarefa: parte F de `dossies/RELATORIO-PENDENCIAS-2026-12-26-2020.md`.

## Filas (`ferramentas/cms/fila/`), nesta ordem
Cada uma é independente das outras. As 6 têm 4 itens cada (24 ao todo).
| Fila | O que muda | Línguas | Segunda leitura |
|---|---|---|---|
| `conteudo-solto-1-aman-hashtag` | `tags`: #WaldemarNiclewicz vira #WaldemarNiclevicz | 4 | não precisa |
| `conteudo-solto-2-palhares-textos-antigos` | `texto-de-apresentacao` e `-rtf`, reescritos a partir do perfil de hoje | 4 | rápida |
| `conteudo-solto-3-palhares-foto` | `corpo`: a foto das ruínas sai de "O fundo do mar" e vai para "Aventuras em terra", com alt e legenda certos | 4 | rápida |
| `conteudo-solto-4-livros-autores` | `autor-es`: Niède Guidon (en, es, fr) e Una Isi Kayawa (fr) | en, es, fr | não precisa |
| `conteudo-solto-5-puncak-jaya` | `corpo` e `atualizado-em`: capacete, queda de pedra, grau da rota | 4 | **obrigatória** |
| `conteudo-solto-6-ometepe` | `corpo`: detenção indevida, política, táxi | 4 | **obrigatória** |

**Gravar:** `gravar.py` em teste; `python3 ferramentas/uma-foto/confere_trava.py <fila> <cópia do teste>`; só com PODE GRAVAR, `gravar.py` em gravar. Depois, ver no espelho (claro e escuro). **Refazer as filas:** `python3 -B monta.py`. **Testar:** `python3 -B testes.py`. **Desfazer:** gravar de volta a cópia feita pelo `gravar.py`.

## 1. Reportagem Muralhas
A página é fixa, fora do CMS, e o texto não está no repositório. Tabela para a conversa principal: **`MURALHAS.md`** (7 castelos, 4 línguas, onde procurar, fontes e avisos de viagem). O "antes" é o da ficha antiga do mapa, que nasceu da reportagem: pode não ser igual, então trocar só o dado errado.

## 2. AMAN
Só faltava a hashtag; o nome no texto já foi acertado pelo lote 9.

## 3. Marcos Palhares
- **Textos antigos:** diziam que ele é o brasileiro que desceu mais fundo (falso, já tirado do perfil), que ia ao espaço "até 2023" e que ainda dirige a Agência Marcos Pontes. O texto novo só repete o perfil atual. **Continua no Conselho**, dito nas 4 línguas; o corpo do perfil também já diz.
- **Foto trocada:** é o arquivo `5cf5bfa01931d99362e4fb40` ("23.43.46(1).jpeg"), um homem de óculos escuros diante de ruínas de barro no deserto. Abri a cópia do Worker e vi. A legenda e o alt falavam de "Pela janela do submergível".
- **Qual deveria ser:** a silhueta de um homem diante da janela do submergível, com o fundo do mar iluminado. É o que o alt antigo descreve. **Não sei qual arquivo é.** Deve ser uma das 6 fotos do cadastro dele que o perfil não usa: `foto-2` (23.43.39), `foto-3` (23.43.48), `foto-4` (23.43.47(3)), `foto-6` (23.43.46(2)), `foto-8` (23.43.43) e `foto-9` (23.43.47(1)). Não abrem daqui: a conversa principal precisa olhar as 6.
- Quando achar: pôr a versão leve no Worker e devolver a figura ao fim de "O fundo do mar", com o alt e a legenda antigos. Até lá a seção fica sem foto, o que é melhor que foto errada.

## 4. Autores com "e"
| Livro | Situação |
|---|---|
| Niède Guidon, Una Isi Kayawa | na fila 4 |
| My Life at the Limit, Two Sides of the Moon | **falta o id**, que não está no repositório. Com os ids: `python3 -B livros_sem_id.py my-life-at-the-limit=<id> two-sides-of-the-moon=<id>` cria a fila `conteudo-solto-7-livros-2` |
| O povo de Luzia | a fila `livro-povo-de-luzia-1` (25/12) já trazia o autor certo nas 4 línguas. Conferir uma página; se ainda tiver "e", o mesmo script resolve |
| Mundo por Terra | já certo: o backup das 21h31 mostra "et" em francês |

O português não muda. Nenhum destes é sobrenome composto. O total dos 506 livros não foi contado: ver `ferramentas/perfil-livros-2026-12-26/LEIA-106.md`, item 1.

## 5. Puncak Jaya e Ometepe
**Puncak Jaya:** faltava a queda de pedra. **Não achei fonte oficial que fale de queda de pedra nessa montanha**, e o texto diz isso. Entrou o que tem fonte oficial: capacete sempre (regra geral para escalada) e o grau V da rota. O rascunho antigo com o ExplorersWeb ficou fora.
**Ometepe:** faltava dizer que os Estados Unidos citam risco sério de detenção indevida. Entraram também a proibição de atividade política para estrangeiros e o táxi rosa do Canadá.

| Fonte (lida em 26/12/2026, por ferramenta de resumo) | O que sustenta | Data da página |
|---|---|---|
| [NPS, segurança na escalada](https://www.nps.gov/subjects/climbing/staying-safe.htm) | capacete sempre; quem escala pode ser atingido por pedra | 07/06/2021 |
| [Ministério das Florestas da Indonésia](https://www.kehutanan.go.id/s/uploads/SOP_final_JS_13_Agustus_20_34_d35a6577a5.pdf) | rota do Vale Amarelo no grau V, o de maior risco (p. 35 e 41); experiência em grau menor (p. 10); guia certificado (p. 11) | sem data; cita norma de março de 2025 |
| [EUA, Nicarágua](https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories/nicaragua-travel-advisory.html) | nível 3; detenção indevida; leis aplicadas de forma arbitrária | aviso de 14/05/2026; página de 04/06/2026 |
| [Reino Unido, Nicarágua](https://www.gov.uk/foreign-travel-advice/nicaragua/safety-and-security) | estrangeiro não pode participar de política; prisão ou deportação; placa vermelha | 05/11/2026, válida em 26/12/2026 |
| [Canadá, Nicarágua](https://travel.gc.ca/destinations/nicaragua) | prisões arbitrárias; buscas em celulares; táxi rosa reservado | a cópia lida não mostra a data |

As ferramentas leram cópias guardadas de algumas páginas. A segunda leitura deve reabrir as cinco.

## 6. RSS
**Datas. Diagnóstico:** 342 páginas de conteúdo estão sem data em `ferramentas/rss/datas.json` e ficam fora. O número do item no Webflow guarda a hora em que ele foi criado. Conferi esse método em 580 páginas que já têm data: 578 batem com até 1 dia de diferença.
**Proposta:** `rss-datas-proposta.json`, com 211 datas (14 filmes, 38 páginas de /world, 14 mistérios, 8 sobreviventes, 6 do Tribunal, 128 exploradores, 3 guias).
- Aplicar: `python3 -B aplicar_rss.py --gravar`, depois `node ferramentas/rss/gerar.mjs`, e subir `ferramentas/rss/datas.json` e `worker/rss-dados.js` no mesmo commit.
- Ensaiado numa cópia: a lista continua com 40 itens; 9 trocam (entram 6 do Tribunal, 2 mistérios e K'gari; saem Varanasi, 3 expedições e 5 histórias de 13/12); os sem foto caem de 9 para 4.
- **Os filmes ganham data (03/12), mas não aparecem**, porque há 40 itens mais novos.
- **Ficam sem data de propósito:** as 10 de "Uma foto, uma história" e 18 galerias vieram do site antigo. As 11 galerias novas não têm o id aqui: a conversa principal lê o `createdOn` da coleção Galerias numa consulta só.

**Ícone no rodapé. Diagnóstico:** nada foi posto ainda, nem o ícone nem a linha do porteiro. **Proposta:** `rss/icone.html` (elemento para a fila de ícones do rodapé no Webflow) e `rss/porteiro-icone.diff` (uma linha em `worker/porteiro.js`: leva ao RSS da língua da página e some com o ícone se o RSS for desligado). Subir o porteiro **antes** do rodapé. Teste: `MF=/tmp/mf node ferramentas/sobras-conteudo-2026-12-26/rss/teste_icone.mjs`, TUDO CERTO. No espelho o link não abre, porque lá não passa pelo Worker. Falta ver a cor no claro e no escuro, dentro do rodapé verdadeiro.

## 7. Avisos fora da Segurança e "não vá"
**`AVISOS-PENDENTES.md`**: dos 59, 10 já estão resolvidos, 13 pela metade e 36 pendentes; dos 28 "não vá", faltam 27, e o Elbrus só precisa de uma menção. Cada um com o lugar certo e a fonte a abrir.

## Conferido
- `testes.py` roda o `gravar.py` verdadeiro, em teste e em gravar, contra um CMS de mentira feito dos backups: 24 itens "igual"; trava aceita na primeira vez e recusa a segunda; etiquetas HTML em pares; dados estruturados e mapas válidos; sem travessão novo; sem e-mail.
- As filas 3, 5 e 6 são recusadas se a última gravação do item não estiver no ar.
- `worker/` e `v1/` não foram tocados.

## Não conferido
- O CMS e o site de hoje. Se alguém mexeu depois do último backup, a trava recusa.
- Tela, claro e escuro, celular. Só foram usadas classes que as páginas já têm.
- Texto da reportagem Muralhas e as 6 fotos do Marcos.
- O livro do Alcázar de Segóvia e o aviso americano foram lidos em parte.

## Dúvidas para o Alberto
1. **Foto do Marcos:** que ruínas são aquelas, no deserto? A legenda ficou sem o lugar.
2. **Submergível:** se nenhuma das 6 fotos for a certa, ele pode pedir ao Marcos?
3. **Bam:** se a reportagem disser "a maior construção de adobe do mundo", pode virar "considerada a maior"? A Unesco não afirma isso na página lida.
4. **Puncak Jaya:** aceita citar um site de montanhismo (ExplorersWeb, março de 2025) para a queda de pedra, já que não há fonte oficial?
