# Heróis Invisíveis (13/12/2026)

Pedido do Alberto (14h28): nova seção "Heróis Invisíveis" para não exploradores que tornaram as explorações possíveis.
Regra: cada perfil separa o que é fato confirmado, o que não é confirmado e o que é especulação.

## Estrutura escolhida (sem precisar do Designer)
- Os perfis ficam na coleção **Grandes exploradores** (6b0837c0a87db1ef502abe95), no mesmo template
  (/explorers/<slug>). Assim têm a mesma cara dos perfis de exploradores, nas 4 línguas.
- Marcação: `categorias` = "Heróis Invisíveis" (traduzido por língua); `categoria-principal` vazio
  (não entram nas páginas de categoria); `paises` vazio (não entram em "Explore por país");
  `publicado-em` = data real (a assinatura do Conselho mostra essa data; 1900 aparecia como "Publicado em 1 jan. 1900", corrigido); por isso o perfil pode aparecer em "Últimos publicados" do índice de exploradores; kicker "Heróis Invisíveis · …".
- Página da seção: /mundo-was/herois-invisiveis (id 6b1ed8bdc9fcd0593566d25b), cópia da página
  "continentes" com as seções da reportagem retiradas; a lista vem de v1/herois/herois-1.0.0.js
  + v1/herois/herois.json (Worker). Contagens calculadas dos dados.
- Gerador dos perfis: ferramentas/herois/render.py + h_<nome>.py (texto nas 4 línguas).

## Menu (pendente)
- O menu fica no footer do site (48 KB) e o bloco de links extras no head (20 KB); mexer exige
  regravar o bloco inteiro, e o head está sendo alterado pelo tema claro. O link pronto está em
  menu-snippet.html: colar no head do site logo depois de "fim menu territorios" e publicar o espelho.

## Como desfazer
- Perfis: marcar os itens como rascunho (isDraft true) e publicar o espelho. Nada apagado.
- Página: marcar 6b1ed8bdc9fcd0593566d25b como draft e publicar o espelho.

## Estado em 13/12 ~15h15
- Perfil publicado (4 línguas): Eratóstenes, item 6b1edb2532f8e0f592386528, /explorers/eratosthenes. Ícone do cabeçalho: bússola (mesmo da página da seção).
- Prontos no gerador, ainda NÃO no CMS: Ptolomeu (h_ptolomeu.py) e Pei Xiu (h_peixiu.py). Para criar: python3 render.py h_ptolomeu h_peixiu e gravar saida/<slug>-<lang>.json no CMS (PT primeiro, depois EN/ES/FR com o mesmo id), depois marcar "pub": true em v1/herois/herois.json.
- Fotos: as capas (v1/leves-h) ainda não foram geradas — o workflow "Fotos capas" estourou o tempo (20 min) com a lista longa de hoje; disparei de novo. Quando a foto existir no Worker, preencher foto-principal (URL do Worker) do Eratóstenes nas 4 línguas.
