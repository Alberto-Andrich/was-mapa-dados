# Recordes: 30 novos e a categoria "Mergulho e profundezas" (15/12/2026)

Aprovado pelo Alberto em 14/12, às 14h40 (pergunta 40). Lista e fontes em `backup-webflow/recordes-novos-2026-12-13.md`.

## O que mudou
- `v1/recordes/recordes-dados.json` passou da versão 1.0.2 para a 1.1.0: de 61 para 91 recordes e de 10 para 11 categorias.
- Ferramenta: `ferramentas/recordes/novos-2026-12-15.py`.
- **Categoria nova** `mergulho` (Mergulho e profundezas / Diving and the deep / Buceo y profundidades / Plongée et profondeurs), logo depois de "Oceanos, rios e cachoeiras". Tem 4 recordes: abismo Challenger, Vescovo, Gabr e Molchanov.
- **Duas trocas pela lista de reservas, por falta de foto livre:**
  - A rajada da ilha Barrow deu lugar à Apollo 10, os humanos mais rápidos.
  - A Toca da Boa Vista deu lugar ao Mar Morto, a terra seca mais baixa.
- **Itens disputados** (Vale da Morte, La Rinconada, Gabr, Ojos del Salado, Amazonas × Nilo): o texto diz o que se discute.
- **Itens que mudam com o tempo** (Kami Rita, Lhakpa, Molchanov e Gabart): o texto traz a data até quando o dado vale. Revisar todo ano.
- **Para quem não tem foto livre**, a foto é do lugar ou do equipamento: Gabeira (Nazaré), Gabr (Dahab), Vescovo (o submarino) e Sodebo (o barco).
- **Script `v1/recordes/recordes-1.0.3.js`:** é igual à 1.0.2, mais o ícone da categoria nova (onda e seta para baixo). A página Recordes passou da 1.0.1 para a 1.0.3, e a home da 1.0.2 para a 1.0.3.
- **Fotos leves:** o Action `fotos-leves.yml` gera sozinho as cópias em `v1/recordes/img`. Enquanto ele não termina, o card usa a foto do Commons.

## Como desfazer
1. Copie `recordes-dados-antes.json` desta pasta para `v1/recordes/recordes-dados.json`, depois faça commit e push.
2. No rodapé da página Recordes, volte para `recordes-1.0.1.js`; no rodapé da home, para `recordes-1.0.2.js`.
