# Segunda leitura: calculadoras, saúde, emergência e plano (24/12/2026)
Feita por quem não escreveu os textos. Nada foi publicado, enviado ao repositório nem mexido no Webflow.

**Resultado: os 4 serviços estão LIBERADOS, já com as correções abaixo.** Os SRI novos estão em `APLICAR-SERVICOS.md`. Os SRI anteriores de calculadoras, guias-2, paises-3 e telefones-2 não valem mais.

## Erros graves (corrigidos)
1. **Raiva: o guia mandava lavar olhos e boca com água e sabão.** Agora o sabão é só para a pele e a ferida. Olhos, nariz e boca: enxaguar bem com água limpa.
   Fontes: https://www.hpsc.ie/a-z/zoonotic/rabies/factsheet/rabiesexposure-whattodo/ e https://travelhealthpro.org.uk/disease-details.php?dis=148
2. **Raiva: faltava dizer que vale ir ao médico mesmo dias depois.** Quem lesse tarde podia desistir. O CDC manda dar o tratamento completo mesmo com muito atraso.
   Fonte: https://www.cdc.gov/yellow-book/hcp/travel-associated-infections-diseases/rabies.html
3. **Canadá: a ficha e o plano davam o 911 para o país todo, e Nunavut não tem 911.** Entrou o +1 867 979 1111 embaixo de cada 911, na observação e no plano. A versão antiga já tinha esse erro, e o texto novo o reforçava (“se não souber qual usar, ligue 911”).
   Fonte: https://rcmp.ca/en/nunavut/corporate-information/contact-nunavut-rcmp

## Erros leves (corrigidos)
4. **Altitude, 2.750 m saindo de menos de 1.200 m.** O título dizia “Dá para ir em um dia, com cuidado”, e o CDC pede para evitar. De 2.743 m (9.000 pés) a 2.750 m, o título agora é “Melhor em duas noites, com cuidado”, com o aviso em destaque.
   Fonte: https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html
5. **Hipotermia.** “Tremor, mãos desajeitadas, fala enrolada **e** confusão” dava a entender que era preciso ter todos os sinais. Agora: qualquer um deles pode ser hipotermia. O NHS manda chamar socorro já na suspeita: https://www.nhs.uk/conditions/hypothermia
6. **Água, horas “6.30” ou “6,30”.** Era lido como 6,3 h. Agora pede para escrever de novo; 6h30 e 6:30 funcionam.
7. **Francês, calculadora de água.** “Malaise” não é desmaio: virou “évanouissement”.
8. **Espanhol, congelamento.** “Piel dormida” virou “entumecida” no alerta.
9. **Espanha, 900 202 202.** Estava como não confirmado. O site oficial abriu e traz o número: https://www.salvamentomaritimo.es/ . Entrou como fonte.

## Conferido e certo
- **Altitude:** 2 ou 3 noites entre 2.450 e 2.750 m, 500 m por noite acima de 3.000 m, noite extra a cada 1.000 m, risco alto acima de 3.400 m, 48 h sem álcool (CDC). Descer se não melhorar em 1 ou 2 dias, evitar no 1º trimestre da gravidez, não dormir acima de 3.000 m grávida (TravelHealthPro, que cita a OMS).
- **Calor:** 30 minutos (NHS); água fria com alguém segurando (CDC); 10h às 16h (parque Grand Canyon); gravidez (CDC).
- **Água por hora:** 0,7 a 1 litro, no máximo 1,4 (NIOSH). **Trilha:** regra da DNT, com 1,5 e 2 vezes para crianças.
- **Frio:** 37 a 39 °C, não recongelar, prazo de 48 h (CDC); não esfregar, sem álcool nem banho quente (NHS); tremor que para é piora (nidirect).
- **Malária:** até um ano depois (TravelHealthPro); morte em 24 h (OMS). **Diarreia:** mais de 3 dias (CDC). **Fervura:** 1 e 3 minutos; não tira químicos (CDC).
- **Mergulho:** 12, 18 e 24 a 48 h, 610 m, oxigênio a 100% (CDC); telefones da DAN em inglês, português e espanhol (DAN World); gravidez (DAN).
- **Canadá no mar:** os 5 números e todas as regiões batem com a guarda costeira.
- **Iêmen:** 191 (Reino Unido, Austrália) e 199 (EUA, Canadá). **Itália:** 112, e 118 onde o 112 único não funciona. **Portugal:** 112 e 214 401 919, em folheto oficial de 2017.
- **Turquia:** 112. Uma matéria de 2025 ainda descreve o 158 como ativo, integrado ao 112: https://www.haberturk.com/158-neyin-numarasi-158-numarasi-kimin-neden-arar-3802840 . Deixar só o 112 é seguro.
- **Países:** 243 antes e 243 depois. Só mudaram Canadá, Espanha, Itália, Portugal, Turquia e Iêmen; nos demais, a única diferença é o espaço fixo do francês. telefones-2 bate com paises-3 em todos.
- **Endereços:** os scripts pedem guias-2, paises-3 e telefones-2.
- **Línguas:** nos trechos alterados, números, unidades e negações batem nas 4. Diferença proposital: os telefones da DAN em português e em espanhol aparecem só nessas línguas.

## Calculadoras, à mão
- 3.650, 3,650, 1.200 e 1200 m são lidos certo. 3,5, 3.65, -5, 9000, “abc” e “8000 ft” não dão resultado.
- 2.449 m: não precisa de escala. 2.450 e 2.500: um dia, com cuidado. 2.751: 3 noites. 3.650: 4 noites. 5.000: 9 noites. 5.501: expedição, sem conta.
- 40 km com 2.000 m: dia muito longo. 60 km com crianças: não cabe em um dia.
- 6 h de calor forte: 6 litros, com aviso para não caminhar das 10h às 16h.
- Testes depois das correções: 497 de 497 (conta e dados) e 516 de 516 (tela, 4 línguas, 2 temas).

## Fica em aberto
- Quem sai do nível do mar para mais de 2.750 m recebe “noite 1 entre 2.450 e 2.750 m”. O topo da faixa encosta no limite que o CDC pede para evitar no primeiro dia. A faixa é do próprio CDC; não mudei.
- O limite de 8 horas para “dia muito longo” é escolha de quem escreveu, não da DNT.
- Portugal: não achei fonte oficial mais nova que 2017 para o 214 401 919.
- Nenhum telefone foi testado por ligação. Falta um profissional de saúde e nativos de espanhol e francês.

## Como li as fontes
- **Abertas pela ferramenta de leitura, que entrega um resumo e muitas vezes uma cópia guardada:** todas as citadas acima, mais gov.uk (Iêmen, Turquia, Espanha, Portugal, Itália), travel.gc.ca, smartraveller.gov.au e travel.state.gov (Iêmen), Hürriyet, montagna.tv, mapa.gob.es e NHS (congelamento e calor).
- **Só em trecho de busca:** Wilderness Medical Society (AAFP, 2020), UKHSA e a lista de Portugal no arquivo do fórum europeu de guardas costeiras (não abriu).
- **Não consultadas:** UIAA; NOLS e Ramblers, citadas nas calculadoras, não foram reabertas.
