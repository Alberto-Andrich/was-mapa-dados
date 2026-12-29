# Segunda leitura dos três guias de fauna (29/12/2026)
**Como foi feito.** Só busca na web: li o trecho que o buscador mostra, não a página inteira. "Confirmado" quer dizer que o trecho diz isso. As correções estão nos `.py`; `gerar.py gerar` terminou em "TUDO CERTO" e `ler.py` refez os 12 textos.

## Veredito
| Guia | Pode ir ao ar? | Condição |
|---|---|---|
| Porto Jofre | **PODE** | ver no espelho |
| Gombe | **PODE** | reler o ebola no dia; ver no espelho |
| Andasibe | **PODE** | conferir o visto e a entrada no dia, sobretudo a partir de 01/01/2027; ver no espelho |

## O que estava errado ou perigoso, e mudou
1. **Andasibe, entrada.** O guia dizia que a entrada tinha dobrado para 90 mil ariary. O aumento foi suspenso em 10/11/2026 (L'Express, Midi Madagasikara, allAfrica). Agora o texto dá os preços antigo e novo e diz que o valor de hoje precisa ser confirmado no parque. Saiu também do resumo, da descrição, dos números e da linha do tempo.
2. **Andasibe, noite.** "Não se entra no parque à noite" não é certo: a tabela do parque traz um circuito das 18h30 às 20h. As fontes se contradizem, e o texto diz isso.
3. **Andasibe, visto.** Uma lei sobe as taxas em 01/01/2027. A embaixada na França já publicou a tabela nova. Para o visto eletrônico e o da chegada, nada até 18/12.
4. **Andasibe, ebola.** Estrangeiro que esteve no Congo em 21 dias não entra (governo francês). A regra para Quênia e Nigéria mudou duas vezes em novembro.
5. **Andasibe, saúde e estrada.** Entraram a peste (44 casos confirmados de julho a novembro), o banho em água doce e os atrasos na RN2.
6. **Gombe, ebola.** O texto dizia só "surto grande". Agora dá o tamanho (13.759 casos e 6.917 mortes até 21/12, ECDC), a situação na margem do lago e o aviso de não atravessar para o Congo.
7. **Gombe, lago.** Entraram a esquistossomose (CDC) e os naufrágios de março e setembro de 2026. O conselho passou a ser não nadar.
8. **Gombe, leis.** Relação entre pessoas do mesmo sexo é crime; sacola plástica é proibida.
9. **Gombe, preço.** 100 dólares, ou 118 com imposto, vem da tabela de 2023 a 2026. A de 2026/27 não foi achada, e o texto diz isso.
10. **Febre amarela, Tanzânia e Madagascar.** Vale também para conexão de mais de 12 horas em país de risco.
11. **Porto Jofre, distância.** As notícias não batem (só "distância segura"; ou 3 barcos, 10 m em terra e 30 m na água; ou 20 a 30 m). O guia recomenda 30 m, a medida mais cautelosa, e diz que o texto oficial não foi achado.
12. **Porto Jofre, regras novas.** A Sema fez oficina em Poconé de 14 a 16/12 para o plano de uso do parque. O texto avisa que as regras podem mudar.
13. **Porto Jofre, história.** Roosevelt e o grupo mataram onças no Taquari semanas antes do Ano-Novo; o texto dava a entender que não mataram nenhuma. O fogo de 2020 queimou quase 90% da Baía dos Guató.

## Confirmado
Avisos dos EUA para os três países; Kigoma no texto do Reino Unido; seguro de 44 dólares; declaração de saúde; 10 metros, 1 hora, 6 pessoas e máscara em Gombe; 7 metros para lêmures (UICN); Resolução Semade 8/2015; 94% não reapareceu no trecho, mas 29 para 130 onças sim; preços de 4.390 dólares e 3.500 euros; pacote de 1.760 a 2.090 dólares; 77 chimpanzés; 14/02/1858; Mitsinjo, 1999; ritmo do indri; estudo do fady; emergência 117; Marinha 185; malária e febre amarela em Mato Grosso.

## Sem confirmação oficial (o texto avisa o leitor)
- Texto da Resolução Consema 85/2011: pedir à Sema.
- Entrada gratuita no Encontro das Águas: só guias de viagem.
- Tabela da Tanapa 2026/27, e se a taxa inclui a caminhada.
- Idade mínima em Gombe: 15 (usada; é o que diz a placa da entrada) ou 12.
- Preço de hoje em Andasibe, preço do guia e circuito noturno.

## Não conferido de novo
O número de 94%, as 412 onças, a medida da faixa de 160 km, os índices de indri (1,12 e 1,41), o livro de Ida Pfeiffer e o relato econômico de Porto Jofre. Ficam como o primeiro leitor deixou.

**Cuidado:** há um site que diz que houve peste em Moramanga em 2026, com 14 casos e 10 mortes. É um surto de 2015 com a data trocada (nota da OMS de 06/09/2015). Não usar.

## Fotos
Vi as 12, na cópia de 1600 px. Todas com a cabeça do animal inteira, também no corte da capa e da galeria em 390 e 1280. `gerar.py fotos fichas-commons.json`: autor, licença e medidas certos nas 12.
- **Gombe:** saiu a de Kibale; as quatro fotos são de Gombe e de Kibirizi.
- **Indri da capa e da galeria:** a ficha dessas duas não diz o lugar, e a legenda também não. A ficha da capa diz que o bicho estava "fazendo as necessidades"; na foto não se vê nada disso.
- **Placa da entrada de Gombe (foto sem data):** proíbe entrar com menor de 15 anos, chegar a menos de 10 m, levar comida, encarar os animais e sair do acampamento sem guia. O texto foi acertado por ela; antes dizia que dava para andar na praia sem guia.
- **Onça da capa:** é um macho de lado, e aparece o sexo dele. Se incomodar, trocar pela fêmea da galeria.

## Página local
`teste/tela.py`: 3 guias, 4 línguas, 390 e 1280, claro e escuro (48 telas). Nenhuma foto quebrada, nada sai para o lado, nenhum erro, contraste mínimo de 4,85. O tema é o do site (1.1.46); **o CSS das classes dw- e ds- é imitado**, porque vive no Webflow e não há cópia no repositório. Tamanho da capa, espaços e mapa: conferir no espelho.
- A capa leva `object-position` no próprio corpo, para não cortar a cabeça no celular.
- As listas (Regras, O que levar, Segurança) levam uma cor mais escura no tema claro: na página local davam 4,46.

## Leitura das 4 línguas
Reli as quatro. Saíram frases de efeito ("quem espera calado vê mais", "ver onça queria dizer matar onça", "se a mata acabar, ele acaba", "o lago muda de humor") e uma promessa ("outra onça aparece"). Não há travessão no corpo. Os nomes dos guias têm travessão no título, que é o padrão da coleção: decisão do Alberto.

## Reler no dia de publicar
Ebola (ECDC), preço e visto de Madagascar, voo e barco de Kigoma, regras da Sema.
