# Segunda leitura da página Mestres (29/12/2026)

## Veredito: PODE
Feita por quem não escreveu. Não há erro de fato conhecido em aberto. Falta só o que já estava no LEIA.md: retratos, decisões do Alberto e o olhar na página real do Webflow.

- 45 buscas (WebSearch), lidas na resposta da busca, sem abrir a página inteira.
- Passaram por busca nova 39 mestres. Os outros 8 foram lidos sem busca nova, por serem fatos muito conhecidos e já terem duas fontes ou mais: Eratóstenes, Ptolomeu, Aryabhata, Al-Khwarizmi, Ibn al-Haytham, Al-Biruni, Copérnico e Hubble.
- `gerar.py`: tudo certo, 47 pessoas. `testes/pagina_t.py`: tudo certo (4 línguas, claro e escuro, 6 larguras).

## O que mudou nos fatos (sempre nas 4 línguas)
| Mestre | Antes | Agora | Por quê |
|---|---|---|---|
| Inge Lehmann | concluiu em 1936 que há uma bola sólida no centro | concluiu que há outro núcleo dentro do líquido; hoje se sabe que é sólido | A solidez foi sugerida nos anos 1940 e provada em 1971: https://core2.gsfc.nasa.gov/MIRROR_www_astro_oma_be/history.html |
| Caroline Herschel | salário inédito para uma mulher de ciência | é tida como a primeira astrônoma paga | Laura Bassi já recebia salário em Bolonha em 1732: https://physicsworld.com/a/laura-bassi-and-the-city-of-learning/ |
| Rosalind Franklin | a Foto 51 foi decisiva para o modelo | a foto e outros dados dela ajudaram no modelo | Historiadores reviram o peso da foto em 2023: https://www.nature.com/articles/d41586-023-01313-5 |
| Margaret Burbidge | recusou o prêmio em 1972 | em 1971 | A carta é de maio de 1971; o prêmio era o de 1972: https://physicstoday.aip.org/news/the-award-rejection-that-shook-astronomy |
| Henrietta Leavitt | matemático sueco em 1924; morta havia três anos | 1925; morta havia mais de três anos | https://aasarchives.blob.core.windows.net/archives/BAAS/v36n2/aas204/63.htm |
| Isaac Newton | lanternas em Woolsthorpe | em Grantham, onde estudava | https://mathshistory.st-andrews.ac.uk/BEA/newton_bea.pdf |
| Marcelo Gleiser | três livros ganharam o Jabuti | três foram premiados no Jabuti | O de 2017 foi segundo lugar: https://www.templetonprize.org/?p=448 |
| Aristarco | 17 séculos antes de Copérnico | 18 séculos | https://mathshistory.st-andrews.ac.uk/DSB/Aristarchus.pdf |
| Hiparco | astrônomos do século anterior | de uns 150 anos antes | Timócaris: https://pages.uoregon.edu/jschombe/glossary/hipparchus.html |
| Ulugh Beg | arco de pedra | arco revestido de mármore | https://www.encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/ulugh-beg-0 |
| Beatrice Tinsley | ainda estudante, contestou Sandage | contestou Sandage numa palestra | A busca não confirmou que ela ainda era estudante |
| Stephen Hawking | veículo de esteiras | veículo de neve | É o que a fonte diz (El Mostrador) |
| Richard Feynman | convite poucas semanas depois da morte | pouco depois | As fontes variam de um dia a semanas |

## O que mudou só na língua
- Francês: espaço fixo antes de : ; ? ! e dentro das aspas, em todos os textos de `partes/` e `textos.py`. Antes era espaço comum e podia quebrar a linha.
- Português: Zhang Heng, "houve quem duvidasse" (as outras línguas já diziam isso); Chandrasekhar, Raman "enfrentou" a pergunta no navio.
- Inglês: Marie Curie ("While there"), Lattes ("long-sought"), Medupe ("sparked"), Milton Santos (faltava a França) e duas frases da abertura.
- Espanhol: Vera Rubin ("cuando debían ir más despacio"), Gladys West ("teléfono").
- Francês: abertura (dizia que alguém "aprendeu" a olhar, e não que ensinou), Hubble (mesmo engano com Leavitt), Abdus Salam, Medupe e o quadro "Maître ou explorateur". Lehmann e Medupe foram encurtados para caber no limite de 95 palavras.

## Pessoas vivas
Jocelyn Bell Burnell, Marcelo Gleiser, Brian Cox e Thebe Medupe: só ano de nascimento e trabalho público. Gleiser aparece como professor em Dartmouth no próprio site. Uma cópia da Wikipédia (wikimili) mostra uma data de morte de Medupe em 2024; parece resto de modelo, porque a Sociedade Astronômica Africana o dá como presidente até 2025 e em cargo na universidade.

## Dúvidas que ficam
1. Foto 51 "sem que ela soubesse": é a versão corrente (King's College), mas os historiadores de 2023 dizem que Franklin não foi vítima e que Wilkins recebeu a foto por Gosling.
2. Beatrice Tinsley: a data da discussão com Sandage.
3. Caroline Herschel: "primeira astrônoma paga" é como o museu de Greenwich a apresenta; por isso está escrito "é tida como".
4. Lynn Margulis pesquisou na Laguna Figueroa, no norte da Baixa Califórnia; o guia ligado é o da Laguna San Ignacio, mais ao sul. O texto não diz que é a mesma.
5. `retratos.py` (não mexi): a legenda francesa "Le visage est imaginé :" ainda tem espaço comum antes dos dois-pontos. Os títulos que vêm do índice da busca também.
