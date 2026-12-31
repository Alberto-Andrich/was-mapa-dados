# Ética e Transparência, e Acompanhe a WAS (30/12/2026)
**Acompanhe a WAS: APLICADA e no OFICIAL desde 31/12/2026, 13h23. Ética e Transparência: NÃO aplicada, espera o advogado. O que segue foi escrito antes.**

PROPOSTA. Nada foi aplicado no Webflow, no menu, no rodapé, em `v1/` nem em `worker/`.
**Ética: não publicar antes de o advogado responder** e de sumirem as 2 marcas [A CONFIRMAR]. Só depois se traduz para en, es e fr.

## Arquivos
- `ETICA-PT.md` e `ACOMPANHE-{PT,EN,ES,FR}.md`: os textos. Mudar aqui e rodar `python3 -B gerar.py`.
- `html-etica-pt.html`, `html-acompanhe-{pt,en,es,fr}.html`: um embed por página e língua, com CSS dentro. Sem arquivo externo.
- `seo.json`: endereço, H1, título e descrição.
- `testes/telas.py PASTA`: telas e medidas. `gerar.py pdf`: refaz o PDF do advogado, em `/home/claude/etica/`.
- Os pontos para o advogado ficam **fora daqui**, em `/home/claude/etica/`, porque este repositório é público.

## Endereços sugeridos
`/about/ethics-and-transparency` e `/about/follow-the-was`: inglês nas 4 línguas, como `/about/what-we-do` e `/about/meet-the-was`. Em es, por exemplo, `/es/about/follow-the-was`.

## Criar as páginas
As páginas de /about são estáticas do Webflow. O caminho já usado (DOSSIE-2026-12-20-1105, item 154; `waslives-2026-12-27/LEIA.md`):
1. `create_page` com `duplicateOf` de O que fazemos (`64deae254b5dc28b318042a2`), na mesma pasta, em rascunho. NÃO TESTADO com esta página.
2. A cópia não traz o código próprio da página. Manter menu, cabeçalho com um H1 e rodapé; tirar o resto do conteúdo, conferindo os ids antes.
3. Pôr o embed logo depois do cabeçalho: quatro embeds, cada um visível só na sua língua. Não deixar os quatro visíveis juntos: os ids se repetiriam.
4. H1 e SEO por `seo.json`. Publicar o espelho, conferir 4 línguas, claro e escuro, 1440 e 390. Depois, oficial.
5. Cabeçalho com ícone: ver `ferramentas/cabecalhos-e-home-2026-12-27/`. Depois, menu (A WAS > Quem somos), busca e ENTRADAS-NO-SITE.md.

A Ética só deve abrir com as 4 línguas prontas. Se abrir antes, /en, /es e /fr mostrariam português ou uma página vazia.

## Rodapé (proposta; o componente não está no repositório)
Dois links de texto: "Ética e Transparência" e "Acompanhe a WAS" (en "Ethics and Transparency" / "Follow WAS"; es "Ética y transparencia" / "Sigue a la WAS"; fr "Éthique et transparence" / "Suivre la WAS"). Cada um só entra com a página no ar.

## Botão de RSS
Hoje o ícone tem `data-was-rss`. O porteiro (`worker/porteiro.js`, linha 303) **reescreve o href de quem tem esse atributo para /rss.xml**, e apaga o ícone se o RSS estiver desligado. Trocar só o href não funciona.
- **Recomendado:** o ícone passa a levar a `/about/follow-the-was#rss`, e **o atributo `data-was-rss` sai**. Usar link de página do Webflow e conferir em /en, /es e /fr se a língua entra no endereço. Não mexe no porteiro. Os leitores continuam a achar o RSS pela etiqueta `<link rel="alternate">`, que o porteiro põe em todas as páginas.
- **Alternativa:** deixar o ícone como está e pôr só o link de texto. Quem clicar no ícone continua a ver código.
- Desfazer: devolver o href `/rss.xml` e o atributo.
- Sem o atributo, desligar o RSS não esconde mais o ícone, e a página mostraria um endereço morto.
Não usar `data-was-rss` dentro da página nova. O `gerar.py` para se achar.

## O que o RSS traz de verdade
Até 40 itens, com título, resumo, link, data e assunto; quase todos com foto. Lido hoje em `worker/rss-dados.js`: 11 guias, 10 histórias, 10 exploradores, 8 reportagens, 1 galeria, nenhum filme. Por isso a página não promete filmes. O público só o vê depois da abertura.

## De onde vem cada afirmação da Ética
- IA, fontes e amostragem: assinatura do `menu-3.81.js` e `melhorar-1.0.7.js`; DECISOES 26/12, 21h59.
- Segunda leitura em parte com IA; muitas páginas sem releitura humana: `ferramentas/como-fazemos/PREVIA-PT.md` e DECISOES 25/12, 23h22.
- Conselho Editorial: DECISOES 27/12, 11h35 e 16h32 (item 119 de PENDENTES).
- Imagem de IA com aviso: `linha-do-tempo-1.10.4.js` e o relato `buried-in-antarctic-ice`. É a regra; ninguém conferiu todas as fotos.
- Crianças: DECISOES 26/12, 18h31 (galeria do Léo). Povos originários: 25/12, 23h22 (fotos Huni Kuin fora até confirmar).
- "/ WAS": DECISOES 26/12, 13h54. Sede: 26/12, 19h02.
- **Sem prova nos dossiês, precisa do sim do Alberto:** "não tem patrocinador" e "não ganhamos comissão pelos livros". Só achei "não ganhamos nada" na página de listas de equipamento. Também são compromissos novos: tirar do ar primeiro em caso de criança ou segurança, e avisar se houver patrocínio.

## Conferido e não conferido
Chromium, página simulada com o `tema-1.1.47.js`: 1440, 820 e 390 nas 5 páginas, claro e escuro, mais 1024 e 320 por amostra. Sem rolagem lateral, contraste mínimo 6,4, botão de copiar testado nas 4 línguas.
Não conferido: página real, Safari, Firefox, leitor de tela, en/es/fr por outra pessoa, endereços do Instagram e do YouTube, e o RSS dentro do Feedly ou do Thunderbird.
