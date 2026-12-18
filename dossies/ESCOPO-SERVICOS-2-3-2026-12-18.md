# Escopo dos serviços 2 e 3 da WAS (18/12/2026, 13h45 Brasília)

Situação: aguardando aprovação do Alberto. Nada foi construído.

## Serviço 2: Permissões e burocracia por destino

**O que é:** uma página por país (e um bloco dentro de cada destino) dizendo o que a pessoa precisa para entrar e para fazer a aventura ali: visto, validade do passaporte, seguro obrigatório, formulários de chegada, taxas, e as licenças de aventura (trekking, montanha, parques, mergulho, Antártica).

**Duas camadas de dados:**
1. **Entrada no país (automática).** Base aberta "Entry Requirements Dataset" (TravelRequirements.info, licença CC BY 4.0, GitHub `travel-requirements/entry-requirements`): 199 países × 199 passaportes, cada fato com a URL da fonte oficial e a data da última conferência. Traz visto, validade do passaporte, vacinas, seguro, passagem de volta, alfândega, multas por excesso de estadia. Crédito obrigatório.
   - A pessoa escolhe o passaporte (Brasil já vem marcado) e vê o que vale para ela.
2. **Licenças de aventura (curadoria WAS).** Não existe base aberta. Pesquisa nossa, por destino, com fonte oficial: ex. Nepal (permissão do parque e cartão TIMS), Aconcágua, Kilimanjaro, Denali, Galápagos, Torres del Paine, Antártica, Svalbard. Começa pelos destinos que já estão no site.

**Páginas:** `/servicos/burocracia` (busca por país, mapa-múndi da WAS colorido pela exigência de visto para o passaporte escolhido) + uma ficha por país + bloco "Burocracia" em cada página de destino.

**Atualização:** workflow no GitHub, como o Alerta WAS. Semanal: baixa a base, compara, registra o que mudou. Licenças de aventura: revisão a cada 6 meses, com data visível ("conferido em…").

**Ligações:** destinos, países, Alerta WAS (aviso de segurança aparece junto), Saúde do viajante.

**Riscos:**
- A base é em inglês: tradução para PT, ES e FR é nossa (automática na estrutura, revisada nos textos).
- A última atualização pública da base é de 26/10/2026, e o próprio relatório dela marca parte dos fatos como "fraco" ou "sem confirmação". Mostrar sempre a fonte e a data, e o aviso: "confirme no consulado ou site oficial antes de viajar".
- Regras mudam sem aviso (ex.: autorizações eletrônicas novas na Europa e no Reino Unido).

**Etapas:** 1) piloto com 10 países dos destinos atuais; 2) os 199 países; 3) licenças de aventura destino a destino; 4) bloco nos destinos.

## Serviço 3: Saúde do viajante

**O que é:** por país e por destino, o que a pessoa precisa saber de saúde antes de ir: vacinas exigidas (febre amarela com certificado internacional), vacinas recomendadas, malária, altitude, riscos do lugar (calor, frio, água, mergulho) e seguro com resgate.

**Dados e fontes:**
- **Febre amarela:** lista oficial da OMS (Anexo 1 do International Travel and Health), já organizada na mesma base aberta do serviço 2.
- **Vacinas e malária por país:** CDC Yellow Book 2026 e páginas de destino do CDC (governo dos EUA, domínio público), conferidos com a OMS e o NaTHNaC (Reino Unido). Para quem sai do Brasil: Ministério da Saúde e Anvisa (onde tirar o certificado de febre amarela).
- **Altitude (automática):** pela altitude de cada destino WAS. Acima de 2.500 m, aviso de mal da altitude com orientação de aclimatação do CDC; acima de 3.500 m e 5.500 m, avisos mais fortes.
- **Surtos ao vivo:** não duplicar. Vem do Alerta WAS (OMS), com link.
- **Seguro:** texto geral (o que olhar: resgate em montanha e helicóptero, altitude máxima coberta, esportes de aventura, repatriação) e os países onde é obrigatório (dado da base do serviço 2). Sem indicar marcas; se um dia houver parceiro, ele vem identificado como parceiro.

**Páginas:** `/servicos/saude-do-viajante` (busca por país, mapa de febre amarela e malária no mapa da WAS) + ficha por país + bloco "Saúde" em cada destino + guias curtos fixos (altitude, malária, água, frio e calor, mergulho, kit de saúde).

**Aviso fixo em toda página, nas 4 línguas:** "Informação geral, não substitui consulta médica. Procure um serviço de medicina do viajante de 4 a 8 semanas antes da viagem."

**Atualização:** febre amarela e malária, revisão mensal automática contra as fontes (a OMS publica pouco; o CDC muda mais). Guias fixos, revisão anual.

**Riscos:** saúde é tema sensível. Nenhuma dose, remédio ou esquema de profilaxia na página: só "converse com o médico sobre profilaxia de malária". Sempre fonte e data.

**Etapas:** 1) guias fixos e aviso de altitude nos destinos; 2) febre amarela e malária por país; 3) bloco Saúde nos destinos; 4) ligação com o Alerta.

## Comum aos dois

- 4 línguas, temas claro e escuro, SEO por página, menu Serviços (versão nova do menu), seção "Outros serviços da WAS" no fim.
- Um mapa só por página, sempre o mapa da WAS.
- Perguntas ao Alberto: 1) aprova os dois escopos? 2) o passaporte padrão é o brasileiro, com escolha dos outros? 3) quer começar pelo piloto de 10 países?
