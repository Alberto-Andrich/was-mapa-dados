# Migração dos perfis conjuntos antigos para os perfis separados (18/12/2026, 20h24–20h36, chat WAS Inicial 21)

Perfis antigos postos em RASCUNHO e DESPUBLICADOS nas 4 línguas (nada apagado; às 20h44, depois de 3 publicações, porque o Webflow recusa despublicar item ainda referenciado; isDraft sozinho NÃO tira a página do ar): hillary-and-tenzing (6b0855ec189f4eeea850792f), lewis-and-clark (6b08999bd0d61c886b5440c2), harper-and-stuck (6b08a2d63285b40fa1932856).
nain-singh-and-kintup e susi-and-chuma NÃO foram mexidos: continuam na lista dos Heróis Invisíveis até a resposta da pergunta 18 (só o laço de Madhusudan passou para nain-singh).

## O que mudou
1. Worker (commit "Migração das duplas (Worker)"): `ferramentas/migrar_duplas/migrar.py` (idempotente) trocou os links em Neste dia (+ nomes em francês), Linha do tempo (detalhes e foto), Recordes, Radar, rotas do Mapa da aventura (rotas-indice e mapa-rotas: o link vai para quem fez o trecho, pelo campo "ex"; Clark no trecho do Yellowstone) e destaques da home (o slug antigo virou os dois). Fato que cita só um dos dois liga só a ele; senão, os dois. Os ids internos de rota (pa-hillary-and-tenzing-0-0) ficaram. **Se o Neste dia ou a Linha do tempo forem regerados pelos scripts de ferramentas/neste-dia, rodar `python3 ferramentas/migrar_duplas/migrar.py` de novo.**
2. Laços 1.0.5 (`ferramentas/lacos/dados.py`): os 4 laços de hillary-and-tenzing (Waldemar, Madhusudan, Karina, Gustavo) vão para edmund-hillary com o texto no singular ("Com Tenzing Norgay, fez a primeira subida do Everest…"); o de nain-singh-and-kintup (Madhusudan) vai para nain-singh. ajustes 1.0.44 carrega a 1.0.5.
3. ajustes 1.0.45 = 1.0.44 + troca no navegador dos links para os 3 slugs antigos (o texto do link decide a pessoa). Carregador do site `wasrolagemmelhorar`: 1.0.52 → 1.0.53 (20h31) → 1.0.54 (20h35; o comentário diz 20h36).
4. Ligador automático (`v1/links/grupos.json`): Harry Karstens, Robert Tatum e John Fredson → hudson-stuck; "Lewis e Clark" (4 línguas) → meriwether-lewis. Antes vinham da tabela #xc-var de /dados-lugares para os slugs antigos (que somem com o rascunho).
5. perfil-livros-explorador 1.0.1: "The Ascent of Denali" em hudson-stuck. Rodapé do modelo de Grandes exploradores relido (igual ao backup), gravado e relido (igual a `rodape-template-depois.html`).
6. CMS, referências trocadas nas 4 línguas (28 gravações conferidas): Destinos mount-everest, sagarmatha-national-park, yellowstone-national-park (só William Clark), denali-national-park-and-preserve; Expedições históricas everest-1953 e lewis-and-clark-expedition; Radar everest-costlier-crowded. Antes: `refs-pt-antes.json` e `refs-outras-linguas-antes.json` (eram iguais ao PT); depois: `refs-depois.json`.
6b. Também referenciavam os antigos (achados pelo erro 409 do Webflow, fora do levantamento): Galerias "Antarctica" (exploradores-do-lugar: Hillary no lugar da dupla), livros "No ar rarefeito" (Hillary e Tenzing; card → edmund-hillary), "Undaunted Courage" (Lewis e Clark; card → meriwether-lewis) e "The Ascent of Denali" (Stuck e Harper; card → hudson-stuck), nas 4 línguas. Antes: exploradores-do-lugar com 6b0855ec… na 2ª posição; exploradores-ligados = [id antigo]; link-do-card = /explorers/<antigo>.
7. Espelho publicado às 20h36, 20h41 e 20h43; despublicação às 20h44. Conferido 20h45: os 3 endereços antigos dão 404 (PT e EN); /explorers/susi-and-chuma continua 200; em /destinations/mount-everest nenhum link antigo, links para edmund-hillary e tenzing-norgay (ajustes 1.0.45 ativo) (publishTaskId 71339566-0dc7-4225-9ebd-2e70acfb3c62).

## Ainda no CMS (corrigido só no navegador pelo ajustes 1.0.45)
Links no corpo para os slugs antigos em 14 itens + os textos (analise) dos 3 livros acima (PT; as outras línguas repetem): Aventureiros karina-oliani e waldemar-niclevicz; Destinos lhotse, makalu, cho-oyu, mount-everest; Expedições históricas lewis-and-clark-expedition e everest-1953; Grandes exploradores sacagawea, junko-tabei, ferdinand-hayden, vivian-fuchs, daniel-boone. Trocar no corpo quando esses itens forem regravados por outro motivo.

## Desfazer
- Itens antigos: isDraft false nas 4 línguas e publicar o espelho (antes, devolver as referências antigas, se quiser).
- Referências: gravar de volta as listas de `refs-pt-antes.json` nas 4 línguas.
- Carregador: voltar `wasrolagemmelhorar` para 1.0.52. Rodapé do modelo: `rodape-template-antes.html`.
- Worker: git revert dos commits de 18/12 20h2x–20h3x (migração, laços, ligador, livros).
