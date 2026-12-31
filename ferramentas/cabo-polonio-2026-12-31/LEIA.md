# Guia Cabo Polonio: revisão de 31/12/2026 (preparada, nada gravado)
**APLICADA e no OFICIAL em 31/12/2026, 13h58 e 14h (Conta 2). O que segue foi escrito antes.**
**Fila:** `ferramentas/cms/fila/cabo-polonio-revisao-1.json` (4 línguas, 15 trocas em cada, mais o campo `atualizado-em`). **Desfazer:** `desfaz-cabo-polonio-revisao-1.json`, nesta pasta (copiar para a fila), ou a cópia do teste.
**Base:** cópia de 31/12/2026, que já traz as filas de 24/12 e 26/12 e a galeria. Nenhuma fila posterior tocou neste guia.
**Passos:** `gravar.py` em teste; `ferramentas/uma-foto/confere_trava.py`; gravar só com PODE GRAVAR; publicar o espelho e conferir as 4 línguas.

## Pendências
- Ponto 10 (guarda-parques e 104): fora da fila, em `grupo-b.json`.
- "Não tocar, alimentar nem socorrer": o art. 8.3 do plano só trata da zona proibida. A fonte usada para o resto é a página do Ministério do Ambiente de 14/9/2023, escrita para a gripe aviária: não se aproximar, não tocar, não alimentar, avisar as autoridades.
- 128 moradores: lido no City Population, que cita o INE. A tabela do INE não foi aberta.
- Resumo do guia (CMS) e `v1/mapa-aventura/guias/guias-1-*.json` dizem "quase sem água encanada". O Turismo Rocha diz que não há. Não mexido.
- 02911 também está no guia `colonia-del-sacramento` (4 línguas) e em `v1/emergencia/paises.json`, `paises-2.json` e `paises-3.json`, Uruguai, campo `obs`. Não mexido.
- A fonte "Conclusión: os caminhões de 30 minutos" ficou, porque descreve o que aquela página diz.

## pt
| Ponto | Antes | Depois |
|---|---|---|
| 8 moradores | cerca de 70 (Ministério do Ambiente); 95 no censo de 2011 | 128 moradores no censo de 2023; 95 no de 2011 |
| 7 farol | o farol pode ser visitado de dia. | o farol pode ser visitado. Segundo o turismo de Rocha, abre de quinta a domingo, das 10h às 13h e das 14h às 17h; não é permitido a menores de 8 anos (veja os horários do farol). |
| 3 lobos, cartão | Observe de longe, sem descer até eles. | Observe de longe, sem descer até eles: é proibido entrar na zona de proteção dos lobos. |
| 11 água, trilha | Vá com água e de | Vá com água potável e de |
| 2 arroio | cruzar o arroio Valizas: pergunte na vila como atravessar naquele dia. | cruzar o arroio Valizas. Não atravesse a nado: pode ser muito perigoso. Use um dos barcos do lugar e pergunte na vila como atravessar naquele dia. |
| 6 caminhão | em cerca de 30 minutos, em horários fixos. | , em horários fixos. A viagem leva de 20 a 30 minutos (veja a tabela de horários). |
| 5 crianças | por pessoa, grátis para menores de 5 anos, e o estacionamento, 350 pesos por dia para carros. | por pessoa, e o estacionamento, 350 pesos por dia para carros. Crianças de até 5 anos, inclusive, não pagam a passagem. |
| 3 lobos, segurança | defendem os filhotes. Não os alimente. | defendem os filhotes. É proibido entrar na zona de proteção dos lobos, para visitantes e animais de estimação. Não toque, não alimente nem tente socorrer animal silvestre, nem doente ou morto. |
| 4 bandeiras | amarela pede cuidado e verde libera. Sem salva-vidas, fique fora da água. | amarela pede cuidado e verde libera, mas não elimina o risco. Preta com raio branco: saia da praia, há tempestade elétrica. Vermelha com cruz verde: banho proibido por risco sanitário. Bandeirinha vermelha na beira: pedras submersas ou corrente de retorno, não entre ali. Sem salva-vidas, fique fora da água. |
| 11 água, segurança | leve água, chapéu e protetor solar e não ande perdido na neblina. | leve água potável, chapéu e protetor solar e não ande perdido na neblina. A vila não tem água encanada, segundo o turismo de Rocha. |
| 1 emergência | Se não completar, tente 02911. | Ligue direto, sem prefixo, ou use o aplicativo 911. |
| 9 tartaruga | como o sapinho-de-Darwin e a tartaruga-de-couro, e passam | como o sapinho-de-Darwin e o cágado Acanthochelys spixii, de água doce, chamado ali de tortuga de canaleta, e passam |
| fontes: data | Avisos e regras de segurança conferidos em 24 de dezembro de 2026. | Avisos e regras de segurança conferidos em 24 de dezembro de 2026. Emergência, travessia do arroio, caminhão, farol, moradores, bandeiras, água e fauna revistos em 31 de dezembro de 2026. |
| 8 fontes: ministério | (espécies, cerca de 70 moradores) | (espécies) |
| fontes novas | (nada) | 10 linhas novas na lista de fontes |

## en
| Ponto | Antes | Depois |
|---|---|---|
| 8 moradores | about 70 (Ministry of the Environment); 95 in the 2011 census | 128 residents in the 2023 census; 95 in the 2011 one |
| 7 farol | the lighthouse can be visited by day. | the lighthouse can be visited. According to Rocha tourism, it opens Thursday to Sunday, 10 am to 1 pm and 2 pm to 5 pm; children under 8 are not allowed (see the lighthouse hours). |
| 3 lobos, cartão | Watch from a distance, without climbing down to them. | Watch from a distance, without climbing down to them: entering the sea lion protection zone is prohibited. |
| 11 água, trilha | Take water and, ideally, | Take drinking water and, ideally, |
| 2 arroio | cross the Valizas stream: ask in the village how to cross that day. | cross the Valizas stream. Do not swim across: it can be very dangerous. Use one of the local boats and ask in the village how to cross that day. |
| 6 caminhão | in about 30 minutes, on a timetable. | in 20 to 30 minutes, on a timetable (see the timetable). |
| 5 crianças | per person, free for children under 5, and parking cost 350 pesos a day for cars. | per person, and parking cost 350 pesos a day for cars. Children up to and including 5 do not pay the fare. |
| 3 lobos, segurança | defend their pups. Do not feed them. | defend their pups. Entering the sea lion protection zone is prohibited, for visitors and pets. Do not touch, feed or try to rescue any wild animal, not even a sick or dead one. |
| 4 bandeiras | yellow means caution and green means you can swim. With no lifeguard, stay out of the water. | yellow means caution and green means you can swim, but it does not remove the risk. Black with a white lightning bolt: leave the beach, there is an electrical storm. Red with a green cross: no swimming because of a health risk. A small red flag at the water’s edge: submerged rocks or a rip current, do not go in there. With no lifeguard, stay out of the water. |
| 11 água, segurança | carry water, a hat and sunscreen, and do not wander off in fog. | carry drinking water, a hat and sunscreen, and do not wander off in fog. The village has no running water, according to Rocha tourism. |
| 1 emergência | If it does not connect, try 02911. | Dial it directly, with no prefix, or use the 911 app. |
| 9 tartaruga | such as Darwin’s toad and the leatherback turtle, and migratory | such as Darwin’s toad and the freshwater turtle Acanthochelys spixii, known there as tortuga de canaleta, and migratory |
| fontes: data | Safety advice and rules checked on 24 December 2026. | Safety advice and rules checked on 24 December 2026. Emergency number, stream crossing, truck, lighthouse, residents, flags, water and wildlife revised on 31 December 2026. |
| 8 fontes: ministério | (species, about 70 residents) | (species) |
| fontes novas | (nada) | 10 linhas novas na lista de fontes |

## es
| Ponto | Antes | Depois |
|---|---|---|
| 8 moradores | unos 70 (Ministerio de Ambiente); 95 en el censo de 2011 | 128 habitantes en el censo de 2023; 95 en el de 2011 |
| 7 farol | el faro se puede visitar de día. | el faro se puede visitar. Según el turismo de Rocha, abre de jueves a domingo, de 10 a 13 h y de 14 a 17 h; no se permite el acceso a menores de 8 años (mira los horarios del faro). |
| 3 lobos, cartão | Obsérvalos de lejos, sin bajar hasta ellos. | Obsérvalos de lejos, sin bajar hasta ellos: está prohibido entrar en la zona de protección de los lobos. |
| 11 água, trilha | Ve con agua y, mejor, | Ve con agua potable y, mejor, |
| 2 arroio | cruzar el arroyo Valizas: pregunta en el pueblo cómo cruzarlo ese día. | cruzar el arroyo Valizas. No lo cruces a nado: puede ser muy peligroso. Usa uno de los botes del lugar y pregunta en el pueblo cómo cruzarlo ese día. |
| 6 caminhão | en unos 30 minutos, con horarios fijos. | , con horarios fijos. El viaje lleva de 20 a 30 minutos (mira la tabla de horarios). |
| 5 crianças | por persona, gratis para menores de 5 años, y el estacionamiento, 350 pesos por día para autos. | por persona, y el estacionamiento, 350 pesos por día para autos. Los niños de hasta 5 años, inclusive, no pagan el pasaje. |
| 3 lobos, segurança | defienden a sus crías. No les dé de comer. | defienden a sus crías. Está prohibido entrar en la zona de protección de los lobos, para visitantes y mascotas. No toques, no alimentes ni intentes socorrer a ningún animal silvestre, tampoco si está enfermo o muerto. |
| 4 bandeiras | amarilla pide cuidado y verde lo permite. Sin guardavidas, quédate fuera del agua. | amarilla pide cuidado y verde lo permite, pero no elimina el riesgo. Negra con rayo blanco: sal de la playa, hay tormenta eléctrica. Roja con cruz verde: baño prohibido por riesgo sanitario. Banderín rojo en la orilla: rocas sumergidas o corriente de retorno, no entres ahí. Sin guardavidas, quédate fuera del agua. |
| 11 água, segurança | lleva agua, sombrero y protector solar, y no se pierda en la niebla. | lleva agua potable, sombrero y protector solar, y no te pierdas en la niebla. El pueblo no tiene agua corriente, según el turismo de Rocha. |
| 1 emergência | Si no conecta, prueba con 02911. | Llama directo, sin prefijo, o usa la aplicación 911. |
| 9 tartaruga | como el sapito de Darwin y la tortuga laúd, y pasan | como el sapito de Darwin y la tortuga de canaleta (Acanthochelys spixii), de agua dulce, y pasan |
| fontes: data | Avisos y reglas de seguridad verificados el 24 de diciembre de 2026. | Avisos y reglas de seguridad verificados el 24 de diciembre de 2026. Emergencias, cruce del arroyo, camión, faro, habitantes, banderas, agua y fauna revisados el 31 de diciembre de 2026. |
| 8 fontes: ministério | (especies, unos 70 habitantes) | (especies) |
| fontes novas | (nada) | 10 linhas novas na lista de fontes |

## fr
| Ponto | Antes | Depois |
|---|---|---|
| 8 moradores | environ 70 (ministère de l’Environnement) ; 95 au recensement de 2011 | 128 habitants au recensement de 2023 ; 95 à celui de 2011 |
| 7 farol | le phare se visite de jour. | le phare se visite. Selon l’office de tourisme de Rocha, il ouvre du jeudi au dimanche, de 10 h à 13 h et de 14 h à 17 h ; il est interdit aux moins de 8 ans (voir les horaires du phare). |
| 3 lobos, cartão | Observez-les de loin, sans descendre jusqu’à eux. | Observez-les de loin, sans descendre jusqu’à eux : il est interdit d’entrer dans leur zone de protection. |
| 11 água, trilha | Emportez de l’eau et, idéalement, quelqu’un qui connaît le chemin. | Emportez de l’eau potable et partez, idéalement, avec quelqu’un qui connaît le chemin. |
| 2 arroio | traverser le ruisseau Valizas : demandez au village comment passer ce jour-là. | traverser le ruisseau Valizas. Ne le traversez pas à la nage : cela peut être très dangereux. Prenez une des barques sur place et demandez au village comment passer ce jour-là. |
| 6 caminhão | en une trentaine de minutes, à heures fixes. | en 20 à 30 minutes, à heures fixes (voir le tableau des horaires). |
| 5 crianças | par personne, gratuit pour les moins de 5 ans, et le parking 350 pesos par jour pour une voiture. | par personne, et le parking 350 pesos par jour pour une voiture. Les enfants jusqu’à 5 ans inclus ne paient pas le trajet. |
| 3 lobos, segurança | défendent leurs petits. Ne les nourrissez pas. | défendent leurs petits. Il est interdit d’entrer dans leur zone de protection, pour les visiteurs comme pour les animaux de compagnie. Ne touchez pas, ne nourrissez pas et n’essayez pas de secourir un animal sauvage, même malade ou mort. |
| 4 bandeiras | vert, baignade possible. Sans sauveteur, restez hors de l’eau. | vert, baignade possible, mais le risque ne disparaît pas. Noir avec un éclair blanc : quittez la plage, il y a un orage. Rouge avec une croix verte : baignade interdite pour risque sanitaire. Petit drapeau rouge au bord de l’eau : rochers immergés ou courant de retour, n’entrez pas là. Sans sauveteur, restez hors de l’eau. |
| 11 água, segurança | emportez eau, chapeau et crème solaire, et ne vous égarez pas dans le brouillard. | emportez eau potable, chapeau et crème solaire, et ne vous égarez pas dans le brouillard. Le village n’a pas d’eau courante, selon l’office de tourisme de Rocha. |
| 1 emergência | Si l’appel ne passe pas, essayez le 02911. | Appelez directement, sans préfixe, ou utilisez l’application 911. |
| 9 tartaruga | comme le crapaud de Darwin et la tortue luth, et des | comme le crapaud de Darwin et la tortue d’eau douce Acanthochelys spixii, appelée sur place tortuga de canaleta, et des |
| fontes: data | Avis et règles de sécurité vérifiés le 24 décembre 2026. | Avis et règles de sécurité vérifiés le 24 décembre 2026. Urgences, traversée du ruisseau, camion, phare, habitants, drapeaux, eau et faune revus le 31 décembre 2026. |
| 8 fontes: ministério | (espèces, environ 70 habitants) | (espèces) |
| fontes novas | (nada) | 10 linhas novas na lista de fontes |
