# Segunda leitura: Himalaia, Hunza e K'gari (25/12/2026, noite)

**Nada foi gravado no CMS nem publicado, e `v1` não mudou.** Os textos finais montados estão em `ferramentas/radar-himalaia-2026-12-25/corpos/` (12 páginas). A lista das trocas está em `trocas-final.json`, na mesma pasta. Onde este arquivo difere da primeira leitura, vale este.

"Abri" = página lida pelo WebFetch, que devolve um resumo e às vezes uma cópia guardada (data entre colchetes). "Busca" = só o trecho do resultado.

## Vereditos

| Item | Veredito | Reler |
|---|---|---|
| Himalaia no Radar | **APROVADO COM MUDANÇAS**, gravar já | 2/1/2027 |
| Hunza | **APROVADO COM MUDANÇAS**, gravar já | 30/12 |
| K'gari | **APROVADO COM MUDANÇAS**, só em 30/12 | 30/12, antes de gravar |

## O que conferi e o que mudei

### Himalaia
- **Desaparecidos declarados mortos: confirmado.** São 3.915, 623 deles estrangeiros, em 2/12/2026. Annapurna Express (abri) e AFP no Inquirer (abri [25/12]), que cita o chefe da autoridade de desastres. Não abri o comunicado oficial.
- **O total de mortos não é uma soma exata.** A primeira versão dizia que o total "passou de 5.300", sem ressalva. O chefe da autoridade de desastres disse à AFP que pode haver repetição com os corpos já achados. The Nation (Tailândia) diz o mesmo (abri [24/12]). Totais publicados: 5.366 (AFP no Khaleej Times, abri [25/12]) e 5.379 (título do Annapurna Express). O texto agora mostra as duas pontas e a ressalva, e cita à parte os números da China: 43 mortos e 519 desaparecidos.
- **Langtang: confirmado.** A TAAN indica Dhunche ou Thulo Syabru (OnlineKhabar, 23/10, abri). A agência Access Nepal Tour diz o mesmo em 15/12 (abri).
- **"Abertos e seguros" saiu.** O OnlineKhabar diz que a TAAN pediu cautela. Ficou "abertos, com pedido de cautela".
- **Ponte de Syabrubesi: em obras em 24/12**, com previsão de sete dias, de um diretor do Departamento de Estradas (Ratopati, abri [25/12]). O prazo não entrou no texto, porque a obra já atrasou.
- **Tsum: não confirmado por fonte oficial.** Só uma agência, que cita a TAAN, dá a reabertura em 25/10 (abri [25/12]). No mesmo dia, a área de conservação do Manaslu falava em mais 8 a 10 dias (Kathmandu Post, abri). O texto mostra as duas versões e manda perguntar antes de pagar. O Rising Nepal de 12/12 (abri) fala de Tsum como atração, sem dizer se está aberto.
- **EUA: confirmado.** Nível 2 e "não viaje" à área de Rasuwagadhi, Timure e Syafrubesi e à fronteira, 4/9/2026 (abri [24/12]). Corrigi a data de consulta para 24/12.
- **Canadá: confirmado.** Alerta do rio Trishuli retirado em 7/12 (abri [25/12]). Acrescentei que o país inteiro segue com pedido de muita cautela.
- **Guia: a frase estava errada.** Dizia que Canadá e Reino Unido proíbem caminhar sozinho. Agora: Canadá e EUA falam em guia licenciado; o Reino Unido, em guia ou carregador (abri [25/12]). A recomendação é ir com guia.
- **Acrescentado:** confirmar estrada, pontes, trilha e pousadas com autoridades e agência dois ou três dias antes.

### Hunza
- **Confirmado:** o serviço de meteorologia (PMD) avisou de neve até 27/12, com risco de deslizamento e avalanche em Gilgit-Baltistan (Dawn, 23/12, abri).
- **Confirmado:** estrada fechada por deslizamento em Hassanabad (Dawn, 11/12, abri [18/12]) e neve atrapalhando o alto Hunza e Gojal (The Nation, 22/12, abri). Em Hassanabad a causa foi chuva, não neve. O texto separa as duas coisas e diz que vem da imprensa.
- A primeira versão não trazia as fontes: entraram três. A data de conferência ganhou "neve e estradas, em 25 de dezembro".
- Não achei notícia do estado da estrada em 25/12.

### K'gari
- **Confirmado:** alerta das marés de 23 a 29/12 na lista do parque (abri metade da página).
- **Acrescentado:** a maré mais alta do verão de 2027 em Waddy Point é prevista para 23/1/2027 (Maritime Safety Queensland, abri). A frase sem data da primeira versão escondia isso.
- O guia já manda dirigir só nas duas horas antes e depois da maré baixa.

## Leitura das 4 línguas
Li as 4 línguas montadas dos três textos: o corpo e as fontes (nas de Hunza e K'gari em en, es e fr pulei linhas muito curtas, como rótulos). O português de Hunza e K'gari li na base, mais as trocas. Mesmo conteúdo nas quatro, sem travessão longo. Os três textos mandam confirmar com fontes oficiais; Himalaia e Hunza citam também a agência. Não verifiquei nas páginas se o aviso geral "Antes de ir" aparece.

Diferença antiga, que não mexi: em inglês e espanhol, o corpo do Himalaia não tem o selo de tendência e datas.

## Provas por script
`python3 ferramentas/radar-himalaia-2026-12-25/montar-fila.py` confere: cada "antes" existe uma única vez, no original e na sequência; as etiquetas HTML e as fotos ficam iguais; nenhum travessão longo entrou. Trocas por língua: Himalaia 11 (pt), 10 (en), 10 (es) e 12 (fr); Hunza 3; K'gari 2.

Bases usadas:
- Himalaia: `trafego-corpos-otimiza-2026-12-22-0144`. É de 22/12, e não há cópia mais nova: **o modo teste é obrigatório**.
- Hunza: cópia das 20h16 de 25/12 com as trocas de `avisos-gilgit-2026-12-25.json`.
- K'gari: `destinos-2026-12-25-kgari-1.json`. As cópias do CMS guardaram o corpo vazio, de antes da criação.

## Passo a passo

### Agora
1. "CMS gravar" com `himalaia-2026-12-25.json`, em teste e depois gravar. Se algum "antes" não bater, nada é gravado: parar e olhar.
2. O mesmo com `hunza-neve-2026-12-25.json`. Não precisa de fila de campos: a fila de Gilgit já pôs `atualizado-em` em 25/12, e o resumo continua certo.
3. Ler no CMS `atualizado-em` e `revisar-ate` do Himalaia. O primeiro deve ser 5/12. O segundo não existe no repositório (`null` na fila quer dizer "não sei"). O `gravar.py` não confere `antes_esperado`: a conferência é de quem roda.
4. Rodar `himalaia-campos-2026-12-25.json` (`atualizado-em` 25/12, `revisar-ate` 2/1). O resumo não muda.
5. Publicar o espelho e olhar as duas páginas em claro e escuro, em pelo menos duas línguas.
6. Copiar `ferramentas/radar-himalaia-2026-12-25/radar-dados-novo.json` sobre `v1/radar/radar-dados.json`. Muda só a data do Himalaia. Se alguém mexeu no arquivo depois, rodar o script de novo antes. `radar-fr-novo.json` é igual ao atual: não precisa copiar.

### Em 30/12
7. Abrir https://parks.qld.gov.au/park-alerts. Se o alerta das marés foi prorrogado, não usar a fila: reescrever.
8. Se acabou, rodar `kgari-2026-12-30.json` e depois `kgari-campos-2026-12-30.json`. Aproveitar para reler a Great Walk, cujo aviso vale até 31/12.

### Desfazer
Gravar de volta o backup que o workflow guarda em `backup-webflow/cms-gravar/`.

## Guias e fichas do Nepal (só lista, nada mudado)
Lido nas filas de 24/12 e nos arquivos de `v1`; não li o CMS de hoje.

| Onde | Situação |
|---|---|
| Guia do Manaslu, "Como chegar" | **Diverge.** Diz como fato que Tsum reabriu em 25/10. Só uma agência diz isso. Sugestão: "segundo uma agência local" e "não achamos confirmação oficial". Os avisos de pontes provisórias, guia obrigatório e enchente estão certos |
| Guia do Sagarmatha, cartão Langtang | Não contradiz: fala da ponte destruída e do "não viaje". Falta dizer que o começo agora é Dhunche ou Thulo Syabru |
| Guia do Annapurna I | Não contradiz; traz o aviso dos EUA para Rasuwa |
| Mapa, ficha do Manaslu (`mapa-cumes-v5.json`) | Não contradiz: guia obrigatório, trilha com desvios |
| Mapa, trilhas do Everest e do Annapurna (`mapa-mergulho-trekking-v4.json`) | Não contradiz: já cita guia (EUA) e guia ou carregador (Reino Unido) |
| Mapa, Parque Nacional Langtang | Só nome e posição, sem aviso |
