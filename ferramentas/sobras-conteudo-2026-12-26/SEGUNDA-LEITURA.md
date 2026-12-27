# Segunda leitura das filas `conteudo-solto-*` (26/12/2026, noite)
Feita por quem não escreveu. Nada foi gravado. Corrigi as filas 5 e 6.

## Veredito e ordem
| Ordem | Fila | Veredito |
|---|---|---|
| 1 | `conteudo-solto-5-puncak-jaya` | PODE GRAVAR (corrigida) |
| 2 | `conteudo-solto-6-ometepe` | PODE GRAVAR (corrigida) |
| 3 | `conteudo-solto-1-aman-hashtag` | PODE GRAVAR |
| 4 | `conteudo-solto-2-palhares-textos-antigos` | PODE GRAVAR |
| 5 | `conteudo-solto-3-palhares-foto` | PODE GRAVAR, já: não deixa buraco |
| 6 | `conteudo-solto-4-livros-autores` | PODE GRAVAR |

Vale para o texto. Em cada uma continua a trava: `gravar.py` em teste, `confere_trava.py` na cópia do teste, e gravar só com PODE GRAVAR.
**Não rodar `monta.py` de novo:** ele refaz as filas 5 e 6 com o texto antigo e apaga as correções abaixo.

## O que corrigi
**Fila 6, Ometepe (4 línguas), o item "Detenção e política":**
- Dizia que o Reino Unido avisa sobre criticar o governo nas redes sociais. A página britânica não fala disso. Agora o Reino Unido fica só com protestos e reuniões políticas. O aviso sobre crítica na internet vai para os Estados Unidos, que é quem o dá.
- "O Canadá relata prisões arbitrárias" virou "O Canadá cita relatos da ONU": é assim que a página canadense atribui.

**Fila 5, Puncak Jaya:**
- Inglês: a data da fonte era "07/06/2021", que pode ser lida como 6 de julho. Ficou "7 June 2021".
- Francês: "un guide au certificat officiel" virou "un guide titulaire d’un certificat officiel".

## Fontes reabertas em 26/12/2026
Li pela ferramenta de resumo, que usa cópias guardadas. A data da cópia está na última coluna.
| Fonte | O que confirma | Data da página | Cópia |
|---|---|---|---|
| NPS, segurança na escalada | capacete sempre; todo escalador corre o risco de queda de pedra | 07/06/2021 | 04/12/2026 |
| Ministério das Florestas da Indonésia | Vale Amarelo até o cume, grau V; escala de I a V; o V é o de maior risco; graus IV e V exigem experiência no grau de baixo; guia com certificado | sem data; cita normas de 2025 | 26/12/2026 |
| EUA, Nicarágua | nível 3; risco sério de detenção indevida; leis aplicadas de forma arbitrária a quem é visto como opositor; crítica na internet pode dar detenção ou expulsão | aviso de 14/05/2026; página de 04/06/2026 | 26/12/2026 |
| Reino Unido, Nicarágua | atividade política é ilegal para estrangeiro; prisão, detenção ou deportação; táxi por rádio ou de placa vermelha | 05/11/2026 | 25/12/2026 |
| Canadá, Nicarágua | relatos da ONU sobre prisões arbitrárias; buscas em celulares e computadores; só táxi rosa reservado antes ou aplicativo de confiança | não mostra | sem data |

- **Queda de pedra no Puncak Jaya:** fiz uma busca e também não achei aviso oficial. A frase que diz isso está certa. O documento indonésio não fala de capacete nem de queda de pedra, e a fila não diz que fala.
- As frases novas das duas filas têm fonte. O tom é calmo.

## Fila 3, a foto do Marcos Palhares: é seguro gravar já
- Vi a cópia leve da foto em `v1/leves`. É um homem de óculos escuros diante de ruínas de barro no deserto. A legenda atual, "Pela janela do submergível", está errada.
- A foto não some da página: vai para "Aventuras em terra", depois de Machu Picchu. São 4 figuras antes e 4 depois, nas 4 línguas.
- "O fundo do mar" fica só com título e parágrafo, sem caixa vazia. "Nos centros da NASA" e "A mais de 5 mil metros" já são assim.
- A foto certa do submergível continua por achar. Não impede gravar.

## Filas 1, 2 e 4
- 1: só a hashtag do Niclevicz muda, nas 4 línguas.
- 2: tudo o que o texto novo diz está no perfil de hoje. O Conselho aparece no presente nas 4 línguas. O campo simples e o formatado têm o mesmo texto.
- 4: "and", "y" e "et" certos, e a parte das ilustrações traduzida. Una Isi Kayawa só precisava do francês.

## Testes
- `python3 -B testes.py`: as 6 filas passam, também depois das correções, e a segunda gravação é recusada. Etiquetas e links das filas 5 e 6 iguais nas 4 línguas. Nenhum travessão longo novo.
- **O teste para com erro na fila `conteudo-solto-7-livros-2`**, criada depois e fora deste pedido: ele não tem cópia desses livros. Não é defeito das 6. Nessa fila só vi que a soma bate com os autores ligados por "e"; os números dos livros não foram conferidos.

## Não conferido
- O CMS de hoje e a tela, no claro, no escuro e no celular.
- Fora das filas, para depois: na fonte britânica do Ometepe em inglês, a data "05/11/2026" tem a mesma dúvida de dia e mês. No Puncak Jaya em francês, o leitor é mandado ao Itamaraty, que só serve a brasileiros.
