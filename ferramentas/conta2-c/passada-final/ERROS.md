# Os 8 possíveis erros em páginas prontas (29/12/2026)
Conta 2 G. Trocas em `ERROS-TROCAS.json`: 9, em 4 línguas, com o campo ou o arquivo. **Nada foi gravado.** A maior parte já tinha sido corrigida pela Conta 1: conferi o texto de hoje antes de propor.
Contagem por script: nos textos do CMS, cada "antes" existe uma vez em cada campo; nos arquivos de `v1/`, a contagem por arquivo e língua está em `contagem`. Segunda leitura, por quem não escreveu: **PODE** nos três temas com troca (`partes/LEITURA-ERROS.md`). A troca que ela achou faltando já entrou.

| # | Assunto | Veredito | Como está hoje | O que fazer |
|---|---|---|---|---|
| 1 | Ada Blackjack | Era ERRO, **já corrigido** | Diz "quase dois anos no Ártico, os últimos dois meses sozinha" | Nada |
| 2 | Cabeza de Vaca | **CERTO** | Reencontro no fim de 1532; fuga para o interior em 1534. As duas datas estão certas, são fatos diferentes. O perfil de Estevanico diz o mesmo | Nada |
| 3 | Deriva do Polaris | **FONTES DIVERGEM** | "2.900 km" como certo no perfil de Hall, mapas, globo, rotas e linha do tempo. O perfil de Taqulittuq já diz "de 1.900 a 2.900" | 4 trocas |
| 4 | Isabella Bird | Era ERRO, **já corrigido** | Morte em 7/10/1904; "uma das primeiras mulheres" na sociedade | Nada. Várias fontes ainda dizem "a primeira"; a nossa forma serve para as duas |
| 5 | Manjirō | Era ERRO, **já corrigido** na página | Não se sentou à mesa em 1854; foto de quimono; título "O náufrago que voltou ao Japão" | A **busca** (`v1/busca/indice.json`, gerado hoje às 17h16 UTC) ainda traz "O náufrago que abriu o Japão". Ver abaixo |
| 6 | "Rota da Seda" | Era ERRO, **já corrigido** | Richthofen tornou o nome conhecido em 1877; há usos anteriores, talvez de 1838 | Nada |
| 7 | Xu Xiake | Linha do tempo **já corrigida**; falta a descrição de busca | O texto diz certo: apontou o Jinsha como braço principal e quase com certeza não foi à nascente. A descrição de busca do perfil ainda fala em "a nascente do Yangtze" | 1 troca, em dois campos |
| 8 | Zhang Qian | **FONTES DIVERGEM** | O perfil, o globo e a linha do tempo já dizem 139 ou 138. O mapa da expedição dá 138 e 126 como certos | 4 trocas nos dois arquivos do mapa |

## Fontes abertas
1. **Ada:** Dartmouth (https://www.library.dartmouth.edu/digital/digital-collections/collating-wrangel-island/ada-blackjack-diary) e Serviço de Parques dos EUA (https://www.nps.gov/articles/000/ada-blackjack-stranded-on-Wrangel-island.htm): Knight morreu em 23/6/1923; resgate em 20/8/1923. São 58 dias.
2. **Cabeza de Vaca:** Texas State University, Donald Chipman (https://www.txst.edu/cssw/research-programming/cdvresources/windows/chipman.html): reencontro no fim de 1532, fuga em setembro de 1534. EBSCO (https://www.ebsco.com/research-starters/history/alvar-nunez-cabeza-de-vaca) confirma a fuga em 1534 e não dá o ano do reencontro.
3. **Polaris:** 1.200 milhas, uns 1.900 km (Atlas Obscura, conferida na segunda leitura); 1.300 e 1.500 milhas, uns 2.100 e 2.400 km (https://cambridge.org/core/services/aop-cambridge-core/content/view/S0018246X22000139, que dá os dois números); 1.500 (https://blogs.cardiff.ac.uk/arctic-relations/the-polaris-expedition-and-the-problem-of-bias-in-arctic-exploration-history); 1.800, uns 2.900 km (National Geographic).
4. **Isabella Bird:** Orlando, Cambridge (https://orlando.cambridge.org/index.php/profiles/birdis) e Encyclopedia.com (https://encyclopedia.com/women/encyclopedias-almanacs-transcripts-and-maps/bishop-isabella-1831-1904): 7/10/1904; "uma das primeiras".
5. **Manjirō:** American Heritage (https://www.americanheritage.com/ordeal-kanrin-maru?page=3): nunca viu Perry nem entrou na casa do tratado. Japan Times, 2004 (https://www.japantimes.co.jp/life/2004/03/21/general/one-of-a-kind-2): a ideia de pôr Manjirō nas conversas de 1854 não foi adiante.
6. **Rota da Seda:** Matthias Mertens, 2019 (https://edspace.american.edu/silkroadjournal/wp-content/uploads/sites/984/2020/02/2-Mertens-Did-Richthofen-Really-Coin-the-Silk-Road.pdf): Carl Ritter, 1838, talvez o primeiro uso. O editor da revista confirma (https://edspace.american.edu/silkroadjournal/wp-content/uploads/sites/984/2020/02/1-From-the-Editor.pdf).
7. **Xu Xiake:** China Daily (https://www.chinadaily.com.cn/a/202506/26/WS685c989ba310a04af22c8884_4.html): chegou ao Jinsha em Yunnan, e a nascente só foi confirmada no fim dos anos 1970. Não achei aberta uma segunda fonte que diga com todas as letras que ele não foi à nascente; isso vem do perfil da WAS.
8. **Zhang Qian:** Centro de Estudos Helênicos de Harvard (https://research-bulletin.chs.harvard.edu/2014/10/03/hellenistic-information-in-china/): 139 e 126 a.C. Store norske leksikon (https://snl.no/Zhang_Qian): 138 e 125 a.C.

## Para a Conta 1
- **Busca com texto velho:** o índice foi refeito hoje e ainda mostra a versão antiga de Manjirō. Ou a página publicada está atrás do CMS, ou o índice leu uma cópia. Abrir `/mishaps/manjiro-castaway` no espelho e olhar o título. Se estiver velho, publicar e refazer o índice.
- **Arquivos com número de versão** (`mini-mapa-v154.js`, `wasexphistmapas-1.11.0.js` e outros): fazer uma versão nova, como de costume, e não mudar o arquivo antigo.
- `v1/rotas-indice.json` é a versão antiga do índice de rotas; só trocar se ainda estiver em uso. `mapa-rotas-v5.json` só tem o português.
- **Página `/historic-expeditions/zhang-qian-western-regions`:** o texto não está no repositório. O índice da busca mostra "138–126 a.C." e "entre 138 e 115 a.C." no título e na descrição. Procurar "138" na página e no campo de busca, nas 4 línguas, e trocar por "139 ou 138".
- No perfil de Hall, o número em destaque ficou mais comprido: olhar no celular.
