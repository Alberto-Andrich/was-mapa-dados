# Consertos de 26/12/2026: passo a passo para a conversa principal

**Já teve segunda leitura (25/12, noite). A ordem de aplicação é a de `ORDEM-26-12.md`, que junta este pacote com o de SEO.** A leitura mudou só o `site-registrados-1.0.2.js` (Sabá, no guia do Iêmen) e o `integrity` dele.

Preparado em 25/12/2026, noite, a partir de `dossies/conferencia-seguranca/TELA-2026-12-25-NOITE.md`. Nada foi publicado, nem gravado no Webflow, nem enviado ao git. `worker/` e `v1/` não foram tocados.

Site `5c8fb586e1e6032286bcf1ef`. Endereço base (abaixo, `W`): `https://was-mapa-dados.albertoandrich.workers.dev/v1/`.

## Antes de tudo
1. Conferir que nenhum destes nomes existe em `v1/`. Copiar a árvore: `cp -rn ferramentas/consertos-2026-12-26/v1/. v1/`
2. Copiar a fonte corrigida: `cp ferramentas/consertos-2026-12-26/ferramentas/destinos/conta2/altitudes.json ferramentas/destinos/conta2/altitudes.json` (só o Manaslu muda).
3. Enviar ao git e esperar: `bash ferramentas/cms/espera-worker.sh` tem de dizer PRONTO.
4. Em cada troca no Webflow: ler o valor de hoje, guardar em `backup-webflow/`, trocar só o que está escrito aqui. Se a versão de hoje for outra, parar e olhar. No fim, publicar o espelho uma vez.

| Arquivo novo | integrity |
|---|---|
| `destinos/servicos-destino-1.0.4.js` | `sha384-PERuO69P6gJosxDaZan6KpIzGz2eGKt1f8S71eJwzLekUqgQ+FLsC5BgTm1lfQ5E` |
| `saude/saude-1.0.8.js` | `sha384-qA7sHCiEPc7Ot0dAKtzIEhNAeLQgAj4ZaY+1GXVeFBEqj7mfThmMqCD35d9g2zpp` |
| `capas/capa-foco-1.0.3.js` | `sha384-kYp+Ch2sz5iwqPeS6CE6RufIB1tAllVpVz4CnVqBlW0JOYuwUWZ8xVsB2g3GBMH4` |
| `site/site-registrados-1.0.2.js` | `sha384-SM3hHwQ5i+QZAuMvffw0oWyvD6lRDIaZ77gUbOfNKGVWrXnZ4FlX02j0dUIJSDTp` |
| `site/wasmosaico-1.0.6.js` | `sha384-d02nrWgK5U8PQtkJRvkJFkf4xO39S2A8HqMsIyIBUf5O7x7OisaQZ9ud9fqNO0Cj` |
| `saude/altitudes-3.json` | não se usa (é lido por `fetch`) |

Se algum gerador (`gera_*.py`) for rodado de novo depois de editado, refazer a conta: `openssl dgst -sha384 -binary ARQUIVO | base64 -w0`.

## 1. Larkya La (Manaslu): 5.106 m, com a divergência dita
**Página 1: modelo Destinos** `6b0837c91c01a8c7356ac753`, código do rodapé. É a única página que cita o script (backup de 25/12, sem `integrity`).
- Sai: `W/destinos/servicos-destino-1.0.3.js`
- Entra: `W/destinos/servicos-destino-1.0.4.js`

**Página 2: /travel-health** `6b2be745aa1d90d85a1958fa`, código do rodapé. O roteiro de 24/12 manda usar a 1.0.7 com `integrity`; o rodapé de hoje não está no repositório. Trocar a **linha inteira** (se só o número mudar, o navegador recusa o arquivo):
```
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/saude/saude-1.0.8.js" integrity="sha384-qA7sHCiEPc7Ot0dAKtzIEhNAeLQgAj4ZaY+1GXVeFBEqj7mfThmMqCD35d9g2zpp" crossorigin="anonymous" defer></script>
```
**O que muda, comparado com as versões de antes:** `altitudes-3.json` = `altitudes-2.json` (71 destinos), só o Manaslu diferente: `m` de 5160 para 5106 e a nota nas 4 línguas. A noite (4.460 m) é a mesma. Os dois scripts só ganham o comentário da versão e o nome do arquivo novo. Consequência em /travel-health, ficha do Nepal: a lista é por altitude, e o Manaslu desce do 7º para o 8º lugar.

**Quem mais lê altitudes:** ninguém. Só esses dois scripts leem `altitudes-N.json`. A calculadora (`calculadoras-1.0.1.js`) tem uma lista própria e o 5.160 dela é Gorak Shep, outro lugar: não mexer. O mini-mapa e o corpo do guia já dizem 5.106 m. `dossies/plano-acervo/releitura.md` (linha 97) ainda anota 5.160, só para uso interno.

**Ressalva:** nenhum documento oficial do Nepal foi achado com essa altitude. Por isso a caixa mostra os três números.
**Desfazer:** voltar às linhas 1.0.3 e 1.0.7.

## 2. Petra: foto principal
**Como a posição é definida:** o recorte padrão é `50% 20%`, na classe `.ds-hero-img` do Webflow. As exceções ficam em `capa-foco-1.0.2.js` (lista `F`, por endereço) e em duas regras no head do modelo (`was-dest-enquadra-1-0-0`). Petra não tinha exceção. A foto é deitada (1600x1058), não vertical: o Mosteiro está na parte de baixo e o recorte mostra a de cima.

**Troca:** modelo Destinos `6b0837c91c01a8c7356ac753`, rodapé (a mesma gravação do item 1):
- Sai: `W/capas/capa-foco-1.0.2.js`. Entra: `W/capas/capa-foco-1.0.3.js` (sem `integrity` hoje; pode ficar sem).

Muda uma coisa: `'petra':'50% 100%'`. No computador aparecem a fachada, a urna e a porta. No celular a foto cabe inteira e nada muda; a posição horizontal é a mesma.
**Desfazer:** voltar à 1.0.2.

**Outros guias com risco (não mexidos).** Olhei os recortes de cerca de 450 fotos de abertura guardadas no repositório, num recorte parecido com o do computador (proporção 2,3). São os que mais perdem o assunto:

| # | Guia | O que some |
|---|---|---|
| 1 | odzala-kokoua-national-park | quase todo o corpo dos elefantes |
| 2 | hegra-alula | a porta do túmulo |
| 3 | central-african-republic | o elefante, embaixo |
| 4 | northeast-passage | a proa e o meio do quebra-gelo |
| 5 | fimmvorduhals-eyjafjallajokull | a lava, embaixo |
| 6 | sudan (pirâmides de Meroé) | a base das pirâmides |
| 7 | belem-lisbon-and-sagres | a base da Torre de Belém |
| 8 | ephesus | o andar de baixo da Biblioteca de Celso |
| 9 | wrangel-island | as patas do urso |
| 10 | serengeti-national-park | a manada no rio |
| 11 | masai-mara-national-reserve | parte das zebras |
| 12 | mont-saint-michel | as muralhas |
| 13 | jesuit-missions-of-the-guarani | o pé da fachada |
| 14 | darvaza-gas-crater | o centro do fogo |
| 15 | knossos-minoan-crete | a base do pórtico |

Limite: usei os corpos guardados, e alguma capa pode ter sido trocada depois. O nome 4 foi deduzido do nome do arquivo da foto (`lugar-nep-hero`). Conferir na tela antes de ajustar. Fotos verticais de verdade são só duas, Bwindi e Laguna San Ignacio, e as duas já estão tratadas.

## 3. Links automáticos: cidade x lugar de mesmo nome
**De onde vem:** `xclinks2`, dentro de `site/site-registrados-1.0.1.js`. Ele procura no texto os nomes da página `/dados-lugares`. "Perito Moreno" está nessa lista apontando para a geleira.

**Troca:** script registrado do site `siteregistrados`, 1.0.1 para 1.0.2:
1. `register_hosted_script`: displayName `siteregistrados`, version `1.0.2`, hostedLocation `W/site/site-registrados-1.0.2.js`, integrityHash da tabela acima.
2. `get_site_scripts`; trocar a versão no mesmo lugar da lista; devolver a lista inteira com `set_site_scripts`.

**Consertados.** O nome continua no texto, só sem link:
| Nome | Ia para | Quando deixa de ligar |
|---|---|---|
| Perito Moreno | geleira (Los Glaciares) | cidade de / ciudad de / town of / ville de; guia da Cueva de las Manos inteiro; "Parque Nacional Perito Moreno" (outro parque); textos sobre Francisco Moreno |
| San Salvador | ilha das Bahamas | capital de El Salvador (guia do Santa Ana), San Salvador de Jujuy, navio de Cabrillo, alcaide-mor |
| Salvador | Salvador, Bahia | El Salvador / le Salvador / du Salvador; San Salvador; nomes de pessoas |
| Kingston | Kingston, Ilha Norfolk | sempre que o parágrafo não fala de Norfolk (era a Kingston da Jamaica) |
| Palenque | Palenque, México | San Basilio de Palenque e o guia de Cartagena |
| Potosí | Potosí, Bolívia | San Luis Potosí, México |
| Le Cap (fr) | Cidade do Cabo | Le Cap-Haïtien, Le Cap Horn, Le Cap-Vert |
| Saba | ilha de Saba | reino de Sabá, rainha de Sabá; guia do Iêmen inteiro (acrescentado na segunda leitura) |
| Churchill | Churchill, Manitoba | Winston Churchill e outros nomes de pessoa |
| Fez (pt) | medina de Fez | o verbo "Fez" no começo da frase |
| The Baths, Ilha Grande, Killarney, Parque dos Vulcões | outro lugar | banhos de Afrodite (Chipre), Upaon-Açu (São Luís), a samambaia, o parque do Havaí |

**Teste:** 2.527 textos guardados, 4 línguas, versão antiga contra a nova: 1.842 links antes, 150 a menos, nenhum link novo, nenhum erro. A lista foi lida inteira duas vezes: 149 iam para o lugar errado. O outro é a samambaia "Killarney", link dispensável. "Mira el Perito Moreno y el Fitz Roy" continua ligando à geleira.

**No site real:** o ligador só aceita nomes com mais de 3 letras, e o teste não aplicava isso. "Fez" (7 dos 150) e "K2" não devem virar link hoje; a regra do "Fez" fica como prevenção.

**Limite:** a lista usada foi a dos nomes dos destinos do repositório, mais "Perito Moreno" e as correções do `grupos.json`. A lista completa de `/dados-lugares` só existe no Webflow. Se ela tiver outras formas curtas, pode haver outros casos.

**Duvidosos (não mexidos):**
- "Veneza do Pacífico", "Veneza da África" (apelido de Nan Madol e Ganvié): liga a Veneza.
- "ciudad de Villarrica" (Chile): o guia é do vulcão, a cidade fica ao lado.
- Se estiverem na lista do Webflow como nome curto: Santa Ana (cidade x vulcão), Orizaba (cidade x pico), Uyuni (cidade x salar), Nazca (cidade x linhas), Fuji (cidade x monte), Antigua (Guatemala x ilha do Caribe; em espanhol também é adjetivo), San Ignacio (cidade x laguna), Victoria (Canadá x cataratas), Santa Catarina (Sinai x estado do Brasil).
- Bonito (MS) em espanhol e português também é adjetivo no começo da frase. Não achei caso errado.

**Desfazer:** `siteregistrados` 1.0.1.

## 4. Página inicial
### 4a. "Ver todas as galerias" sem destino
Vem do **Webflow**, não de script: o link foi gravado com `href="#"` só em **inglês e espanhol**. Em português e francês já aponta para a página certa (backup de 25/12).

Home `64deae254b5dc28b31804160`, elemento `60c5d276-871e-3a52-f7b4-aea9a5c9effc`, `data_localization_tool` > `update_static_content`:
- **en** (`6b084c5316d65d07bf2c66d0`): `<a class="ge-todos" data-wf-link-page-id="64deae254b5dc28b31804266">See all galleries →</a>`
- **es** (`6b084c5316d65d07bf2c66d1`): `<a class="ge-todos" data-wf-link-page-id="64deae254b5dc28b31804266">Ver todas las galerías →</a>`

É a mesma forma usada em português e francês, e no link "See galleries" da própria página. Destinos: `/content/photo-galleries`, `/en/content/photo-galleries`, `/es/content/photo-galleries`, `/fr/content/photo-galleries`. Reler as 4 línguas depois de gravar. Desfazer: voltar `href="#"`.

### 4b. "Domínio público" em português
Vem do mosaico, `site/wasmosaico-1.0.5.js`: os créditos estão escritos em português e apareciam assim em en, es e fr (em fr, o `home-fr` corrigia depois). A 1.0.6 escreve na língua certa também "Todos os direitos reservados" e "Roy Rudnick e Michelle Weiss". As fotos vão direto para `/content/photo-galleries` (antes, endereço antigo com redirecionamento). Se o 4a não for feito, ela também conserta o botão no navegador.

**Troca:** na Home, no elemento de script da seção Galeria (`#faixa-galeria`), `wasmosaico-1.0.5.js` vira `W/site/wasmosaico-1.0.6.js`. Atenção: esse elemento **não está em nenhum backup**. Pode apontar para o Worker ou ainda para o CDN do Webflow, e pode ter `integrity` (nesse caso, trocar junto). Achar com `get_all_elements`.
**Desfazer:** o endereço de antes.

## 5. Texto alternativo da foto de Langtang (guia do Sagarmatha)
Vi a foto: `v1/leves/6b083fff7f20dbf2ad38a38e_sagarmatha-langtang-1600.webp`. Não há vale verde. O lugar vem do texto antigo; não dá para confirmar pela imagem.

Fila pronta: `fila/langtang-alt-2026-12-26.json`, para rodar depois da fila do Nepal, que mexe no mesmo corpo. No CMS, corpo do destino `sagarmatha-national-park`, trocar só o `alt` dessa imagem:
| | Sai | Entra |
|---|---|---|
| pt | O sol da manhã iluminando montanhas nevadas acima de um vale verde em Langtang | Encosta rochosa escura com manchas de neve e várias linhas de montanhas azuladas sob um céu alaranjado, em Langtang |
| en | Morning sun lighting snowy mountains above a green valley in Langtang | Dark rocky slope with patches of snow and several lines of bluish mountains under an orange sky, in Langtang |
| es | El sol de la mañana iluminando montañas nevadas sobre un valle verde en Langtang | Ladera rocosa oscura con manchas de nieve y varias líneas de montañas azuladas bajo un cielo anaranjado, en Langtang |
| fr | Le soleil du matin éclairant des montagnes enneigées au-dessus d’une vallée verte, dans le Langtang | Versant rocheux sombre tacheté de neige et plusieurs lignes de montagnes bleutées sous un ciel orangé, dans le Langtang |

Guardar o corpo antes. Desfazer: o texto antigo.

## Conferir no espelho (poucas páginas)
1. `/destinations/manaslu`: caixa de altitude, claro e escuro. 2. `/destinations/petra`: 1280 e celular. 3. `/es`: botão das galerias, créditos ao passar o mouse, resumo da Cueva de las Manos se for sorteado. 4. `/en/destinations/santa-ana-volcano`: "San Salvador" e "El Salvador" sem link. 5. `/travel-health?pais=np`.

## Testes locais
- `node --check` nos 5 scripts.
- `node testes/tela.js`: Chrome local, 4 línguas; caixa do Manaslu em claro e escuro, 390 e 1280; Cho Oyu e a ficha do Nepal comparados com a versão antiga; Petra em 500, 1280 e 1920; mosaico sorteado 150 vezes por língua. Tudo certo, sem erro de script.
- `node testes/ligador.js corpos.json dic.json`: compara os links antes e depois.

Os dois precisam do Playwright (`NODE_PATH=$(npm root -g)`).

**Não conferido:** o site real, as versões realmente no ar hoje e o recorte exato da foto no Webflow (usei 1380x560, medido em 13/12). Safari e Firefox não foram testados.
