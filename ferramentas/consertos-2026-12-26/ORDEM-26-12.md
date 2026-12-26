# Ordem única de 26/12: consertos + SEO, numa só publicação
Junta `consertos-2026-12-26/LEIA.md` e `seo-2026-12-26/SEGUNDA-LEITURA.md`. Onde diferirem, vale este arquivo. Feito em 25/12, noite, sem abrir o site nem o Webflow: **se o valor de hoje for outro, parar e olhar.**

`W` = `https://was-mapa-dados.albertoandrich.workers.dev/v1/` · `C` = `ferramentas/consertos-2026-12-26` · `S` = `ferramentas/seo-2026-12-26` · site `5c8fb586e1e6032286bcf1ef`

## 1. Olhar antes (só leitura)
1. Pelo link secreto: `/videos/7k`, `/waslives/observando-baleias-parte-1`, `/galerias-de-videos/mundo-por-terra-videos`. Página que existir: tirar a linha dela de `VELHOS` em `S/porteiro/monta.mjs` e rodar o script. Procurar `hreflang` no código de um guia.
2. No Webflow, sem publicar: nos modelos de Histórias e de Histórico, ver se algum elemento da tela está ligado a `leading-de-destaque-do-texto` e a `subtitulo`. Isso decide as filas c e d do passo 3.
3. Guardar em `backup-webflow/`: rodapé do site, rodapé do modelo Destinos, rodapé de /travel-health, script da Galeria na Home, texto do link das galerias (en e es) e a lista de `get_site_scripts`.

## 2. GitHub, primeiro envio (arquivos; nada muda na tela)
```
cd /home/claude/was-mapa-dados
C=ferramentas/consertos-2026-12-26; S=ferramentas/seo-2026-12-26
cp -rn $C/v1/. v1/
cp -n $S/menu/menu-3.60.js v1/menu/
cp $C/ferramentas/destinos/conta2/altitudes.json ferramentas/destinos/conta2/altitudes.json
cp -n $C/fila/*.json ferramentas/cms/fila/
(cd $C/v1 && find . -type f) | while read f; do cmp $C/v1/$f v1/$f; done; cmp $S/menu/menu-3.60.js v1/menu/menu-3.60.js
```
O `cmp` não pode dizer nada. Enviar e esperar `bash ferramentas/cms/espera-worker.sh` dizer PRONTO. O porteiro **não** vai neste envio.

## 3. CMS (sempre teste, trava, gravar)
Teste: `gh workflow run cms-gravar.yml -f arquivo=ferramentas/cms/fila/NOME.json -f modo=teste`. Ele só lê e guarda o backup em `backup-webflow/cms-gravar/`. Gravar: o mesmo, com `modo=gravar`. **O `dispara.sh` grava direto, sem teste:** usar só depois dele. Uma fila por vez, até o fim.

| | Fila | Trava | Itens |
|---|---|---|---|
| a | `nepal-guias-2026-12-26` (segurança, vem primeiro) | a do `gravar.py`: cada "antes" uma única vez. No backup do teste, `atualizado-em` tem de ser 24/12 | 8 |
| b | `langtang-alt-2026-12-26` | a do `gravar.py` | 4 |
| c | `seo-descricoes-historias-2026-12-26` | `python3 ferramentas/uma-foto/confere_trava.py FILA BACKUP` tem de dizer PODE GRAVAR | 24 |
| d | `seo-descricoes-historico-2026-12-26` | a mesma de c | 40 |

- **b só depois de a gravada**, e com teste novo: as duas mexem no corpo do Sagarmatha. Cada uma troca só o seu trecho.
- **c e d, conforme o passo 1.2.** Campo que não aparece na tela: gravar a fila inteira. Campo que aparece, ou dúvida: gravar só a amostra (`seo-descricoes-historias-amostra-2026-12-26` e `seo-descricoes-historico-amostra-2026-12-26`, 1 página em 4 línguas cada), olhar no passo 6 e deixar o resto para a próxima publicação.

## 4. Webflow: o que troca
| Onde | Sai | Entra |
|---|---|---|
| Rodapé do **site** | `menu-3.59.js` | `menu-3.60.js` |
| Rodapé do modelo **Destinos** `6b0837c91c01a8c7356ac753` (uma gravação só) | `servicos-destino-1.0.3.js` | `servicos-destino-1.0.4.js` |
| idem | `capa-foco-1.0.2.js` | `capa-foco-1.0.3.js` |
| Rodapé de **/travel-health** `6b2be745aa1d90d85a1958fa` | linha do `saude-1.0.7.js` | linha inteira do LEIA, item 1 |
| **Script registrado** `siteregistrados` | 1.0.1 | 1.0.2, no mesmo lugar da lista; devolver a lista inteira, com `waslegendas` |
| **Home** `64deae254b5dc28b31804160`, script de `#faixa-galeria` | `wasmosaico-1.0.5.js` | `W/site/wasmosaico-1.0.6.js` |
| **Home**, link `60c5d276-871e-3a52-f7b4-aea9a5c9effc`, em en e es | `href="#"` | página `64deae254b5dc28b31804266` (HTML no LEIA, item 4a) |

Linha com `integrity`: trocar o `integrity` junto, ou o navegador recusa o arquivo inteiro.

| Arquivo | integrity |
|---|---|
| `menu/menu-3.60.js` | `sha384-zn29ZGm9q+pTdBhoOAptvZIHayvIqXcs8g3ssxA7Qr3VWpqYu8HROn5/Ox0CowTl` |
| `destinos/servicos-destino-1.0.4.js` | `sha384-PERuO69P6gJosxDaZan6KpIzGz2eGKt1f8S71eJwzLekUqgQ+FLsC5BgTm1lfQ5E` |
| `capas/capa-foco-1.0.3.js` | `sha384-kYp+Ch2sz5iwqPeS6CE6RufIB1tAllVpVz4CnVqBlW0JOYuwUWZ8xVsB2g3GBMH4` |
| `saude/saude-1.0.8.js` | `sha384-qA7sHCiEPc7Ot0dAKtzIEhNAeLQgAj4ZaY+1GXVeFBEqj7mfThmMqCD35d9g2zpp` |
| `site/site-registrados-1.0.2.js` | `sha384-SM3hHwQ5i+QZAuMvffw0oWyvD6lRDIaZ77gUbOfNKGVWrXnZ4FlX02j0dUIJSDTp` |
| `site/wasmosaico-1.0.6.js` | `sha384-d02nrWgK5U8PQtkJRvkJFkf4xO39S2A8HqMsIyIBUf5O7x7OisaQZ9ud9fqNO0Cj` |

Reler cada valor depois de gravar.

## 5. Publicar o espelho, uma vez
Só com os passos 2, 3 e 4 completos.

## 6. Conferir (claro e escuro, 1280 e celular)
1. Qualquer página: o menu abre e troca de língua; nenhum erro vermelho no console. Se um arquivo for recusado por `integrity`, desfazer aquela linha.
2. `/destinations/manaslu`: caixa com 5.106, 5.135 e 5.160 m; Tsum "não achamos confirmação oficial".
3. `/destinations/sagarmatha-national-park`: cartão Langtang com o novo começo da trilha e o texto alternativo novo.
4. `/destinations/petra`: a porta do Mosteiro aparece no computador.
5. `/en/destinations/santa-ana-volcano`: "El Salvador" e "San Salvador" sem link. `/en/destinations/yemen`: "Saba" sem link. Um guia com "Salvador" da Bahia, como `/en/destinations/azores`: o link continua.
6. `/es`: botão das galerias abre a página; créditos em espanhol.
7. `/travel-health?pais=np`: Manaslu com 5.106 m.
8. Uma história e uma base do Histórico: a descrição nova apareceu na tela? Ficou bem?

Certo no espelho: publicar no domínio oficial como sempre.

## 7. GitHub, segundo envio: porteiro (até 29/12)
Separado, para saber de onde vem um problema. **Só depois do passo 5: o menu 3.60 tem de estar no ar antes**, também no domínio oficial, porque o porteiro agora leva `ENTRADA = true` (o site abre na língua do país; `$S/LINGUA-POR-PAIS.md`).
0. Conferir: o código de uma página aberta pelo link secreto traz `menu-3.60.js`; escolher PT e ver o cookie `was_lg=pt`. No painel Localize, o desvio automático por língua do navegador está desligado.
1. `cmp worker/porteiro.js $S/porteiro/porteiro-antes.js` (igual em 25/12, noite). Se diferir: `node $S/porteiro/monta.mjs`.
2. `MF=/tmp/mf bash $S/testes/roda.sh` termina em TUDO CERTO.
3. Copiar `$S/porteiro/porteiro.js` para `worker/porteiro.js` e `$S/testes/h1_teste.mjs` para `ferramentas/robos/h1_teste.mjs`. Enviar, esperar PRONTO.
4. Na hora: teaser nas 4 línguas (`ferramentas/cms/ver-oficial.sh`) e contagem regressiva andando. Pelo link secreto: 1 destino, 1 autor, 1 ficha da equipe, `/galerias/al-andrich-santorini`.

5. Pelo link secreto: `/` abre em português no Brasil; `/?ensaio-lingua=FR`, `US`, `AR` e `JP` levam a `/fr`, `/en`, `/es` e `/en` (digitar, não clicar; janela anônima se já escolheu língua no menu). `/en`, `/es` e `/fr` abrem sem voltar para `/`.

`HREFLANG` fica em `false`. `ENTRADA` vai em `true`. **Se o menu 3.60 não estiver no ar, não enviar assim:** pôr `ENTRADA = false`.

## 8. Desfazer
| O quê | Como |
|---|---|
| Rodapés, Home e script registrado | voltar o número de antes (e o `integrity` de antes) e publicar. Os arquivos antigos continuam no ar |
| CMS | montar uma fila com o backup do **teste** daquela fila e gravar. Se a e b foram gravadas, desfazer b antes de a |
| Porteiro | copiar `porteiro-antes.js` para `worker/porteiro.js` e enviar |
| Arquivos novos em `v1/` | deixar: sem ninguém apontando, não fazem nada |

# Acréscimo de 26/12: respostas do Alberto e guia obrigatório (mesma rodada, uma só publicação)
Fazer **dentro** dos passos acima, **antes do passo 5**. `R` = `ferramentas/respostas-2026-12-25`. Motivos e fontes: `R/SEGUNDA-LEITURA.md`.

## 9. Junto do passo 2 (GitHub, primeiro envio)
```
R=ferramentas/respostas-2026-12-25
python3 -B $R/mapa/regras_dos_guias.py --conferir   # tem de dizer IGUAL AOS GUIAS
python3 -B $R/mapa/versao_104.py --testar
cp -rn $R/mapa/saida/v1/. v1/
cp -rn $R/livro-huni-kuin/saida/v1/. v1/
cp -n $R/livro-huni-kuin/hk-fotos-livro.json $R/pedras-secas/pedras-secas.json ferramentas/cms/fila/
for d in $R/mapa/saida/v1 $R/livro-huni-kuin/saida/v1; do (cd $d && find . -type f) | while read f; do cmp $d/$f v1/$f; done; done
```
O `cmp` não pode dizer nada. São 11 arquivos novos em `v1/`. A fila `guia-obrigatorio-2026-12-26.json` já está em `ferramentas/cms/fila/`.

## 10. Junto do passo 3 (CMS), depois das filas a e b
| | Fila | Trava | Itens |
|---|---|---|---|
| e | `guia-obrigatorio-2026-12-26` (segurança) | a do `gravar.py` | 12 |
| f | `hk-fotos-livro` | `confere_trava.py` tem de dizer PODE GRAVAR | 4 |
| g | `pedras-secas` | a mesma de f | 4 |

**e depois de a e b**, com teste novo: as três mexem no corpo do Sagarmatha. Se a fila e não for gravada, **não trocar o mapa** (passo 11): a caixa mostraria frases que o guia não tem.

## 11. Junto do passo 4 (Webflow)
| Onde | Sai | Entra |
|---|---|---|
| Rodapé da página do mapa `6b072e4ec1da4130bfc80325` | `mapa-aventura-v103.js` | `mapa-aventura-v104.js` |
| Onde estiver cada script (conferir a página e a versão antes) | `perfil-livros-1.0.3.js` | `perfil-livros-1.0.4.js` |
| idem | `perfil-livros-explorador-1.0.3.js` | `perfil-livros-explorador-1.0.4.js` |
| idem | `reportagem-livros-1.0.2.js` | `reportagem-livros-1.0.3.js` |
| idem | `bib-complemento-1.0.2.js` | `bib-complemento-1.0.3.js` |
| Script registrado `wasmosaicolivros` (Biblioteca e Rota Polar) | 1.2.48 | 1.2.49 |

Se a linha tiver `integrity`, trocar junto:

| Arquivo | integrity |
|---|---|
| `mapa-aventura/mapa-aventura-v104.js` | `sha384-bVUcWB1ZDA0CTecvjkFsiTZ802p8ywTr1EzHMg7YTMvNW24jR6yC/GipnOabfT2/` |
| `livros/perfil-livros-1.0.4.js` | `sha384-tNqzLCmGhBsQYKNkpMuy/3F9ScTIJHppyPXrQruXKAl2+RD3fcdpYCkfO2e79BWU` |
| `livros/perfil-livros-explorador-1.0.4.js` | `sha384-GHYEXj+hx+EkJtoyvnuOjTPYSfvIAN2psCBq36jv4+b5/+puYUeRRvKZIh0zXZr6` |
| `livros/reportagem-livros-1.0.3.js` | `sha384-9aDpGJc9k5Z4rZSa0NdtDd/b31oCtgZ4hs1aWrnADDvv84AXPz+tnODYMkXw28V1` |
| `biblioteca/bib-complemento-1.0.3.js` | `sha384-I2S6x/2XyYEgFlyy/ym6oh+15LkiE3v02dYLzmKvT/kTSsJaD6+eaCAveaWfCdug` |
| `livros/wasmosaicolivros-1.2.49.js` | `sha384-beRxNsriqrhKgSaAsQ5QWnB3qTHa1EFe0gavErl8rsYKZjNmlligLJwEKFfw1VOG` |

## 12. Junto do passo 6 (conferir, claro e escuro, 1280 e celular)
1. `/destinations/mount-everest`: cartão "Guia no trekking" em Segurança. `/destinations/annapurna-i`: parágrafo novo em Custos e regras. `/destinations/sagarmatha-national-park`: "Não ande sozinho" com as versões.
2. Mapa: cartões do Huascarán, do Everest e de Tubbataha com a caixa "Fechamentos e regras"; ficha do Kilimanjaro com "Ninguém sobe sozinho".
3. Página do livro `una-isi-kayawa`: só a capa, sem buraco. O mesmo no card da Biblioteca.
4. O Arco de Pedras Secas: "Era 2021, em plena pandemia".

## 13. Desfazer
| O quê | Como |
|---|---|
| Fila e | montar uma fila com o backup do teste dela. Antes de desfazer b ou a. Voltar também o mapa para a v103 |
| Filas f e g | `hk-fotos-livro-DESFAZER.json` e `pedras-secas-DESFAZER.json`, com a mesma trava |
| Mapa e scripts dos livros | voltar o número (e o `integrity`) de antes e publicar |

**Depois de 30/12:** a fila `kgari-2026-12-30` não mexe nas frases da caixa do K’gari. Sempre que um guia mudar: `regras_dos_guias.py --conferir`.
