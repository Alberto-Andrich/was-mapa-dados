# wildlife-comebacks-2026: segunda leitura (25/12/2026)

Aprovado com correções. Nada foi gravado no CMS nem publicado; v1/ não foi tocado.
Onde este arquivo e TEXTO.md diferem, vale trocas-final.json (gerado por montar-fila.py a partir de trocas.json).
As páginas foram lidas pelo WebFetch, que devolve resumo e trechos curtos, às vezes de uma cópia guardada de dias antes.

## Vereditos dos fatos

| Fato | Veredito | Trecho ou dado da fonte |
|---|---|---|
| Baleia-sei: "em perigo" para "vulnerável", 3/12/2026 | CONFIRMADO | IUCN, iucn.org/node/48190; nomes e categorias também nas versões es e fr |
| 15 mil para 45 mil adultos | CONFIRMADO, como projeção | IUCN: "from a low of around 15,000 mature individuals in the mid-1970s to around 45,000 in 2026" |
| 50% a 70% abaixo de 1956; centenas de milhares caçadas | CONFIRMADO | mesma página |
| Comissão baleeira: mais de 30 mil no Pacífico Norte; falta dado no Atlântico Norte; pouco se sabe do Sul | CONFIRMADO | iwc.int, population-status, sem data |
| IUCN e comissão divergem no recorte | O texto mostra as duas | uma é projeção mundial de adultos; a outra, estimativa de um oceano |
| Cota japonesa de 56 | CONFIRMADO; ficou "56 baleias-sei" | Agência de Pesca do Japão. Há cota de outras espécies |
| Órix: "vulnerável" (2011) para "quase ameaçado"; mais de 1.200 adultos; 4 países | CONFIRMADO | IUCN: "there are now more than 1,200 mature individuals living in the wild" |
| Mais de 3 mil na Arábia Saudita | CONFIRMADO, FONTE TROCADA | Sabq não diz de quem é o número. O Ajel (27/8/2026) atribui 3.064, em 11 áreas, ao centro nacional de vida selvagem. O texto agora diz "em 11 áreas" |
| Tigres: países onde cresce | CONFIRMADO | WWF: "Tiger numbers are on the rise in Bhutan, China, India, Nepal, Russia and Thailand" |
| Laos | O TEXTO NO AR ESTÁ ERRADO; correção mantida | KPL (7/1/2026): "no confirmed scientific evidence of wild tigers in Laos since 2013". A Al Jazeera cita o Laos por compromisso de proteção, não por aumento |
| 5.574 e cerca de 5.700 | CONFIRMADO, as duas versões ficam | WWF (11/9/2023) e IISD sobre o relatório de 2026 |
| Gorilas | 1.063 | IGCP: 459 (Bwindi, 2018) mais Virunga (2015). "Mais de 1.100" só na Al Jazeera. O resultado do novo censo não apareceu na busca; em 24/2/2026 saiu só o de chimpanzés |
| 73% | CONFIRMADO, como média | WWF: "73% decline in the average size of monitored wildlife populations"; 7% estáveis e 43% crescendo. Ficou "cerca de metade" |
| Licença em Uganda em 2027 | US$ 800; US$ 600 em abril, maio e novembro | Tarifa oficial da UWA, janeiro de 2027 a junho de 2028. Habituação: US$ 1.800. US$ 1.000 é o preço da habituação para outros países da África |
| Malvinas: turismo de observação | CORRIGIDO | O plano de 2024 cita passeios de barco pouco frequentes; o texto dizia só "algo a desenvolver" |
| Açores, Wadi Rum, Dubai | CONFIRMADO | Açores: picos por som, primavera e outono. Dubai: fonte de 2023 |

## O que acrescentei

1. **Aviso de viagem no item dos gorilas (o mais importante).** O texto convidava para Uganda e Ruanda sem dizer que, em 25/12, os EUA pediam para não viajar a Uganda (nível 4) e para reconsiderar Ruanda (nível 3), nem que o Canadá pede para evitar viagem não essencial a Uganda. Ebola: acabou em Uganda em 27/8, segue no Congo. O Reino Unido manda evitar passeios que cruzam para o Congo.
2. **Nível 3 dos EUA para Jordânia e Emirados**, com data, no item do órix.
3. **Fecho da lista "Onde ver"**: confirmar com autoridades, parque, guias e agências. O aviso geral "Antes de ir" do site também entra sozinho em /radar/*, segundo ferramentas/aviso-aventura/LEIA.md.
4. Sete fontes desses avisos.

## Decisões sobre os 6 pontos do autor

1. **Laos:** sai da lista. A agência oficial do país nega registro desde 2013.
2. **Gorilas:** 1.063 no quadro e "passaram de mil" no texto. É a soma dos censos publicados. Trocar quando sair o censo de Bwindi de 2025.
3. **73%:** é média do tamanho das populações, de 1970 a 2022. O texto diz isso e explica o que não é.
4. **Título da página:** manter. É a chave das traduções francesas (radar-fr.json usa o título em português) e continua verdadeiro.
5. **Cartão:** sai "mais chances de encontros". Frases finais:
   - pt: Boa notícia para quem gosta de ver animais na natureza, e mais um motivo para viajar com responsabilidade.
   - en: Good news for anyone who loves seeing animals in the wild, and one more reason to travel responsibly.
   - es: Buena noticia para quien disfruta viendo animales en la naturaleza, y un motivo más para viajar con responsabilidad.
   - fr: Bonne nouvelle pour ceux qui aiment voir des animaux dans la nature, et une raison de plus de voyager de manière responsable.
   - No espanhol, "órice árabe" virou "órix de Arabia", o nome usado pela IUCN e pela página.
6. **Foto:** fica sem foto nova. Não impede publicar; é melhoria futura.

## Bwindi (guia)

Errado: "há fontes que anunciam US$ 1.000" a partir de 2027. A fonte era o site 4x4 Uganda, que depois publicou que o preço não subiu. São 8 trocas por língua: preço, habituação, fontes e data de conferência dos preços.
Base: corpo de avisos-abertura-1.json (24/12), o mais novo do repositório. A data "atualizado-em" do guia não foi mudada.
O preço de US$ 1.500 da habituação até dezembro de 2026 vem de operadoras, e o texto diz isso.

## Passo a passo para aplicar

1. "CMS gravar" com radar-comebacks-2026-12-25.json em modo teste; se passar, gravar. Repetir com bwindi-licenca-2026-12-25.json. Se um "antes" não existir uma única vez no CMS, nada é gravado.
2. radar-comebacks-campos-2026-12-25.json: **ler o CMS antes.** Rodar em modo teste, abrir a cópia gerada em backup-webflow/cms-gravar e comparar com "antes_esperado". O gravar.py NÃO confere isso sozinho. Se titulo-seo, descricao-seo e atualizado-em baterem, gravar. Rodar depois do passo 1.
3. Na mesma cópia, ler o campo "resumo" (não está no repositório). Se tiver "mais chances de encontros", trocar pela frase do cartão.
4. Publicar o espelho e olhar a página em 2 línguas, claro e escuro. O item dos gorilas ficou longo: ver no celular.
5. Copiar radar-dados-novo.json e radar-fr-novo.json por cima dos dois arquivos de v1/radar, juntos. São arquivos vivos, de endereço fixo. Antes, rodar montar-fila.py de novo se alguém tiver mexido neles.
6. Na próxima geração da busca, atualizar título e descrição em v1/busca/indice.json.

Desfazer: cópia do gravar.py em backup-webflow/cms-gravar; radar-dados.json e radar-fr.json pelo git.

## Provado por script

Cada "antes" existe uma vez no corpo do repositório, no original e na sequência; nada muda fora das trocas; etiquetas e fotos iguais; sem travessão longo. Em radar-dados-novo.json e radar-fr-novo.json só este assunto muda. Os corpos montados do Radar foram lidos de ponta a ponta nas 4 línguas; no guia de Bwindi, li os trechos trocados.

## Não conferido

- CMS e página no ar: não abri.
- Fichas das espécies em iucnredlist.org: só o comunicado.
- Tamar, reservas da Índia e Chitwan, "licenças pagam guardas-parque", atum e elefantes: não reabri as fontes dos trechos antigos.
- Reservas e operadores de Dubai hoje; a página dos EUA para os Emirados (o nível 3 vem do The National de 24/12).

## Visto de passagem

- O guia de Bwindi diz "os censos de 2018 contaram 1.063". São os de 2015 (Virunga) e 2018 (Bwindi). Não entrou na fila, que é só do preço.
- O texto cita data e nível dos avisos: reler até 24/1/2027.
