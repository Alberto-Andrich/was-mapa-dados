# Segunda leitura do SEO da abertura, e os guias do Nepal (25/12/2026, noite)
**Mudou depois, por decisão do Alberto (25/12, 23h10): `ENTRADA` agora está em `true`, e o menu 3.60 vai ao ar ANTES do porteiro. Ver `LINGUA-POR-PAIS.md`. O porteiro foi montado e testado de novo.**

**Nada foi aplicado.** `worker/` e `v1/` não mudaram, e nada foi gravado no CMS nem publicado.

## Vereditos
| Item | Veredito |
|---|---|
| Porteiro novo | **APROVADO**, com 1 destino trocado. Subir só depois do passo 2 abaixo |
| hreflang | Desligado de verdade, sem efeito |
| Língua na entrada | **Ligada** para depois da abertura, por país; antes dela, nada muda para o público |
| Menu 3.60 | **APROVADO**: igual ao 3.59 mais uma linha que grava a língua no clique. O `integrity` do LEIA confere |
| 52 endereços antigos | 15 conferidos: 14 certos, 1 trocado |
| Descrições | 16 páginas **APROVADAS**, com 11 trechos corrigidos. As 2 retidas ficaram fora da fila |
| Guias do Manaslu e do Sagarmatha | Fila pronta, falta o modo teste |

## 1. Porteiro
Li o diff inteiro. `worker/porteiro.js` ainda é igual a `porteiro-antes.js`.
- **Não abre antes da hora.** Não mudaram a data, a chave, o teaser nem o caminho de quem não tem o link secreto. Os desvios novos só rodam depois da abertura ou com o link.
- **Única mudança antes da abertura, para quem não tem o link:** alguns leitores do Google e de assistentes de IA, na entrada, passam a ler o teaser em português em vez de ir para o inglês.
- **`HREFLANG` está em `false`** e não escreve nada. **`ENTRADA` está em `true`:** só age depois da abertura, ou com o link secreto. O ensaio `?ensaio-lingua=` só responde a quem tem o link secreto.
- **Teste novo, `testes/segunda_leitura.mjs`:** 17.400 pedidos iguais ao porteiro de hoje e ao novo, em 5 horas: 1 dia, 1 segundo e 1 milésimo antes da abertura, na hora exata e 1 segundo depois. Só mudou o previsto, e nenhuma página do portal apareceu antes da hora.
- **`testes/roda.sh`:** TUDO CERTO. Consertei uma falha dele: dois dos testes (antes e depois; teaser) podiam falhar e o final ainda dizer TUDO CERTO.

**Atenção:** os modelos de vídeos, lives e galerias de vídeos estavam publicados no Webflow em 22/12. As páginas não estão no índice, mas podem existir. O porteiro novo as esconderia. Por isso o passo 2 vem antes de subir.

## 2. Endereços antigos
Conferidos: os 13 abaixo, na cópia da página antiga, e as 2 galerias `al-andrich`, sem cópia, pelo mapa do site antigo e pelo índice.
- **Lives (4 de 7):** eram mesmo lives de 2020. Destino certo.
- **6 aventureiros:** as páginas antigas só tinham o nome. Destino aceitável. Quatro deles (Bruno Vargas, Thiago Salles, Tiago Santa Ritta e Vicente Albanez) têm ficha em `/staff/`, que serviria melhor, mas o Alberto ainda não decidiu se essas fichas ficam no Google.
- **`/conteudo/autores` e `/canal-was/vertical-adventures`** (página "em construção"): certos.
- **`/conteudo/canal-was`: trocado.** Era a lista das lives, não de filmes. Agora vai para a página das lives, e não para a Filmoteca. Vale também para `/content/was-channel`.

## 3. Descrições
Li as 18 nas 4 línguas contra o texto em português. Para o Histórico, a origem é o site antigo. Tamanho de todas: 120 a 155 letras.

| Página | O que mudou |
|---|---|
| Nos Trilhos da Vida (pt) | Dizia que ele conta "por que" a foto ganhou outro sentido. O texto só conta que ganhou |
| Uma Manhã Especial (4 línguas) | "às 4h" virou "por volta das 4h", como no texto |
| Upside Down (es) | "giro en kayak" virou "esquimotaje", a palavra da própria história |
| Ata constitutiva (en) | "founding charter", como no título da página |
| XI, XIII e VI Crossroads (en) | "11th", "13th" e "6th", como nos títulos |
| Caiaque vs Lava (fr), retida | Frase final sem sentido em francês |
| Todas em francês | Espaço que não quebra antes de : ; e nos números |

**Se Caiaque vs Lava voltar:** "Feito por profissionais" não está no texto da história. Confirmar antes de usar.

### Em que campo entram, e se ele aparece na página
| Coleção | Campo | É a descrição do Google? | Aparece na página? |
|---|---|---|---|
| Histórias (6 páginas, 24 itens) | `leading-de-destaque-do-texto` | Sim, pelo índice: nas 4 histórias que têm o campo preenchido, a descrição é o texto dele, inteiro | **Não sei.** Não há cópia do HTML atual |
| Histórico (10 páginas, 40 itens) | `subtitulo` | Sim: o modelo está ligado a esse campo (cópia da configuração de 22/12) | No site antigo, não: li 4 páginas com subtítulo e ele não aparecia. No atual, conferir |

Filas: `seo-descricoes-historias-2026-12-26.json` e `seo-descricoes-historico-2026-12-26.json`.
- **Valor de antes:** vazio em tudo, menos na primeira base (Socorro), que tem "Pedra Bela Vista". Histórias, nas 4 línguas, e Histórico em francês: lido nos backups de 25/12. Histórico em pt, en e es: deduzido do índice.
- **O `gravar.py` não confere esse valor sozinho.** Usar `ferramentas/uma-foto/confere_trava.py`. Provei a fila das histórias contra os backups que já existem: PODE GRAVAR.

## 4. Nepal
Fila: `nepal-guias-2026-12-26.json` (2 guias, 4 línguas). Script e corpos montados em `nepal/`. Cada "antes" bate uma única vez no corpo mais novo do repositório.
- **Manaslu, 5 trocas por língua.** A reabertura de Tsum aparecia como fato em 2 lugares, não em 1: em "Como chegar" e no cartão do vale. O parágrafo de segurança também dava o caminho como aberto. Os três agora dizem que é uma agência que afirma, ou que não achamos confirmação oficial. Mudaram ainda a data da conferência e as fontes (2 novas).
- **Sagarmatha, 3 trocas por língua.** O cartão de Langtang **já citava** Dhunche e Thulo Syafru; a releitura de hoje dizia que faltava. O que estava velho era a ponte ("não achamos confirmação"): seguia em obras em 24/12. Ficou claro também que o começo da trilha mudou. Mais a data e 3 fontes.
- **Frases:** as do Radar, com pequenas emendas para caber no parágrafo. Mantive a grafia do guia, "Syafrubesi", onde o Radar escreve "Syabrubesi".
- **Fontes:** não reabri nenhuma. Vale a conferência de hoje à noite.
- **Base:** o Sagarmatha é igual ao CMS lido em 24/12, às 17h51. Do Manaslu só há a fila de 24/12, sem leitura posterior: o modo teste decide.

## Ordem de aplicação, 26/12
1. **Nepal primeiro, porque é segurança.** "CMS gravar" com `nepal-guias-2026-12-26.json`, em teste e depois gravar. Conferir antes se `atualizado-em` é 24/12 nos dois guias.
2. **Pelo link secreto, ANTES de subir o porteiro:** abrir /videos/7k, /waslives/observando-baleias-parte-1 e /galerias-de-videos/mundo-por-terra-videos. Página que existir: tirar a linha dela de `VELHOS`, em `porteiro/monta.mjs`, e rodar o script. Aproveitar para procurar `hreflang` no código de um guia (item A2 do dossiê).
3. Rodar `cmp worker/porteiro.js ferramentas/seo-2026-12-26/porteiro/porteiro-antes.js` e `MF=/tmp/mf bash ferramentas/seo-2026-12-26/testes/roda.sh`.
4. Subir o porteiro e o `h1_teste.mjs` (passo 4 da parte 2 do LEIA). Conferir o teaser nas 4 línguas e a contagem regressiva logo depois.
5. **Descrições:** as 2 filas em modo teste, depois `confere_trava.py` em cada uma. Gravar uma página de cada coleção, publicar o espelho e olhar em claro e escuro se o texto apareceu na tela. Se não apareceu, ou se ficou bem, gravar o resto.
6. **Menu 3.60: tem de estar no ar ANTES do passo 4.**
7. Deixar `HREFLANG` desligado até o passo 2 responder. `ENTRADA` vai ligada.

**Desfazer:** porteiro, voltar `porteiro-antes.js`; CMS, gravar de volta o backup de `backup-webflow/cms-gravar/`.

## O que não conferi
O site no ar, o espelho, o Webflow e o CMS de hoje; os outros 37 endereços antigos; os textos en, es e fr do Histórico (li as descrições contra o português).
