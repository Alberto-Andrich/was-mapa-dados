# Convite aos Exploradores WAS: e-mail para a Brevo

> ## NÃO ENVIAR ainda
> O convite só sai **depois que o jurídico aprovar a parte do Conselho Consultivo** (leitura marcada para segunda, 28/12). Decisão do Alberto, 26/12/2026.
> Até lá, só teste, e só para a lista **WAS Teste**. O mesmo aviso está escrito no fim do código, onde quem recebe não vê.

Feito em 26/12/2026. **Nada foi enviado nem publicado.** Os nomes dos botões da Brevo estão em inglês; na sua tela podem aparecer em português.

## O que há aqui
| Arquivo | Para quê |
|---|---|
| `previa-pt.html` | **Só para olhar.** Abre no navegador, com as imagens dentro. Não colar na Brevo |
| `convite-pt.html` | O código que se cola na Brevo |
| `convite-pt.txt` | A versão só texto |
| `convite-en`, `-fr`, `-es` (`.html` e `.txt`) | As outras línguas, para usar depois. Nenhuma pessoa nativa leu ainda |
| `v1-novos/newsletter/convite-1/` | As 10 imagens |
| `telas/` | Como ficou no computador e no celular, claro e escuro |
| `textos.py`, `gerar.py`, `imagens.py` | Mudou um texto? Mude em `textos.py` e rode `python3 gerar.py`. Ele refaz tudo e apaga trocas feitas à mão |

## Assuntos (escolha um)
| | Assunto (Subject line) | Prévia |
|---|---|---|
| **1, recomendado** | Você já viveu a aventura. E o registro dela? | A sua página, o seu mapa, as suas galerias: um convite para os Exploradores WAS. |
| 2 | Queremos você no time de Exploradores WAS | Um lugar permanente para tudo o que você viveu, em quatro línguas. |
| 3 | Heyerdahl, Amundsen, Gagarin e você | Um convite para ligar a sua história à dos grandes exploradores. |

A prévia do assunto 1 **já está dentro do código**. Deixe vazio o campo **Preview text** da Brevo, senão ela pode aparecer duas vezes. Se escolher o 2 ou o 3, peça a troca no chat (é passar essa opção para o primeiro lugar em `textos.py` e gerar de novo).

---

# Antes de colar: 3 coisas (quem faz é o Claude, na conversa principal)
- [ ] Copiar `v1-novos/newsletter/convite-1/` para `v1/newsletter/convite-1/` e publicar no Worker. **Sem isso o e-mail chega sem fotos.**
- [ ] Trocar `[ENDEREÇO DA WAS]` pelo endereço postal novo, no HTML e no texto.
- [ ] Trocar `[LINK-DO-CONVITE]` por um link **público** do convite completo. O documento de hoje é particular: quem clicar não consegue abrir. Se não houver link, tirar a linha "Ler o convite completo".

# Passo a passo na Brevo (teste)

### 1. Criar a campanha
1. Entre na Brevo e vá em **Marketing > Campaigns > Create campaign**.
2. Escolha **Email** e depois **Regular**.
3. Nome: `Convite Exploradores PT - TESTE`. Clique em **Create campaign**.

### 2. Preencher
1. **Select sender:** escolha **WAS Newsletter**. **Save**.
2. **Add recipients:** marque **só** a lista **WAS Teste**. **Save**.
3. **Add subject:** cole o assunto 1. Deixe **Preview text** vazio. **Save**.

### 3. Colar o código
1. **Start designing > Create from scratch > HTML custom code**.
2. Abra `convite-pt.html` no navegador. Clique com o botão direito e escolha **Ver código-fonte da página**.
3. Copie **tudo**: Command + A, depois Command + C. Não copie a página desenhada.
4. Na Brevo, apague o que estiver na caixa do código e cole: Command + V.
5. O desenho aparece ao lado. Clique em **Save & quit**.
6. Texto simples: nos três pontinhos **···** da parte Design, **View the plain text version > Edit**. Apague, cole o `convite-pt.txt` e clique em **Save**.

**Não mexa** no que está entre chaves duplas: `{{ contact.FIRSTNAME|default:"explorador" }}`, `{{ mirror }}` e `{{ unsubscribe }}`. A Brevo troca o primeiro pelo nome da pessoa; quem não tem nome guardado recebe "Olá, explorador,".

### 4. Enviar o teste
1. Confira de novo que a lista é **WAS Teste**, e só ela.
2. Clique em **Schedule > Send now**. Vai só para quem está nessa lista.
3. Não reaproveite essa campanha: crie outra para o envio de verdade.

### 5. Conferir no celular e no computador
- [ ] Chegou na caixa de entrada, com o seu nome no "Olá".
- [ ] As fotos aparecem: Aconcágua, seis retratos, mapa e o barco no gelo.
- [ ] O botão vermelho abre um e-mail pronto, para a caixa news@, com o assunto "Quero ser Explorador WAS".
- [ ] "Ver no navegador" e "Cancelar a inscrição" abrem. Só confirme a saída com um endereço que possa sair da lista.
- [ ] Tema claro e tema escuro.
- [ ] Não sobrou nada entre colchetes [ ].

**Pare aqui.**

# O envio de verdade: só com tudo isto
- [ ] Jurídico aprovou a parte do Conselho Consultivo. Se ele mudar palavras, mudar nas 4 línguas em `textos.py` (`h_cons` e `p_cons`).
- [ ] O Alberto deu o sim final e escolheu a lista.
- [ ] A linha `<!-- NÃO ENVIAR antes da aprovação do jurídico -->`, no fim do código, foi apagada: quem abrir o código do e-mail conseguiria ler.
- [ ] A frase da data está certa. Hoje ela diz que o portal **abre** em 31/12. Se o envio for depois, trocar (`data`, em `textos.py`).

---

# Para decidir
1. **Avisar os três:** Beto, Igor e Marcos aparecem com foto e nome num convite. Vale combinar com eles.
2. **Foto do Marcos Palhares:** a do perfil tem só 330 pontos de largura. Se ele mandar uma maior, melhora.
3. **Lista:** o rodapé diz "o seu nome está entre os contatos da World Adventure Society". Mandar só para quem isso é verdade.

# De onde veio cada coisa
| Imagem | Origem em `v1/` | Crédito |
|---|---|---|
| Abertura | `leves/…capa-home-aconcagua-alberto-andrich-1600.webp` | Alberto Andrich / WAS. Aconcágua, 2013 |
| Fecho | `leves/5cfc7664…WAS_EXPOMETRO_AL_ANDRICH_-_01-1600.webp` (La Payunia, 2010) | Alberto Andrich / WAS |
| Igor Bely | `leves/…ib-retrato-3-960.webp` | Alberto Andrich / WAS (igor-foto-2026-12-13) |
| Beto Pandiani, Marcos Palhares | `leves/…bp-retrato-2`, `leves/…Marcos_Palhares` | acervo pessoal, como no site |
| Heyerdahl, Amundsen, Gagarin | `leves-c/ThorHeyerdahl`, `leves-c/Amundsen_in_fur_skins`, `teaser/ex/yuri-gagarin` | domínio público, via Wikimedia Commons, como registrado no site |
| Mapa | `mapa-visao-mundial-4096.jpg` e rotas `rotapolar` e `amundsen-gjoa` de `mapa-rotas-v2.json` | Mapa da aventura, WAS. Projeção Patterson |
| Logo | `teaser/img/…logo_WAS_2-B-960.webp` | WAS |

- As fotos de abertura e fecho foram escurecidas no pé, para se juntar ao painel preto. Os retratos históricos estão em preto e branco e os de hoje em cor, de propósito.
- Nome com valor de reserva: sintaxe da [ajuda da Brevo](https://help.brevo.com/hc/en-us/articles/4405381108626), que escreve sem espaços: `{{ contact.FIRSTNAME|default:"there" }}`.
- Passos da Brevo: os mesmos do `modelo/LEIA.md`, com as fontes de lá.

# Fontes da parte "ciência, história e escola" (27/12/2026, 3h, pedido do Alberto)
- Diários de bordo dos navios de Scott e Shackleton: Edinburgh e Day, The Cryosphere, 2016 (https://tc.copernicus.org/articles/10/2721/2016/).
- 132 geleiras da Groenlândia, 80 anos, fotos da 7ª Expedição Thule de Knud Rasmussen: Bjørk e outros, Nature Geoscience, 2012 (doi 10.1038/ngeo1481).
- Humboldt (só no documento completo): Moret e outros, PNAS, 2019. Há debate sobre QUANTO as plantas subiram (215 a 266 m neste estudo; mais de 500 m no de 2015). Por isso o texto não dá número.
- Escolas e programas educacionais: o texto diz "podem". A WAS ainda não promete programa nenhum.

# O que não foi conferido
- Gmail, Outlook, Apple Mail e a própria Brevo: só foi visto no Chrome, a 700, 600 e 390 px, claro e escuro. O Gmail do iPhone pode inverter as cores do jeito dele.
- As letras dos títulos são Georgia. Aqui o programa usou uma parecida, um pouco mais estreita: uma linha pode quebrar em outro ponto.
- Os endereços finais das imagens: ainda não existem no ar.
