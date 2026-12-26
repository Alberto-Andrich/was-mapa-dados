# Avisos importantes, lote 4 (guias 54 a 70), 26/12/2026
17 guias, 68 itens (4 línguas). A base é o texto real do CMS (26/12, 12h13) e a segunda leitura foi feita: ver `SEGUNDA-LEITURA.md`. Antes de gravar, passo 5.

| Arquivo | O que é |
|---|---|
| `textos.py` | Os avisos e as fontes nas 4 línguas |
| `APURADO.md` | Fonte por fonte: o que diz, a data e se abriu |
| `../../cms/fila/avisos-imp-4-leitura-2026-12-26.json` | Fila só de leitura (fieldData vazio) |
| `../../cms/fila/avisos-imp-4-2026-12-26.json` | Fila montada, com trava por SHA |

## Ordem
1. Rodar `gravar.py` em modo **teste** com a fila de leitura. O backup sai em `backup-webflow/cms-gravar/avisos-imp-4-leitura-2026-12-26-HHMM.json.gz`.
2. Aqui: `python3 base.py` (acha o backup sozinho, ou recebe o caminho), `python3 monta.py`, `python3 teste.py`. O `base.py` diz quais textos mudaram.
3. Reler a segurança dos que mudaram: o aviso pode já estar lá. `python3 ler.py pt SLUG`.
4. Segunda leitura dos textos.
5. `gravar.py` em modo teste com `avisos-imp-4-2026-12-26.json`, depois `python3 confere_trava.py BACKUP`. Só com PODE GRAVAR.

## Olhar com cuidado
- **Ushuaia:** o corpo em francês vai a uns 59.200 caracteres. O `galeria.py` usa 60.000 como teto.
- **Timanfaya em en e es:** HTML com aspas simples e sem `<section>`. O montador se adapta. Outros guias podem ser iguais.
- **Kaw e Rila em espanhol:** o guia usa "usted"; os outros usam "tú".
- **Zanzibar:** o Canadá diz que as correntes de retorno são comuns na Tanzânia; a agência Altezza, já citada no guia, diz que não há em Zanzibar. Ficou o aviso oficial, e o texto diz para não confiar em quem nega as correntes. Câmara hiperbárica: as fontes discordam, e o texto diz para não contar com ela.
- **Vallée de Mai:** sem aviso oficial de calor para o lugar. O texto é conselho geral com fonte de saúde.
- **Sem fonte oficial direta:** quedas na Transilvânia (imprensa citando o Salvamont), avalanche em Ushuaia (imprensa citando a Defesa Civil e a Comisión de Auxilio), temperatura do mar em Île aux Marins (Climats et Voyages).
