# Burocracia de viagem: passar de 199 para 203 (bloco 1)

Preparado em 24/12/2026. Nada foi publicado, nem gravado no Webflow, nem enviado ao GitHub.

**Entram:** Groenlândia, Ilhas Faroé, Ilhas Cook, Niue. São os que têm regra própria e fonte que cobre os 199 passaportes.

## 1. Arquivos a enviar (todos novos)
Primeiro envio:
- `v1/burocracia/burocracia-1.0.22.js`
- `v1/burocracia/territorios-1.json` (fichas, 4 línguas)
- `v1/burocracia/territorios-1.geojson` (contornos do mapa)
- `v1/burocracia/minimapas-territorios-1.json` (mini mapas dos cards)
- `v1/teaser/teaser-3.1.10.js` e `v1/teaser/teaser-3.1.10.css`

Segundo envio (depois de conferir que os de cima abrem no Worker):
- `ferramentas/burocracia/`: `territorios_base.py`, `bloco1.py`, `territorios.py`, `versao_1_0_22.py`, este arquivo
- `ferramentas/teaser/`: `versao_3_1_10.py`, `head-3.1.10.html`, `footer-3.1.10.html`
- `worker/teaser-html.js`, regerado com `node ferramentas/teaser/porteiro_html.mjs 3.1.10` (é ele que põe o teaser no ar)

Atenção: mudar qualquer coisa em `ferramentas/burocracia/` dispara a rotina `burocracia.yml`. Ela só reescreve `dados.json` e `paises.geojson`, que a página não usa mais; não toca nos arquivos novos.

## 2. Webflow (rodapé livre das páginas, `set_page_freeform_code`)
| Página | Id | Antes (pelo LEIA; reler antes de gravar) | Depois |
|---|---|---|---|
| /travel-requirements | 6b2740e198044dd0f43c036a | `burocracia-1.0.21.js` | `burocracia-1.0.22.js` |
| 8 fichas (Nepal, Tanzânia, Argentina, Islândia, Quênia, Austrália, Indonésia, Canadá) | ver `backup-webflow/burocracia-ata-2026-12-21/` | `burocracia-1.0.20.js` | `burocracia-1.0.22.js` |
| Peru e Chile | 6b274145fdab2014a65c7c7f, 6b2741487c0444bf13872a19 | `burocracia-1.0.6.js` (pelo LEIA, nunca subiram) | podem ficar |

Só muda o número da versão; o resto do rodapé fica igual. Guardar o antes e o depois em `backup-webflow/burocracia-201-2026-12-24/`.
A página principal já basta para os 203: os territórios abrem em `/travel-requirements?pais=gl` (fo, ck, nu). As fichas podem ir depois.
Título, descrição e abertura da página dizem "cada país", sem número: nada obrigatório a trocar.

## 3. Ordem
1. Primeiro envio e conferir os endereços no Worker.
2. Rodapé de /travel-requirements, depois as 8 fichas. Publicar só o espelho.
3. Conferir: "203 países e territórios" no aviso, "Fichas por país e território (203)", ficha da Groenlândia, escuro e claro.
4. Só então o teaser 3.1.10: o número da barra sai de 199 para "200+" e a frase da Burocracia vira "Mais de 200 países e territórios".

## 4. Desfazer
- Burocracia: rodapés de volta para o "antes". Os arquivos novos podem ficar no Worker sem uso.
- Teaser: `node ferramentas/teaser/porteiro_html.mjs 3.1.9` e enviar `worker/teaser-html.js`.

## 5. Por que em arquivos à parte
Os 199 vêm da base aberta Entry Requirements Dataset; `gerar2.py` reescreve a pasta `v2/` inteira e apagaria fichas nossas. Por isso os territórios ficam em `territorios-N.*`, e o script junta tudo na hora. Se esse arquivo falhar, a página abre com os 199 de antes (testado).
A contagem sai dos dados: nunca mais se escreve o número à mão na Burocracia.
Blocos seguintes: criar `blocoN.py`, rodar `python3 ferramentas/burocracia/territorios.py N <pasta Natural Earth>` e `python3 ferramentas/burocracia/versao_1_0_22.py N 1.0.<nova>`. Nunca regravar um N já publicado.

## 6. Onde o 199 aparecia escrito
- Burocracia 1.0.21: linha do aviso (4 línguas); o título das fichas e o resumo do mapa já contavam sozinhos.
- Teaser 3.1.9: barra de números e lista da Burocracia (4 línguas).
- Menu, busca e Outros serviços: não trazem o número.

## 7. O que ficou "confirme no consulado"
| Território | Campos sem fonte oficial aberta |
|---|---|
| Groenlândia | formulários; multa por passar do prazo |
| Ilhas Faroé | formulários; multa |
| Ilhas Cook | multa |
| Niue | multa |

São 6 campos e nenhum passaporte (conta refeita pelo segundo leitor em 24/12).

## 8. Cuidados com as fontes
- Groenlândia e Faroé: a regra é "quem entra sem visto na Dinamarca entra sem visto aqui" (nyidanmark.dk). A lista por passaporte foi tirada da ficha da Dinamarca que já temos (Regulamento UE 2018/1806). O site Visit Greenland ainda mostra Vanuatu como dispensado e a lista da União Europeia não: ficou a da União Europeia.
- Niue: a lista oficial não traz a Nova Zelândia, mas a página de perguntas do mesmo site diz que é dispensada; a ficha explica isso. Reino Unido e Portugal seguem o Regulamento de Imigração de Niue de 2011: dispensa para quem tem direito de residência permanente no próprio país; a ficha diz isso. Brasileiro precisa pedir visto antes.
- As páginas foram lidas por um serviço que às vezes entrega uma cópia de dias antes. Onde a data da cópia aparecia, é ela que está em "conferido em" (14 a 23/12); onde não aparecia, está 24/12.
- Carnê ATA: Faroé está na lista do governo britânico; na Groenlândia não é aceito (manual da ICC, ficha da Dinamarca, 29/05/2026); Cook e Niue não estão nas listas.

## 9. Testes
Playwright local, telas em `/home/claude/w74/buro201/`: lista e fichas, escuro e claro, 390 e 1440, amostras nas 4 línguas; 203 cards e 203 mini mapas; nenhum texto com contraste abaixo de 4,5; sem rolagem para o lado. As fotos de satélite não carregam no teste (sem rede), só o mapa-base.
