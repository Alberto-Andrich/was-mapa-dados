# Alerta WAS 1.1.5 → 1.1.7 (18/12/2026, 14h57–15h10 de Brasília)

Pedidos do Alberto no chat "WAS Inicial 14", às 14h57, 15h00 e 15h02.

## O que mudou
1. **Cores dos níveis**, agora bem separadas:
   - máximo: vermelho da WAS `#b90000` (escuro `#ff3b30`);
   - médio: laranja `#e65100` (escuro `#ff7f2a`);
   - mínimo: amarelo `#f2c100` (escuro `#ffd400`).
   - Texto do nível no tema claro: `#c43e00` (médio) e `#7a6200` (mínimo), para dar contraste. As barrinhas amarelas ganharam um contorno fino.
   - O botão de continente escolhido acompanhou (vermelho da WAS).
2. **Botão × no campo de busca** da /alerta-was. Apaga o texto, o país escolhido e o `?pais=`. O × do próprio navegador foi escondido, para aparecer um só.
3. **Nome do país embaixo de cada bandeira** nos cards (nome da lista da WAS nas 4 línguas; até esses dados chegarem, o nome do navegador).
4. **Home com 3 cards, um por nível** (mínimo, médio e máximo, nessa ordem), no desenho da página: minimapa com o quadro do continente no alto à direita, bandeira à direita com o nome embaixo e cores novas. Procura um tipo de alerta diferente em cada card. Antes eram 6 cards, com os minimapas antigos da 1.0.7.
5. **Botão "Ver todos os alertas"** abaixo dos cards, à direita (na Home).

## Arquivos
- `v1/alerta/alerta-was-1.1.5.js` (itens 1 a 3), `1.1.6.js` (+ item 4) e `1.1.7.js` (+ item 5). Só a **1.1.7** está em uso; a 1.1.5 e a 1.1.6 nunca foram ligadas ao site.
- Script registrado **AlertaWAS117** (id `alertawas117`, 1.1.7, SRI sha384-HFMK24cp0scbaiAusDGmD9NxEY1DA8btf+fWIN7OSu3aGJYqEciVTkYWu1aq/dQd). Ele substituiu o `alertawas7` (1.0.7) nas 7 páginas: Home, modelo de Destinos, Guias, modelo de Temas, modelo de Territórios, Buscar e Recordes.
- Rodapé da página /alerta-was: `rodape-alerta-antes.html` (1.1.4) e `rodape-alerta-depois.html` (1.1.7), nesta pasta. Scripts da Home antes da troca: `home-scripts-antes.json`.

## Incidente (por volta de 15h07)
- Ao gravar o rodapé da /alerta-was, foi um texto de marcação ("sha256:PLACEHOLDER") no lugar do código. É o mesmo erro da seção 6.4 do dossiê.
- Foi corrigido um minuto depois com o conteúdo certo, relido e comparado com `rodape-alerta-depois.html` (igual, só muda a linha em branco do fim).
- O espelho só foi publicado depois da correção, então o erro nunca foi ao ar.

## Sobre o "100" do botão
- Não é o limite de 100 itens do CMS. O Alerta não usa o CMS: ele lê `v1/alerta/alertas.json`, gerado no GitHub, e o gerador não corta a lista.
- Últimas rodadas: 88, 101, 100, 100, 100 e 100.

## Como desfazer
- Nas 7 páginas: `add_page_script` com `alertawas7` / 1.0.7 / footer e `remove_page_script` com `alertawas117`.
- No rodapé da /alerta-was: voltar o conteúdo de `rodape-alerta-antes.html`.
- Publicar o espelho.

## Nota sobre horas
- O comentário do rodapé da /alerta-was diz "15h25", e os cabeçalhos da 1.1.6 e da 1.1.7 dizem 15h10 e 15h15. As horas certas são: rodapé gravado e espelho publicado por volta de 15h08; a 1.1.6 foi feita às 15h04 e a 1.1.7 às 15h06. O conteúdo do site não muda; só as anotações ficaram adiantadas.
