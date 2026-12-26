# Segunda leitura das fichas de castelos (26/12/2026)
**PODE PUBLICAR com a v107 (não com a v106).** Nada foi publicado. Quem leu não escreveu a tradução.

## Arquivos novos em `v1/mapa-aventura/`
| Arquivo | integrity |
|---|---|
| `mapa-castelos-v5.json` | `sha384-nm2f4gFy5LIrh8iz6gKUJQC67sFGNlhlx64IT7+onXFG2+Kk4FW8cmqj2boTz5Fl` |
| `mapa-aventura-v107.js` | `sha384-9D8GtD5na6PAZqOOHGFq6M8/6W/k9GFKJV3IYHqa++st/c0b7qBFiag5JfpRPeF5` |

Gerador: `gerar_v5.py`. Teste: `node teste/teste_v5.js`. v4 e v106 não foram tocados.
**Ordem:** enviar os dois, esperar 200 no `.json` e só então trocar no rodapé `mapa-aventura-v106.js` por `mapa-aventura-v107.js`. **Desfazer:** voltar para a v106.

## Leitura do francês
As 30 fichas foram lidas contra o português, pela tabela do LEIA. Sentido, números, séculos e nomes próprios certos. Avisos de Irã, Síria e Etiópia com a mesma força nas duas línguas. Só duas frases mudaram, por serem decalque do português: Alhambra ("commença la construction de la forteresse-palais") e Casa da Torre ("entreprit en 1551 la construction de").

## Avisos de viagem
| Ficha | O que entrou | Fontes abertas em 26/12/2026 |
|---|---|---|
| Masada | Aviso nas 4 línguas, mesmo formato dos outros três: EUA nível 3 de 4, Reino Unido contra viagens a partes do país, Canadá contra viagens não essenciais, risco de ataques, voos e fronteiras | [EUA](https://travel.state.gov/content/tsg_aem/us/en/home/international-travel/travel-advisories/destination.isr.html) (emitido em 23/10/2026), [Reino Unido](https://www.gov.uk/foreign-travel-advice/israel) (atual em 26/12/2026), [Canadá](https://travel.gc.ca/destinations/israel-the-west-bank-and-the-gaza-strip) (29/07/2026) |
| Castillo San Felipe de Barajas | **Também estava sem aviso.** Colômbia é nível 3 de 4 | [EUA](https://travel.state.gov/content/tsg_aem/us/en/home/international-travel/travel-advisories/destination.col.html) (31/03/2026), [Reino Unido](https://www.gov.uk/foreign-travel-advice/colombia) (atual em 25/12/2026) e [riscos por região](https://www.gov.uk/foreign-travel-advice/colombia/regional-risks) |

- As páginas vieram de cópia guardada pela ferramenta, lida entre 25 e 26/12, exceto a do Canadá, cuja cópia não traz data. Nenhuma das três fala de Masada pelo nome.
- O aviso de San Felipe é do tipo leve (`lv`), já usado em Wadi Rum: a ficha está ligada ao guia de Cartagena, e o aviso comum apagaria o resumo do guia no mapa. **Efeito a saber:** o card do guia de Cartagena no mapa também passa a mostrar a caixa de aviso.
- Demais países dos castelos: nenhum outro em nível 3 ou 4. Lidos na [lista dos EUA](https://travel.state.gov/content/travel/en/traveladvisories/traveladvisories.html/): Índia, Sri Lanka, Marrocos, Gana e Brasil, nível 2. Os europeus, o Japão e Porto Rico não estão na lista de nível 3 e 4 que foi lida (a leitura parou perto do fim da página). Não há castelo no Líbano, Paquistão, Mali, Iêmen ou Venezuela.

## Fatos
| Ficha | Antes | Agora | Fonte oficial aberta |
|---|---|---|---|
| Arg-e Bam | Sem o terremoto | "Muito danificada pelo terremoto de dezembro de 2003 e passou por obras de estabilização e restauro" | [Unesco, estado de conservação 2013](https://whc.unesco.org/en/soc/1847) |
| Amber | séc. XVII | séc. XVI–XVII; Man Singh a partir de 1592, Jai Singh I no século XVII | [Turismo da Índia](https://www.incredibleindia.gov.in/en/rajasthan/jaipur/amber-fort) e [Unesco](https://whc.unesco.org/en/list/247/) |
| San Felipe de Barajas | 1639 | Ordem de 1647, primeira parte pronta em 1657 | [Gestora das fortificações](https://fortificacionescartagena.com.co/?p=4581); [turismo da Colômbia](https://colombia.travel/en/cartagena-de-indias/san-felipe-castle) confirma 1657 |
| Castelo dos Mouros | séculos VIII e IX | por volta do século X | [Parques de Sintra, gestora](https://parquesdesintra.pt/media/k32p00j4/mouros_pt.pdf). O Visit Portugal diz VIII, segundo a primeira leitura; ficou a gestora, que escava o lugar |
| Alcázar de Segóvia | Incêndios no século XIII e em 1862 | Incêndios em 1681 e em 1862 | [Publicação do próprio Alcázar](https://www.alcazardesegovia.com/wp-content/uploads/2025/06/la_fortaleza_del_alcazar.pdf): o desabamento de 1258 foi em outro palácio, e não há incêndio no século XIII no trecho lido |

**Sem fonte oficial, ficaram como estavam:** Bam "a maior construção de adobe do mundo" (a Unesco não afirma isso na página aberta; o dossiê do Irã diz "considerada a maior", visto só no resumo da busca); Mouros refeito em 1375; mão de obra escravizada e túneis de San Felipe ligando as defesas; Alhambra, Colombo apresentou os planos lá; Casa da Torre, torre hexagonal hoje capela.

## Reportagem Muralhas (`/mundo-was/castles`)
**Não deu para ver.** A página pública mostra só a contagem regressiva do portal, e o texto não está no repositório. Antes de abrir o portal, procurar nela, nas 4 línguas: Alhambra (17 de abril é em Santa Fé), Pena (segundo ponto mais alto), e agora também Amber, San Felipe, Mouros, Segóvia, Bam e os avisos de Masada e Colômbia. O guia da Alhambra já diz Santa Fé.

## Prova
`node --check` certo. Carregador verdadeiro, v106 contra v107, nas 4 línguas: mesma estrutura fora os 2 avisos, 0 traduções perdidas em en, es e fr, números e séculos iguais ao português, outras 11 camadas idênticas. Os 2 avisos saem na língua certa pela função do mapa.
**Não conferido:** mapa aberto em navegador, claro e escuro, celular. Nenhum estilo novo: a caixa de aviso é a que já existe.
