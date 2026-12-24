# Se eu não voltar (/trip-plan) e Listas de equipamento (/packing-lists)
23/12/2026, chat 73, pedido do Alberto às 20h50.
- Páginas Webflow: plano 6b2c5f149e124f13db34d015, listas 6b2c5f1526e271aad4805da8 (cópias de emergency-numbers, 6b2be9bca2411284e6fabf24). Título, abertura e SEO nas 4 línguas no Webflow; o resto vem do Worker.
- Fontes: `comum.js` (visual, impressão, cópia), `plano/plano.src.js`, `listas/listas.src.js`, `listas/dados.py`. Montar: `python3 ferramentas/servicos/monta.py plano 1.0.2`. Nunca regravar versão já no ar.
- Dados: `v1/plano/telefones-1.json` (tirado de `v1/emergencia`: atualizar junto), `v1/listas/dados-1.json`.
- Privacidade: nada do que a pessoa escreve sai do aparelho. Só guarda no navegador se marcar a caixa. A WAS não acompanha a viagem. Se isso mudar um dia, o aviso da página tem de mudar antes.
- Pesquisa: `ferramentas/destinos/conta2/servico-plano.md` (conta 2) e as fontes citadas no fim de cada página.
- Fotos: Diane Renkin (NPS) e Emily Hassell (NPS), Wikimedia Commons.
- Desfazer: rodapé geral volta para menu-3.48 (o atual é 3.50: 2 colunas), páginas de serviço para outros-servicos-1.0.8, e as duas páginas para rascunho.
