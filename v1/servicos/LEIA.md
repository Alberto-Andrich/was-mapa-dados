# Outros serviços da WAS (seção no fim das páginas de serviço)

## 1.0.0 (18/12/2026, publicado às 14h17, Brasília)
- Nota de hora: o cabeçalho do .js diz 14h20 e o comentário dos rodapés diz 14h25; a hora certa da publicação é 14h17 (erro de fuso estimado, não refeito para não mexer em arquivo publicado).
- Pedido do Alberto (18/12 13h31): no fim de cada página de serviço, uma seção pequena e chamativa, com imagem que identifica cada serviço e botão para as páginas dos outros serviços.
- Script: `v1/servicos/outros-servicos-1.0.0.js` (Worker). Uma lista `SV` com os serviços; cada página mostra todos menos ela mesma. Para os serviços 2 e 3, basta um item a mais em `SV` (numa versão nova do arquivo).
- Páginas:
  - Radar WAS `/radar` (página `6b098554864ce792bcfd2c31`): rodapé da página estava vazio; agora tem só a linha deste script.
  - Alerta WAS `/alerta-was` (página `6b247dc9699b26eac907a3bb`): linha nova depois da do `alerta-was-1.1.2.js`.
- Lugar: antes da barra final de compartilhar (`.wl-shb.wl-shp-f`); se ela não existir, antes do rodapé do site.
- Cores (iguais nos dois temas, com a regra de 3 IDs): fundo vinho `#6e1010`, filete `#b90000` no alto, card `#2a0707`, botão branco com texto `#6e1010`. Diferente do painel anterior (bege `#e9e4d8` no claro / escuro) e do seguinte (barra de compartilhar `#f7f5f0` / `#000`).
- Fotos: as mesmas dos cards do menu Serviços (Radar: `rdr-him-abertura.jpg`; Alerta: `lugar-etna-iss-p-800.jpg`), como fundo decorativo; o texto do card diz o serviço.
- 4 línguas (PT, EN, ES, FR), pelo prefixo do endereço.

### Como desfazer
- Radar: apagar o rodapé da página (volta a ficar vazio). Backup: `backup-webflow/outros-servicos-2026-12-18/`.
- Alerta: tirar a linha do `outros-servicos-1.0.0.js` do rodapé (o resto fica igual ao backup `alerta-rodape-antes.html`).
- Publicar só o espelho.

## 1.0.1 (19/12/2026, ~23h50, Brasília, chat WAS Inicial 52)
- = 1.0.0 + Burocracia de viagem (`/burocracia`): ícone de passaporte, fundo em degradê vinho (sem foto, para não pesar no tráfego do Webflow). As fichas `/burocracia-<país>` contam como a própria Burocracia (não mostram o card dela).
- Rodapés: /radar e /alerta-was trocados para 1.0.1; as 11 páginas da Burocracia já carregam 1.0.1.
- Desfazer: voltar os rodapés de /radar e /alerta-was para 1.0.0. LEIA: `backup-webflow/burocracia-2026-12-19/LEIA.md`.
