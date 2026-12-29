# Segunda leitura das línguas: Porto Jofre, Gombe e Andasibe (29/12/2026)
Li os três guias inteiros nas quatro línguas, no HTML de `ferramentas/cms/fila/destinos-fauna-2026-12-29-1.json`, frase a frase contra o português: corpo, título, resumo, busca, textos alternativos, legendas, fontes e dados estruturados. Sem busca na web. As trocas estão em `FAUNA-TROCAS.json`; nada foi aplicado. Outro leitor conferiu as 65: **PODE**, com 2 redações acertadas (já no arquivo).

## Veredito
| Guia | Inglês | Espanhol | Francês |
|---|---|---|---|
| Porto Jofre | PODE COM AS TROCAS (1) | PODE COM AS TROCAS (9) | PODE COM AS TROCAS (8) |
| Gombe | PODE COM AS TROCAS (2) | PODE COM AS TROCAS (13) | PODE COM AS TROCAS (14, 1 grave) |
| Andasibe | PODE COM AS TROCAS (3) | PODE COM AS TROCAS (7) | PODE COM AS TROCAS (8, 1 grave) |

São 65 trocas: 2 graves, 22 erros, 41 de língua. Frase de pergunta frequente conta duas vezes, porque está no HTML e no JSON-LD: aplicar as duas.

## Graves
1. **Gombe, francês, regra do doente.** "Malade, on reste." não diz que o doente não vai. Fica "Malade, on n’y va pas."
2. **Andasibe, francês, piscina de Rianasoa.** "à regarder plutôt qu’à essayer" perde o "não para nadar". Fica "à regarder, pas pour s’y baigner."

## Erros que pesam na segurança
- Gombe, es e fr: tinha sumido "sobre o remédio" contra a malária; "chaleco" e "gilet" não diziam que era o salva-vidas. Em francês, "Revérifiez la semaine du voyage", no ebola, não dizia o quê.
- Andasibe, en, es e fr: no conselho de não tomar banho, "lagoa" tinha virado poça ou piscina natural.
- Andasibe, es: os 7 metros valem com o lêmure no galho **acima de você**; estava "en la rama de arriba".
- Porto Jofre, fr: a frase da vacina de febre amarela estava quebrada; "y aller seul" dizia "sozinho", não "por conta própria".

## Conferido, sem troca
- Números, datas, preços, distâncias, telefones e idades: iguais nas quatro línguas, fora as dúvidas abaixo.
- Links iguais; ¿ ? em pares; espaço do francês certo; nenhum travessão no corpo (só no nome do guia e na cópia dele no JSON-LD).
- Adaptação ao leitor, não erro: febre amarela "se vier de país de risco", visto da Tanzânia sem o preço dos brasileiros (en, es, fr) e com a nota para americanos (só en).
- "Guio" sem acento, em Gombe, está certo pela regra atual do espanhol.
- "Costos" é da América, "coche" e "móvil" são da Espanha. Não mexi: é escolha da casa.

## Dúvidas no português (não corrigi)
1. **Porto Jofre, 20 minutos.** O guia dá o limite como regra do estado, inclusive no resumo, mas diz que não achou o texto oficial da resolução. Vale dizer "segundo as notícias"?
2. **Gombe, novembro.** O texto diz que chove forte de novembro a abril; a legenda dos meses põe novembro em "transição" e a chuva forte de dezembro a abril.
3. **Gombe, visto.** Só o português traz 50 dólares, para brasileiros. As outras línguas não dão preço nenhum.
4. **Gombe, Stanley.** "Acamparam em praias vizinhas às de hoje" é confuso; as três línguas repetem.
5. **Andasibe, Ida Pfeiffer.** "e no 28 atravessou o rio Mangoro": falta "dia" ("no dia 28").
6. **Andasibe, ebola.** "O estrangeiro que esteve no Congo" pode ser lido como o outro Congo. As línguas dizem "nesse país", o da frase anterior, a República Democrática.
7. **Andasibe, fonte.** A tabela "antiga e nova" está datada de 2025, mas o preço novo é de novembro de 2026: conferir o ano.

## Validação
Por programa: cada "antes" existe uma única vez no campo; nenhuma troca se sobrepõe; nenhum travessão novo; aplicadas todas em memória, as tags são as mesmas, o JSON-LD abre e as perguntas frequentes batem com o HTML. Para não voltar o erro, as mesmas trocas precisam entrar nos `.py` de `ferramentas/destinos/fauna-2026-12-29/`.
