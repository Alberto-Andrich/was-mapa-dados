# Respostas das 16h32 (13 a 17): prontas para aplicar (27/12/2026)
Nada foi gravado no CMS, publicado ou enviado ao git. Só criei arquivos nesta pasta. Os scripts foram testados fora do site, em páginas de mentira; **a tela não foi vista** (nem claro, nem escuro, nem celular).

## Ordem
Copiar os arquivos de `v1/` primeiro, esperar 200 no Worker, e só depois mexer no Webflow. Publicar o espelho, olhar, e então o oficial.
```
P=ferramentas/respostas-1632-2026-12-27
cp -n $P/conselho-tecnico/v1/site/*.js $P/galeria-thistlegorm/v1/site/*.js v1/site/
cp -n $P/galeria-thistlegorm/v1/leves-h/*.webp v1/leves-h/
mkdir -p v1/revisao && cp -n $P/creditos-revisao/v1/revisao/* v1/revisao/
bash ferramentas/cms/espera-worker.sh
```

### 1. Conselho Técnico em Quem somos (13)
**Por que não aparece:** só existe no bloco antigo da página (classes `pg-equipe-*`), que parece escondido e nunca foi traduzido. Os dois blocos novos não o têm. Os nomes são texto da página, não vêm do CMS.
1. **Antes, o Alberto lê `conselho-tecnico/LISTA.md`**: 30 áreas, 76 pessoas, Marcos Palhares na primeira.
2. Página `64deae254b5dc28b318042c3`: pôr no rodapé
   `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/site/conselho-tecnico-1.0.0.js" integrity="sha384-YlvC66V7fPW9QQ2rQd6/DW1uxJo2Od0WGRedflawK4AFh/Vlz43tUJIe+h7vZRAg" crossorigin="anonymous" defer></script>`
3. Conferir nas 4 línguas: quadro depois do Conselho honorário, atalho no topo, frase de abertura com o conselho técnico.

O script copia o desenho do Conselho honorário, então segue os dois temas. **Se a estrutura real for outra, ele não faz nada e a página fica como está.**
Mudar um nome: `FORA` ou `GRAFIA` em `gerar.py`, com `VERSAO` nova.
**Desfazer:** tirar a linha.

### 2. Galeria do Thistlegorm (16)
Olhar `folha.jpg`. **7 das 25 são suspeitas** (seis são da série "wrack", de Mike Fox): gal-01 (a capa), 09, 14, 17, 18, 22 e 23. Motivos: crosta com o mesmo grão em metal, pneu e pedra; peixes quase iguais; cor viva demais para 30 m; e, nas seis, tamanho incomum em câmera. É parecer de olho, não prova. A gal-23 não estava na lista de antes. As outras 18 têm ruído, desfoque e partículas de foto comum.
1. Ler no CMS a galeria (coleção `64deae254b5dc28b318043cd`, slug `thistlegorm`, 4 línguas) e as 25 fotos de `fotos-da-galeria`. **O id não está no repositório.**
2. Criar 7 itens na coleção Fotos (`thistlegorm-26` a `-32`), com `fotos-novas.json`, do mesmo jeito da galeria de Astrofotografia (15/12).
3. Montar `LIDO.json` como diz o topo de `galeria.py` e rodar `python3 -B $P/galeria-thistlegorm/galeria.py fila LIDO.json`. Sai `ferramentas/cms/fila/galeria-thistlegorm-1.json`: cada foto nova entra no lugar da antiga, **continuam 25, sem buraco**; mudam também as 3 capas e o texto que falava das peças de locomotiva na areia. "CMS gravar": teste, depois gravar.
4. Capa nas listas: em Galerias de fotos, `galerias-indice-cedo-1.1.0.js` → `1.2.0.js` (`sha384-Jt5gVAhapprUw1/H0uQaDTMhi+ESE2/yaxLkYkncv7S8S7GBIU6UUt8/FY2namqm`); na Home, `home-galerias-1.0.3.js` → `1.0.4.js` (`sha384-9GwGLToqAFfwlogrSFHxdjdfM7ysatv87Hy3b+uHRc+6YaPNQuB7sZMups1IZzjF`).
5. Índice da busca com `forcar` = `/galerias/thistlegorm`.

**Desfazer:** gravar de volta a cópia do passo 3 e voltar os dois números. As 7 antigas ficam no CMS, só fora da lista.
**Visto, não mexi:** 4 fotos reais da galeria têm uma faixa verde fina no pé (gal-08, gal-21 e as "mer-rouge" 3 e 4).

### 3. Radar: corais e reserva marinha (15)
Textos em `radar/textos.py`; o que mudou da proposta, em `radar/SEGUNDA-LEITURA.md`. Nome oficial: **Reserva Natural Marinha Rei Dom Carlos**.
1. Pelo MCP, criar 2 itens em rascunho na coleção `6b0980a99af63138cccd2430`, nas 4 línguas, só com nome e slug (estão em `radar/itens-novos.json`).
2. `python3 -B $P/radar/radar.py ID_CORAIS ID_RESERVA` grava `ferramentas/cms/fila/radar-corais-dom-carlos-1.json` (8 itens-língua). "CMS gravar": teste, depois gravar. O campo `foto-principal` importa a foto para o Webflow: tirar da fila se não quiser imagem lá.
3. Publicar o espelho e abrir as 2 páginas. **Só depois** rodar `radar.py` de novo e copiar `radar-dados-novo.json` e `radar-fr-novo.json` por cima de `v1/radar/radar-dados.json` e `radar-fr.json`: antes disso, os cartões levariam a páginas que não existem.
4. Refazer o índice da busca.

**Fotos:** são provisórias. A dos corais tem só 960 px; a da reserva mostra a costa da Madeira, porque não temos foto do Gorringe. Pedido pronto: `radar/consultas-buscar-commons.txt`.
**Desfazer:** `git revert` dos dois JSON e despublicar os 2 itens.

### 4. Crédito de revisão (14): PROPOSTA, não aplicar sem o sim do Alberto
**Hoje:** a assinatura (`.was-assin`) é escrita por um script antigo e trocada pelo menu; não há campo de revisor no CMS.
**Proposta:** uma lista única, `v1/revisao/assinados.json`. Marcar uma página é um comando, sem Webflow:
```
python3 -B $P/creditos-revisao/marcar.py /destinations/aconcagua revisou "Nome Sobrenome" 2027-01-05
python3 -B $P/creditos-revisao/marcar.py /destinations/aconcagua humanizou "Nome Sobrenome" 2027-01-05
```
| | Revisou | Humanizou (sugestão) | Opção mais calorosa |
|---|---|---|---|
| pt | Revisado por X, do Conselho Editorial da WAS | Humanizado por X | |
| en | Reviewed by X, WAS Editorial Council | Edited by X | With a human touch by X |
| es | Revisado por X, del Consejo Editorial de la WAS | Editado por X | Con el toque humano de X |
| fr | Relu par X, du Conseil éditorial de la WAS | Texte retravaillé par X | Avec la touche humaine de X |

- "Humanised by" soa a programa de computador em inglês; por isso "Edited by".
- Quem leu só em português assina só o português. Nas outras línguas sai "Portuguese version: reviewed by X".
- Na língua revisada, some a frase "Conferimos por amostragem".
- **Para ligar:** `python3 -B $P/creditos-revisao/gera_menu.py`, que põe a chamada no menu mais novo (o de agora está em `menu/menu-3.68.js`; se o menu mudar, rodar de novo). **Desfazer:** voltar o número do menu.

### 5. Perfis pela metade em 30/12 (17)
`perfis/PERFIS-PELA-METADE.md`: 11 perfis e 2 páginas duplas, o que falta a cada um e o comando pronto.

## Os 6 arquivos apagados em `fotos-guias/thistlegorm-2026-12-27/v1/`
Não fui eu. Sumiram às 16:35:22, no mesmo instante em que `rascunho-fila.json` foi regravado; meu primeiro arquivo é de 16:37:14. Não os repus. Às 16h54 já estavam de volta, iguais aos do git: alguém os repôs. Copiei daí, sem mudar, os 2 `.js` da capa para `galeria-thistlegorm/v1/site/`.

## Refazer os testes
`npm i jsdom` numa pasta de fora e, com `NODE_PATH` apontando para ela: `node conselho-tecnico/teste.js` e `ASSINADOS=/tmp/a.json node creditos-revisao/teste.js` (marcar antes, nesse mesmo arquivo, o Aconcágua com `revisou` e `humanizou`). `radar.py` e `galeria.py` conferem sozinhos.
