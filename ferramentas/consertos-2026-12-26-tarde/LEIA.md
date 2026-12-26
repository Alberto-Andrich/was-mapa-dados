# Consertos de 26/12/2026, tarde: Filmoteca, capas dos filmes, Upside Down, Éfeso e Lisboa
**Nada foi aplicado.** `v1/`, `worker/`, Webflow e CMS estão como estavam. `W` = `https://was-mapa-dados.albertoandrich.workers.dev/v1/`

| Arquivo novo | Onde está ligado | Sai | integrity |
|---|---|---|---|
| `v1/filmes/filmoteca-1.4.1.js` | código da página da Filmoteca (`6b11a20bd20bc9d2ee9905d3`) | `filmoteca-1.4.0.js` | `sha384-fI+h2UW3lcopMVkUDKb8JZVsIoIKrlXqEE2RY0GzLCIve1zIPhRVPgCJSDdVr1G6` |
| `v1/filmes/filmes-capa-1.0.2.js` | script registrado `wasfilmescapa`, no rodapé do modelo Filmes (`6b11bc15e113e6af2fe53f53`) | `1.0.1`, integrity `sha384-CY9DSiePrCy05npLqgTrwMoSwRapHTw9VziShtLPdlK+7uLwe/o39sCCaoArG4rg` | `sha384-ZxZ7P5AD3jDBXWPDRBJ0g+sfkLJsiC4KHk+yPJBa7nM5wDAuZ7Nx2TbDbLt68Glq` |
| `v1/capas/capa-foco-1.0.5.js` (Éfeso) | rodapé do modelo Destinos (`6b0837c91c01a8c7356ac753`) | `capa-foco-1.0.4.js` | `sha384-3hpQC39j38NIGMJfJHaR/bHo6nZEWJJBChFl8uqgQrsxD8PG6U/dBkE+13SPRM1E` |
| `v1/capas/capa-foco-1.0.6.js` (Éfeso + Lisboa) | o mesmo lugar, **só depois da foto** | `1.0.4` ou `1.0.5` | `sha384-+COF+M7LNh+Gd7hwNm9Rlw6DNojPmsYAd12URyGo3+l/P0AKoJyBtzX2eJTCytAX` |

Na manhã de 26/12 a linha do `capa-foco` estava com `defer` e sem integrity (`backup-webflow/rodada-2026-12-26/depois-0850.json`). Os lugares vêm do repositório; conferir no Webflow antes de trocar.

## Atenção: "Belém" é Lisboa, não Belém do Pará
O guia que ficou sem foto boa é `belem-lisbon-and-sagres`, "Lisboa dos navegadores: Belém, Lagos e Sagres" (Portugal). Não há guia de Belém do Pará no índice da busca. Uma foto do Pará ali estaria errada, por isso escolhi a Torre de Belém.

## Aplicar, nesta ordem
1. `cp -rn ferramentas/consertos-2026-12-26-tarde/v1/. v1/`, enviar e esperar `bash ferramentas/cms/espera-worker.sh` dizer PRONTO.
2. **CMS, Upside Down:** fila `ferramentas/cms/fila/upside-down-kilauea-2026-12-26.json` (4 itens).
   a. `gravar.py` em modo teste. b. `python3 -B ferramentas/uma-foto/confere_trava.py ferramentas/cms/fila/upside-down-kilauea-2026-12-26.json BACKUP.json.gz`. c. Gravar só com **PODE GRAVAR**. O `gravar.py` sozinho não trava estes campos.
3. **Webflow:** trocar `filmoteca`, `filmes-capa` e `capa-foco` (para 1.0.5), com o integrity de cada um onde houver. Publicar o espelho.
4. **Lisboa, a foto** (a rede daqui não abre o Commons): copiar `fotos/lote-04.json` para `ferramentas/fotos-guias/escolhidas/`, enviar e rodar à mão o workflow "Fotos dos guias (gerar)" com lote `04`. Ele relê a licença no Commons e grava `v1/leves-h/Lisbon_Torre_de_Bel_m_BW_2018-10-03_16-38-01-3d33da42-800.webp` e `-1600.webp`.
5. Olhar `ferramentas/fotos-guias/conferencia/lote-04/`, ver se `prontas/lote-04.json` não tem "problema" e se os 2 endereços respondem 200. Só então trocar `capa-foco` para 1.0.6. Antes disso a página ficaria sem foto.
6. Rodar "Índice da busca" (o resumo de Upside Down está lá com o nome antigo).

**Olhar no espelho, claro e escuro, celular e computador:** `/content/film-library`, `/films/preparativos-kon-tiki`, `/films/grass`, `/destinations/ephesus`, `/historias/sol-sob-a-agua`; depois `/destinations/belem-lisbon-and-sagres`.

**Desfazer:** voltar cada linha à versão da coluna "Sai" e publicar; no CMS, gravar de volta o backup do passo 2. Os arquivos novos podem ficar.

## O que mudou
**1. Filmoteca.** 5 textos, nas 4 línguas. Valem com ou sem filme tocando.
| Onde | Antes (pt) | Agora (pt) |
|---|---|---|
| números do alto | Grátis para assistir, sempre | Grátis para consultar, sempre |
| Filmoteca pública | com player, ficha técnica e contexto | com ficha técnica, sinopse e contexto |
| aviso do filme em curadoria | Exibição em breve | Por enquanto, o filme não é exibido aqui |
| linha do tempo | abrir o filme | abrir a ficha do filme |
| título do destaque, só em francês | À l'affiche (em cartaz) | À la une (em destaque) |

Ficou como estava, para o dono decidir: "Cópias autorizadas guardadas pela WAS" e "Legendas em português", no mesmo bloco. Não prometem exibição, mas não achei no repositório prova de que já existam.

**2. Capas dos filmes.** 14 vistas. O corte aparece no computador, no tablet deitado e no celular deitado; no celular em pé a foto quase não é cortada.
- Mudaram 9: Kon-Tiki, Grass, Head Hunters, Nanook e Byrd (cabeça cortada); Chan Chan, No Paiz das Amazonas e Chang (o alto do assunto); Ceilão (rostos de trás).
- Ficaram 5: Amazonas, Apollo 8, Moana, Eagle, Great White Silence.
- Ceilão tem gente de cima a baixo: algum rosto da última fileira sempre fica cortado na faixa.
- Antes e depois: `fotos/previa-capas-filmes.jpg`. Posições em `posicoes-filmes.json`.

**3. Upside Down.** "Kilauea National Park" virou "vulcão Kīlauea", como em Caiaque vs Lava: o texto não diz que a foto foi feita dentro do parque. Só essa troca, em `historia` e `historia-html` nas 4 línguas, e em `keywords` no português.

**4. Éfeso.** Grande Teatro, já em `v1/leves-h` (Dennis G. Jarvis, CC BY-SA 2.0). Alt e legenda são os que a galeria do guia já usa. O celular recebe a cópia de 800 (175 KB, não 750 KB). A foto também aparece na galeria do guia: vai se repetir. Prévia: `fotos/previa-efeso.jpg`.

**5. Lisboa.** Torre de Belém de longe, com o Tejo.
- Página: https://commons.wikimedia.org/wiki/File:Lisbon_Torre_de_Bel%C3%A9m_BW_2018-10-03_16-38-01.jpg
- Autor: Berthold Werner. Licença: CC BY-SA 4.0. Tamanho: 5572 x 3976. Imagem de qualidade no Commons. Dados lidos do Commons em 24/12 (`ferramentas/fotos-guias/resultados/lote-01.json`).
- Proporção 1,4: não é panorâmica. Na largura máxima, a torre aparece até o alto e só a base, junto da água, fica fora. É bem melhor que hoje, quando o alto some. Registro, alt e legenda: `fotos/lisboa.json`.
- `fotos/previa-lisboa-recorte-da-miniatura.jpg` é a miniatura de 400 px ampliada, só para ver o recorte. Não usar.

A imagem de compartilhamento (og:image) e os cartões dos dois guias não mudam: vêm do CMS.

## Testes
`python3 -B ferramentas/consertos-2026-12-26-tarde/testes/teste.py`: Chromium local, 54 conferências certas, 0 erro de script.
- Filmes: 14 em 6 telas, 1.0.1 contra 1.0.2: mesma medida, mesmos textos, só a posição muda. Kon-Tiki em 4 línguas e 2 temas.
- Filmoteca: 4 línguas, 2 temas, 1280 e 390; contraste mínimo 6,6; com um filme religado de teste, o player abre.
- Éfeso e Lisboa: 4 línguas, 2 temas, 4 larguras; Petra, Hunza e Tijuca iguais à 1.0.4.
- Trava de Upside Down: aceita o texto do backup das 10h29 de 26/12 e recusa um texto alterado.

**Não conferido:** o site real e o CMS de agora; a foto de Lisboa em tamanho cheio; a licença dela hoje (o passo 4 relê); a medida exata da abertura dos guias (usei 1380 x 560, medida de 13/12); Safari e Firefox.

Refazer os arquivos: `python3 -B ferramentas/consertos-2026-12-26-tarde/monta.py`.
