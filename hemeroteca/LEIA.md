# Hemeroteca (Jornais e revistas) — pasta de trabalho

Esta pasta é só de pesquisa. Nada daqui vai para o site (o Worker só publica `v1/`).
Quem publica, até segunda ordem, é a outra conta.

## Nome no menu (decidido em 17/12/2026, 22:05)
- Menu Conteúdo > Acervo: **"Jornais e revistas"** (EN Newspapers and magazines, ES Periódicos y revistas, FR Journaux et magazines).
- Título da página: "Quando a aventura virou notícia". "Hemeroteca histórica" aparece só no texto de apresentação.

## Lote 01 (17/12/2026, 22:10)
- Arquivo: `inventario-lote-01.csv`, 28 candidatos (14 do Polo Sul, 14 da Endurance), todos da Gallica (BnF).
- Como foram achados: a API Issues da Gallica lista as edições do dia, e a API ContentSearch procura o termo ("Amundsen" ou "Shackleton") no OCR.
- Status: **candidatos**. O termo foi achado, mas a matéria ainda não foi lida nem conferida.
- Direitos (BnF): o reuso não comercial é livre com crédito "Source gallica.bnf.fr / BnF"; o uso comercial é pago (licença BnF). "preserve_allowed" ainda não foi confirmado.
- Library of Congress: a verificação da Cloudflare bloqueia o navegador automatizado. Fica para o fim, com as páginas abertas pelo Chrome do usuário.
- Decisão em 17/12/2026, 22:28: a BnF fica em espera, porque é burocrática. Hoje o site da WAS não tem anúncios nem vendas, mas pretende abrir vendas e provavelmente anúncios. Para a BnF, o uso comercial é pago; ser associação sem fins lucrativos não é critério automático. Se a Gallica for usada, será só com ficha própria e link, sem imagem, até a BnF autorizar por escrito (reproduction@bnf.fr). A prioridade passa a ser acervos dos EUA (LOC / Chronicling America).
- Para desfazer: apagar esta pasta. Nada no site depende dela.

## Lote 01, EUA (17/12/2026, 22:45)
- Arquivo: `inventario-lote-01-eua.csv`, 23 candidatos da Chronicling America (LOC).
- Como foram achados: a busca da loc.gov, aberta no Chrome do usuário depois que ele passou pela verificação da Cloudflare (o navegador do Claude é barrado). A API é lenta; uma busca por vez, filtrando por cidade (fa=location_city), funcionou.
- Direitos (página Rights and Access da LOC): a LOC considera os jornais de domínio público ou sem restrição conhecida de copyright; jornais dos EUA com mais de 95 anos estão integralmente em domínio público. Por isso todos os campos de permissão estão como "sim", inclusive o comercial.
- Do PDF do projeto: foram confirmados 7 dos 8 itens (coluna no_pdf_do_projeto). A Washington Times de 29/12/1913 não apareceu na busca por "shackleton"; no lugar dela entraram a Evening Star e a Washington Herald do mesmo dia.
