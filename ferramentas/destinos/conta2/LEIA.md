# Divisão do trabalho entre as duas contas (23/12/2026)
**Conta 1 (chats "WAS Inicial NN"):** publica, mexe no Webflow, no Worker, no porteiro, no Alerta e no Instagram; faz os destinos da Ásia (e98 em diante) e fecha os da conta 2.
**Conta 2 ("WAS Conta 2"):** só pesquisa e escreve destinos da OCEANIA. Grava só nesta pasta.

## A conta 2 pode
- Criar arquivos em `ferramentas/destinos/conta2/`, com estes números reservados: e130 Fiji, e131 Palau, e132 Papua-Nova Guiné, e133 Samoa, e134 Tonga, e135 Ilhas Salomão, e136 Micronésia, e137 Ilhas Marshall, e138 Kiribati, e139 Tuvalu, e140 Nauru. Um de cada vez, com commit e push a cada destino pronto.
- **Lote 2 (23/12, 12h):** territórios, nesta ordem: e141 Ilhas Cook, e142 Niue, e143 Samoa Americana, e144 Guam, e145 Marianas do Norte, e146 Ilha Norfolk, e147 Wallis e Futuna, e148 Tokelau, e149 Pitcairn, e150 Bermudas, e151 Saint-Pierre e Miquelon, e152 Ilhas Faroé, e153 Gibraltar, e154 Ilha de Man, e155 Jersey, e156 Guernsey, e157 Åland. O `continente` dos que não são da Oceania: copiar de um guia da mesma região na pasta do gerador.
- **Lote 3 (23/12, 12h): telefones de emergência por país**, base do serviço "Resgate e emergência". Um arquivo por continente: `emergencia/africa.json`, `europa.json`, `asia.json`, `oceania.json`, `americas.json`. Para cada país (código ISO de 2 letras): `policia`, `ambulancia`, `bombeiros`, `geral`, `resgate_montanha`, `resgate_mar`, `obs` em pt/en/es/fr, `fontes` (endereços) e `conferido` (data). Só vale fonte oficial (governo, polícia, gov.uk, travel.state.gov) ou duas fontes independentes que concordem. O que não for confirmado fica `null`, nunca um palpite: um número errado aqui pode custar uma vida.
- **Assistentes:** pode abrir até 4 ao mesmo tempo, cada um com números próprios. Só a conversa principal faz commit e push. Antes do push, reler cada texto e conferir medidas, avisos e fontes.
## A conta 2 não pode
- Usar o Webflow, publicar, criar item no CMS ou editar qualquer arquivo fora desta pasta (nem dossies, nem v1, nem worker, nem ferramentas/cms).
- Rodar `fecha.py`, `sobe.sh` ou `dispara.sh`.

## Formato
Copiar o modelo `backup-webflow/destinos-europa-2026-12-20/gerador/e106.py` (Tadjiquistão), com todas as chaves e as mesmas quantidades de itens nas 4 línguas.
- `continente='001e999a9102628208e64ba8dbaa8d37'` (Oceania). `key='PENDENTE'`: a conta 1 gera a foto.
- Foto: arquivo do Wikimedia Commons, paisagem, com 2000 px de largura ou mais, licença livre (nada de NC ou ND). Preencher photo_author, photo_lic, photo_page e photo_file, e abrir a página da foto para conferir autor e licença.
- Avisos de viagem (EUA e Reino Unido) conferidos no dia, com data. Se mandarem não viajar: modelo `e83.py`.
- Preços, vistos e horários com fonte oficial e data. O que não der para confirmar fica de fora.
- Texto próprio, frases curtas, sem clichê. Título SEO até 65 caracteres; descrição até 185.
- Antes de cada país, ver em `v1/alerta/destinos-paises.json` se ele já tem destino.
- Conferir: `python3 -m py_compile eNNN.py` e comparar as chaves das 4 línguas.
## Andamento
A conta 2 marca aqui: número, país, data e o que ficou sem confirmar.
- e130 Fiji, 23/12/2026 11h32: pronto. Sem confirmar em fonte oficial: preço da entrada das cachoeiras de Tavoro (um resort informa 50 dólares fijianos; ficou fora do texto). A foto mostra a costa de Taveuni; não há foto livre das cachoeiras em paisagem com 2000 px.
- e131 Palau, 23/12/2026 11h36: pronto. A validade das licenças (5 dias) segue o turismo oficial; um folheto antigo de Koror fala em 10. A contagem de medusas de set./2026 vem de um site que cita a Coral Reef Research Foundation. Visto do Brasil: vale a regra geral de 30 dias na chegada; não achei lista oficial com o nome do país.
- e132 Papua-Nova Guiné, 23/12/2026 11h40: pronto (Tavurvur e Rabaul, na Nova Bretanha do Leste). EUA no nível 3 para o país; a área não está no nível 4 nem na lista do Reino Unido, por isso segue o modelo normal. A página dos EUA mostra datas que não batem (29/4/2025 e 15/10/2026): deixei o texto sem data do aviso. Taxa do visto (50 dólares) vista em site não oficial. Último boletim público que achei do vulcão: nov./2024, atividade de fundo.
- e133 Samoa, 23/12/2026 11h43: pronto (To Sua). O turismo oficial dá entrada de 15 tala, mas visitantes de 2026 relatam 25: os dois valores estão no texto. A regra de 90 dias para brasileiros vem da regra geral (Wikipédia), sem lista oficial com o nome do país. A profundidade de 30 m é a do turismo oficial.
- e134 Tonga, 23/12/2026 11h46: pronto (Vavaʻu). A regra dos 5 metros e os preços de nadar com baleias vêm de operadores e de um guia de viagem, não do texto da lei. Dúvida: um site atribui ao governo da Espanha o limite de 30 dias para espanhóis; o texto segue o acordo Schengen de 90 dias.
- e135 Ilhas Salomão, 23/12/2026 11h51: pronto (lagoa de Marovo). Visto: regra nova desde agosto de 2026; a dispensa para Portugal, Espanha e França vem do acordo com a UE (Wikipédia), e a exigência para brasileiros vem da regra geral. A página dos EUA mostra duas datas (29/4/2025 e 15/10/2026): o texto não cita data do aviso. Preços de um guia de viagem de dezembro de 2026.
- e136 Micronésia, 23/12/2026 11h53: pronto (Nan Madol, em Pohnpei). A entrada varia nos relatos, de 7 a 28 dólares no total, sem tabela oficial: o texto cita um relato de setembro de 2025 com data. UNESCO fala em mais de 100 ilhotas e a Wikipédia em 92: o texto diz mais de 90.
- e137 Ilhas Marshall, 23/12/2026 11h59: pronto (atol de Bikini). A página da UNESCO fala em 67 testes no país e 23 no atol: o texto usa 23. A lista oficial de vistos é de março de 2024. Vacina do sarampo: os EUA dizem exigida de 6 meses a 62 anos, o Reino Unido só fala em crianças até 4 anos. Foto da UNESCO com licença CC BY-SA 3.0 IGO.
- e138 Kiribati, 23/12/2026 12h01: pronto (Kiritimati). Isenção de visto para Brasil, Portugal, Espanha e França vem da Wikipédia, que cita a ordem oficial de 2023; o PDF oficial é uma imagem e não deu para ler. A taxa para as ilhotas das aves aparece como 10 e 20 dólares australianos em fontes diferentes: ficou fora. Página dos EUA com aviso de 2/12/2024 e guia de outubro de 2026.
- e139 Tuvalu, 23/12/2026 12h12: pronto (Funafuti e a área de conservação). Visto: a página dos EUA se contradiz (visto na chegada e também pedido eletrônico antes); o texto avisa e manda escrever para a imigração. A isenção de Portugal, Espanha e França e a taxa de 100 dólares australianos vêm da Wikipédia. Fontes divergem sobre haver caixa eletrônico. Preço do passeio de um relato de agosto de 2025. Slug: funafuti.
