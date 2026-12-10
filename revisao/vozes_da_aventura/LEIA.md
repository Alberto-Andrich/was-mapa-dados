# Página Vozes da aventura (espelho) — 10/12/2026 18h40 (Brasília)

Pedido do Alberto (10/12 18:23). Só no espelho: was-mirror.webflow.io/mundo-was/vozes-da-aventura (e /en, /es, /fr).
- Página Webflow 6b1b192103e58b4daa73b3a2, pasta Mundo WAS, criada duplicando Expedições históricas (6b190f44c92bf912355b2ebb). A página original não foi alterada.
- Conteúdo: 9 vozes originais com player (Shackleton 1910, Sputnik 1957, Gagarin 1961, Tereshkova 1963, Apollo 8 1968, Apollo 11 pouso e "small step" 1969, Apollo 13 1970, Laurie Dexter no Polo Norte 1988); 2 livros LibriVox (Santos-Dumont, Everest 1922); 3 links para acervos externos (Peary 1910 e Cook 1909 na UCSB, Shackleton 1909 na MSU); nota sobre direitos.
- Áudios servidos direto do Wikimedia Commons (MP3 transcodificado + OGG original), com crédito e licença em cada cartão. Todos domínio público, exceto Dexter (CC BY-SA 3.0).
- Traduções EN/ES/FR: en.json, es.json, fr.json (gerados por tr.py, que confere a regra do francês).
- Conferido: 4 idiomas abrem, 11 players com o arquivo respondendo 200, reprodução testada, celular 390 px sem rolagem lateral.
- Pendente: entrada no menu (rodapé do site, v3.23) e imagem OG.
## Como desfazer
Pôr a página em rascunho (draft) ou apagá-la no Designer; nada mais do site foi mexido.

## 10/12/2026: página movida para Conteúdo › Acervo › Áudios

- Página Webflow 6b1b192103e58b4daa73b3a2 agora fica em /conteudo/audios (e /en, /es, /fr), pasta Conteúdo.
- Título da página: Áudios (PT), Audio (EN e FR), Audios (ES). O selo virou "Conteúdo · Acervo · Vozes da aventura".
- Menu do site: v3.23 → v3.24. A única mudança é o item Acervo › Áudios, que antes mostrava "em breve" e agora leva a /conteudo/audios.
- Publicado só no espelho (was-mirror.webflow.io). O site oficial não foi tocado.

### Como desfazer
- Menu: colar footer-v3.23-antes.html (nesta pasta) no rodapé de código do site, em Site settings › Custom code › Footer.
- Página: em Pages, mover a página de volta para a pasta Mundo WAS e trocar o slug e os títulos.

## 10/12/2026: gravações também nas páginas de cada expedição ou explorador

A página Áudios continua com todas as gravações. Além dela, as páginas abaixo ganharam a seção "Vozes da aventura" (PT, EN, ES, FR), antes de "Lugares por onde passou" ou, se ela não existir, antes do bloco de compartilhar do fim da página:

| Página | Gravações |
|---|---|
| /explorers/ernest-shackleton | Shackleton 1910 (áudio) e Shackleton 1909 (link Vincent Voice Library) |
| /explorers/yuri-gagarin | Poyekhali, 1961 |
| /explorers/valentina-tereshkova | Rádio Moscou, 1963 |
| /films/apollo-8-genesis-reading | Apollo 8, Earthrise, 1968 |
| /historic-expeditions/apollo-11 | Descida na Lua e "Um pequeno passo", 1969 |
| /explorers/neil-armstrong | "Um pequeno passo" e descida na Lua, 1969 |
| /explorers/robert-peary | Peary 1910 e Cook 1909 (links UCSB) |
| /explorers/alberto-santos-dumont | Os meus balões, LibriVox |
| /destinations/mount-everest | O assalto ao Everest, 1922, LibriVox |

Ficaram só na página Áudios, por não haver página própria ainda: Sputnik 1957, Apollo 13 1970, Laurie Dexter 1988.

### Como funciona
- Dados: v1/audios/paginas.json (textos nos 4 idiomas e a lista página → gravações). Para pôr uma gravação em outra página, basta acrescentar a linha em "paginas" e subir com ?v=2 no script.
- Script: registrado no Webflow como "WASaudiosnaspaginas" 1.0.0 (cópia em audios-nas-paginas.min.js), aplicado nos modelos Grandes exploradores, Expedições históricas, Filmes e Destinos. Não foi aplicado no site todo porque o site já usa os 15 scripts permitidos.
- Nenhum item do CMS foi alterado. Publicado só no espelho.

### Como desfazer
- Em cada um dos 4 modelos (Pages › modelo › Custom code), tirar o script WASaudiosnaspaginas. No modelo Filmes ele é o único script.
- Ou, mais rápido: apagar v1/audios/paginas.json do repositório. O script não encontra os dados e não mostra nada.
