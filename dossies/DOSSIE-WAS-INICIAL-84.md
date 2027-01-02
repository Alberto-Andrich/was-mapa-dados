# Dossiê do WAS Inicial 84 para o WAS Inicial 85 (2/1/2027)

Estado técnico. Decisões: `DECISOES-ALBERTO.md` (linhas de 31/12 em diante). O que falta: `RELATORIO-WAS-INICIAL-84.md`.

## Versões no ar
Porteiro 41b (`10b86190`) · menu 3.96 · rodizio-capas 2.8.4 · serie-home 1.8.0 · destinos-atlas 1.0.54 · mini-mapa v160 · destinos v94 · aventureiros v10 · cat-16 · catgaleria 1.0.14 · categorias-exploradores 1.0.13 · gp-complemento 1.0.3 · newsletter/inscricao 1.0.5 · Privacidade 1.0.2 · medicao 1.0.4. Próximo porteiro: 42. (serie-home, catgaleria, categorias-exploradores e gp-complemento são carregados pelo Webflow, não pelo porteiro.)

## Webflow
- Site `5c8fb586e1e6032286bcf1ef`. Línguas do CMS: pt `64deae2f4b5dc28b318084c2`, en `6b084c5316d65d07bf2c66dc`, es `6b084c5316d65d07bf2c66dd`, fr `6b0db0cbbd280a2da6c9d11f`.
- Coleções: Destinos `6b0837c81c01a8c7356ac72e` · exploradores `6b0837c0a87db1ef502abe95` · perrengues `6b0a4414927d38441aee179b` · mistérios `6b2c800ee0488ff0c5f956ec` · radar `6b0980a99af63138cccd2430` · expedições `6b1914422cd4eee437582df2`.
- Espelho: `customDomains: []` e `publishToWebflowSubdomain: true`. Oficial: `["69f8963bf7ee04af9b3b503c","69f8963bf7ee04af9b3b501c"]` e `false`. Cada publicação 2 vezes, com 95 segundos entre uma e outra.
- Fila do CMS: JSON em `ferramentas/cms/fila/`; `bash ferramentas/cms/dispara.sh <arquivo>.json teste`, depois `fim`.
- Conferir no site com `?utm_source=conferencia`, para não contar como visita.

## Enviar ao repositório
Clonar em `/home/claude/was-mapa-dados`: `envia.sh` e `espera-worker.sh` têm esse caminho fixo.
`git pull -q --ff-only`; `bash ferramentas/envia.sh "mensagem" arquivos…`; `bash ferramentas/cms/espera-worker.sh` tem de dizer PRONTO. Nunca mostrar `ferramentas/guias/ids.json`.

## Receita do porteiro (mudança em `worker/`)
1. Editar `worker/*.js`; `node --check`.
2. `git diff worker > ferramentas/fotos-reserva-2026-12-31/porteiro-N.patch`; `git checkout worker`.
3. Enviar o patch e os arquivos novos de v1; `gh workflow run ensaio-abertura.yml --ref main -f remendo=<caminho do patch>`.
4. Com 0 falhas: `git pull`, `git apply` do patch, `envia.sh` do worker, `espera-worker.sh`.
Arquivo .js ou .json já publicado não se edita: cria-se versão nova.

## Porteiro 41b: banda
- `worker/cofre-paginas.js`: uma cópia de cada página para o mundo. Desligar: `LIGADA = false`.
- `worker/arquivos-wf.js`: CSS e JS pela Cloudflare, `TROCA = false` (desligada; não ligar sem medir).
- Redes apressadas (40 páginas diferentes em 5 min, ou 120 na cidade) recebem cópia de até 24 h; navegador suspeito, 6 h. Cabeçalho `x-was-copia`: nova, guardada, refazendo, mundo, socorro.
- Medidas: ciclo de 4/12 a 3/1, 270,69 GB, só 21,97 GB de arquivos; 1/1, 3,59 GB. Suspeito principal: `sitemap.xml` (7,9 MB, 163 KB comprimido), agora guardado 1 hora. Não provado.
- Estratégia do Alberto (1/1, 21h54): cada robô abusivo ganha uma defesa, sem fechar a porta a Google, Bing e gente.
- Painel de visitas: `/porta/painel` no site oficial; só abre com a entrada dele, no Chrome.

## Formato das capas da home
Painel único: 1440 × 604 no computador (`.capa-mosaico.capa-unica`, `clamp(340px,42vw,604px)`). Retrato: busto, até o peito, com respiro acima da cabeça. Montanha: o cume inteiro.

## Newsletter e Brevo
- Inscrição do site > aviso do Webflow > `worker/boas-vindas.js` > listas da Brevo e e-mail de boas-vindas. Importação na Brevo não dispara boas-vindas.
- Listas: #3 geral, #13 PT, #12 EN, #11 ES, #10 FR, #4 teste, #14 "Abertura PT 2", #15 "Levantamento 02-01-2027" (vazia). 79 contatos em 2/1. Plano grátis: 300 e-mails por dia.
- A importação da Brevo exige declarar aceite dado nos últimos 2 anos. **Não marcar por quem aceitou antes disso.** Por isso o convite sai pelo Gmail da WAS.
- Todo e-mail leva o link para sair e o da Política de Privacidade.

## Aprendido neste chat
- Gmail no Chrome: colar o HTML por evento de colagem funciona; clicar no assunto por coordenada falha, porque a linha "Para" muda de altura. Usar a referência do campo e conferir destinatário e assunto antes de cada envio.
- A janela "editar informações" do Gmail abre fora do alcance do Claude.
- O conector de e-mail é do Gmail pessoal do Alberto, não do da WAS.
- Planilha aberta no Excel: conferir se há arquivo começando com `~$` antes de gravar, e usar a hora de modificação como trava.
- O Mail do Mac escondia mensagens por categorias: desligadas nas 3 contas da WAS.
- Assistentes: no máximo 5 com o navegador da nuvem; não usam git, não publicam, não usam o Chrome do Alberto.
