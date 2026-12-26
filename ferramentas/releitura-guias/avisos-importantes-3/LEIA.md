# Avisos que faltavam, guias 37 a 53 das "Importantes" (26/12/2026)
**Nada gravado no site. Falta a segunda leitura, por quem não escreveu.** Textos e fontes: `textos.py`. Notas de apuração: `APURADO.md`.
Fila: `ferramentas/cms/fila/avisos-imp-3-2026-12-26.json` (17 guias, 4 línguas, 68 itens). Hoje está marcada NAO GRAVAR: a base é cópia do repositório.

## Passos
1. `gravar.py` em modo TESTE com `ferramentas/cms/fila/avisos-imp-3-leitura-2026-12-26.json` (só leitura) e trazer o backup para `backup-webflow/cms-gravar/`.
2. Aqui: `python3 base.py` (acha o backup sozinho; ou passe o caminho). Ele lista os guias que mudaram. "na SEGURANCA": reler, porque o aviso pode já estar lá.
3. `python3 monta.py` e `python3 teste.py`.
4. Segunda leitura. Depois `gravar.py` em modo TESTE com a fila avisos-imp-3, `python3 confere_trava.py BACKUP`, e gravar só com PODE GRAVAR.

## Conferir na segunda leitura
- As páginas foram abertas por ferramenta de resumo, muitas em cópia guardada. Não vi os originais inteiros.
- **Só imprensa:** Colca (Andina), Machu Picchu, queda (Andina), Vernazza (GreenMe), afogamento no Le Morne (AllAfrica), Imlil (Hespress), Tompkins (Notife). Tudo dito no texto, menos o Notife, que está só na lista.
- **Carretera Austral:** a regra de banho é do verão 2025-2026. Não achei a de 2026-2027, e o texto diz isso.
- **Cinque Terre:** allertaliguria.regione.liguria.it não abriu; o endereço aparece em documentos da prefeitura de Gênova, só vistos na busca.
- **Le Morne:** o Canadá fala da costa de Maurício em geral, não da lagoa. O caso de março não cita corrente.
- **Mayotte:** corrente e tubarão sem fonte oficial, dito no texto. CDC contra França e Canadá sobre o remédio.
- **Tintamarre:** câmara não confirmada em Saint-Martin. Saba operava em 2016 (DAN); Guadalupe só em papel de 2014. Não citei.
- **Larvotto:** o CHU de Nice lista o serviço hiperbárico, mas a página não diz se atende urgência 24 horas.
- **Manu:** o regulamento de 2007 foi trocado por outro em 2016 (Resolução 041-2016), que não abri: por isso "já proibia". O guia diz "não nade sem o guia liberar"; o aviso é mais rígido para os lagos.
- **Iguaçu:** quati já estava avisado; escrevi só onça, macaco e raiva. O guia das onças é de 2018, do WWF com pesquisadores.
- **Machu Picchu:** altitude já está na Segurança. Não repeti.
- **Santa Helena:** só ondulação; não achei fonte sobre corrente (o Reino Unido fala de Ascensão).
- **Conselhos de bom senso, sem fonte própria:** boiar e sair de lado na corrente; lado da montanha para cruzar mulas; segurar as crianças; não virar as costas para as ondas; sair do leito se a água ficar barrenta; não pôr todo o peso no corrimão; barco de apoio no kitesurf; sentar e segurar no bote; perguntar ao operador do Manu sobre remoção.
- Tema claro e escuro: não vi na tela. Só classes que o guia já tem.
