# Ensaio geral da virada (27/12/2026)
Abertura: 31/12/2026, 20h59 de Brasília (23h59 UTC). Ensaiado com o Worker inteiro de hoje à tarde, no simulador da Cloudflare, com relógio falso e um Webflow de mentira.
**Nada foi aplicado.** As correções estão nos 4 arquivos `.patch` desta pasta. O roteiro da noite está no fim.

Repetir: `bash ferramentas/ensaio-abertura-2026-12-27/roda.sh` (cerca de 4 minutos, precisa do miniflare 4 em `/tmp/mf`). **Rodar de novo no dia 30**, depois da última mudança em `worker/`.

## Resumo
- **A virada funciona.** No segundo exato, as 23 páginas de prova passam de teaser a portal nas 4 línguas. Ninguém precisa apertar nada.
- **Falta uma rede para dois casos:** o Webflow falhar no pico, e precisar segurar o portal. Hoje nenhum botão traz o teaser de volta. Os remendos 1 e 2 resolvem.
- **Recomendo subir os remendos 1 e 2 até 29/12**, para ter dois dias de prova. Se não der, abrir sem eles é possível; vale o plano B do fim.

## O que passou
| Assunto | Resultado |
|---|---|
| Horas ensaiadas | 1 min antes, 1 s antes, o segundo exato, 1 min depois, 1 h depois e 1º/1/2027 |
| Páginas, 4 línguas | Home, guia, explorador, aventureiro, reportagem, galeria, série (lista e caso), Tribunal, radar (lista e nota), Histórico (lista e item), Plantão, /lives, O que fazemos, fim do mundo, mapa, livro, filme, história, autor, país. Antes: teaser ou desvio para ele. Depois: portal, código 200 |
| Site inteiro, 1 min depois | 7.944 dos 7.948 endereços do índice da busca passam. Os 4 que desviam são o edital de 2022, retirado de propósito |
| Teaser guardado no navegador | Não sobrevive à hora: o prazo da cópia encolhe até zero às 20h59. A Cloudflare não guarda o teaser. Os desvios de antes não ficam na memória |
| Quem está com o teaser aberto | Passa sozinho, entre 3 e 40 segundos depois da hora (rodei o script real da página, 300 vezes por língua) |
| Google | Nenhum `noindex` posto pelo porteiro. Canonical certo. O hreflang que vier do Webflow passa inteiro. robots.txt troca na hora. O mapa do site vai de 4 endereços para os do portal, sem as páginas escondidas |
| Páginas retidas | 23 endereços, 4 línguas, 4 formas de escrever, 4 horas: nenhum abriu, nenhum chegou ao Webflow |
| Desvios | 1.172 seguidos (retidas e site antigo): todos acabam numa página que existe, sem corrente |
| Sem www, http, en. e pt. | Levam ao lugar certo |
| Entrada por país | BR e PT em português; AR em espanhol; FR em francês; US e JP em inglês |
| Formulário do teaser | Vai direto ao Webflow, então continua valendo na virada. A contagem de inscrições também |
| Links do teaser | Só os de língua e de compartilhar; depois da hora abrem o portal |

## O que falhou
| Nº | Gravidade | Falha | Onde | Correção |
|---|---|---|---|---|
| 1 | **Alta** | Webflow fora do ar e página ainda sem cópia: o visitante vê uma tela de erro da Cloudflare, em inglês. Com erro 500, 503 ou 429, vê o erro do Webflow. Às 20h59 quase nenhuma página tem cópia | `worker/porteiro.js` 388, 389 e 411 | Remendo 1: página de espera da WAS, 4 línguas, clara e escura, que tenta de novo sozinha |
| 2 | **Alta** | Nada segura o portal nem traz o teaser de volta. O botão Rollback não adianta: toda versão tem a mesma data. Mudar a data no código leva de 2 a 5 minutos, e o teaser reposto diria "já está no ar" e recarregaria sem fim | `worker/porteiro.js` 7; script no fim do cabeçalho de `worker/teaser-html.js`; `teaser-3.1.21.js` | Remendo 1: chave `WAS_SEGURAR` no painel da Cloudflare |
| 3 | Média | Webflow lento: a cada 10 minutos, quem chega espera por ele, mesmo havendo cópia. Não há prazo máximo | `worker/porteiro.js` 385 a 388 | Remendo 2: entrega a cópia na hora e atualiza por trás; Webflow mudo por 10 s conta como fora do ar |
| 4 | Média | As listas da home e dos perfis podem passar do limite da API do Webflow. Uma língua, num ponto da Cloudflare, gasta 75 pedidos se tudo estiver sem cópia; 10 pessoas juntas numa só lista gastam 60. O limite é [120 por minuto](https://developers.webflow.com/data/v2.0.0/reference/rate-limits) nos planos CMS e Business. O site não cai: a home mostra menos itens e alguns blocos somem | `worker/index.js` 133 | Remendo 3: usa o [endereço com cópia do Webflow](https://developers.webflow.com/data/docs/working-with-the-cms/content-delivery), que não gasta o limite |
| 5 | Baixa | Depois da abertura, o link secreto vai para "página não encontrada", e a chave segue para o Webflow | `worker/porteiro.js` 414 (só vale antes da hora) | Remendo 1: leva à home |
| 6 | Baixa | A busca do site ainda mostra o edital de 2022; o clique desvia | `ferramentas/busca/gerar_indice.py` 26 | Remendo 4; some na rodada seguinte do robô da busca |

Sem remendo, por serem pequenas:
- Aparelho com o relógio 5 minutos adiantado recarrega o teaser umas 15 vezes até a hora. Entra certo.
- Quem estiver preenchendo o formulário às 20h59 perde o que digitou.
- Endereço de página retida com maiúscula (`/World/Huni-Kuin`) passa pelo porteiro. Só o Webflow real diz se abre. Testar um pelo link secreto.
- Um dos perfis escondidos: o perfil está escondido, mas a ficha da equipe (em `/staff/`, só o nome) abre e aparece na busca do site. Decisão do Alberto.

## Webflow, Cloudflare e cotas
- **Pedidos por visitante:** 1 ao Worker por página aberta, mais as listas. Fotos e scripts de `/v1/` não contam como pedido ao Worker.
- **Ao Webflow:** 1 pedido por página a cada 10 minutos, em cada ponto da Cloudflare. Exceção: quem chega no mesmo instante a uma página sem cópia (200 visitas juntas, 200 pedidos; as 200 seguintes, zero).
- **Sem cópia nunca:** busca, endereço com `?algo=` (menos marcas de campanha) e "não encontrada".
- **Workers pago:** [sem limite diário](https://developers.cloudflare.com/workers/platform/limits/) de pedidos. Se o plano caísse para o gratuito, seriam 100 mil por dia, e o site tem 22,9 mil arquivos contra 20 mil permitidos. **Conferir no dia 30 se a assinatura está em dia.**
- **KV:** não usamos. **Contador de visitas:** junta os pedidos de cada segundo num envio só; se falhar, a página não sente.
- **Não ligar** o "Workers Cache" no painel antes da abertura: ele guardaria respostas na frente do porteiro. Hoje não está no `wrangler.jsonc`.

## Remendos
| Arquivo | Muda | Sozinho? | Desfazer |
|---|---|---|---|
| `1-espera-e-chave.patch` | `porteiro.js`, `index.js` | sim | `patch -R` |
| `2-copia-enquanto-refaz.patch` | `porteiro.js` | sim, mas rende mais com o 1 | `patch -R` |
| `3-listas-api-cdn.patch` | `index.js` | sim | `patch -R` |
| `4-busca-sem-edital.patch` | gerador do índice | sim | `patch -R` |

Aplicar, na raiz: `patch -p1 < ferramentas/ensaio-abertura-2026-12-27/1-espera-e-chave.patch`, e assim por diante.
Com os três do Worker: virada 2.539 certos e 0 falhas; Webflow ruim 14 e 0; remendos 55 e 0. Testes antigos: cópia 14 e 0, teaser 44 e 0, decisões 174 e 0, SEO 2.584 e 2 (as duas do edital).
**Efeito do 2:** depois de publicar uma mudança, a primeira pessoa a abrir a página ainda pode ver a versão anterior; a seguinte vê a nova.
**Depois do 3, conferir:** `/v1/cms/destinos-home-1.json?l=en` tem de responder 200. Não testei com o Webflow real; se o endereço novo recusar, o Worker usa o de sempre.

### A chave WAS_SEGURAR (só existe com o remendo 1)
Ligar: painel da Cloudflare > Workers & Pages > was-mapa-dados > Settings > Variables and Secrets > Add. Tipo **Secret**, nome `WAS_SEGURAR`, valor `1`, botão **Deploy**.
Tem de ser Secret: uma variável de texto some no envio seguinte.
- **Antes das 20h59:** nada muda na tela. Na hora, em vez do portal, aparece "Estamos nos últimos ajustes".
- **Depois das 20h59:** o portal dá lugar a essa página. O link secreto continua mostrando o portal, para conferir o conserto.
- **Abrir de novo:** apagar a chave e apertar Deploy.
- **Ensaiar no dia 29 ou 30:** ligar, ver que o teaser segue igual, **apagar**. Não esquecer ligada.

## O que não deu para conferir daqui
Não abri nenhuma página real, nem o painel da Cloudflare, nem o do Webflow. Por isso ficam para a noite ou para antes dela:
- se o Webflow manda algum aviso `noindex` no domínio oficial (o link secreto o encobre: **só dá para ver depois da abertura**);
- se o hreflang e o mapa do site vêm certos do Webflow;
- se o site publicado no oficial é o mais novo;
- a aparência da página de espera num navegador (medi só o contraste: 14,7 no claro, 15,3 no escuro, botão 6,9).

---

# Roteiro da noite de 31/12 (horário de Brasília)
**À tarde, até 19h30:** publicar o Webflow no domínio oficial. Depois, **ninguém mexe**: nada de publicar, gravar no CMS nem subir para `worker/` ou `v1/` até 21h30. Os robôs seguem sozinhos (índice da busca 21h17, Plantão 21h23, alertas 21h41) e podem gerar envios novos; é normal.

| Hora | O que olhar | Se der errado |
|---|---|---|
| **20h30** | 1. Teaser nas 4 línguas, contagem em 29 minutos. 2. Pelo link secreto: home, /lives, um guia, o mapa. 3. [Cloudflare](https://www.cloudflarestatus.com) e [Webflow](https://status.webflow.com) sem aviso. 4. A chave `WAS_SEGURAR` **não** está na lista. 5. Aquecer: pelo link secreto, abrir as 4 entradas, /lives, /news-now, /world/adventure-map e /content/photo-galleries com `?ensaio-cache=1` no fim (nas entradas: `/en?ensaio-cache=1`). Vale só para o ponto da Cloudflare que atende quem abriu | Portal quebrado pelo link secreto: ligar a chave **agora** e consertar com calma |
| **20h59** | Teaser aberto no celular, sem tocar. Em até 40 s ele vira o portal. Numa janela anônima, abrir o endereço: portal | Continua no teaser às 21h01: recarregar; conferir o relógio do aparelho; tentar outra rede |
| **21h05** | 1. As 4 entradas e uma página de cada tipo. 2. **O mais importante, noindex:** `curl -sI https://www.worldadventuresociety.org/lives` tem de dar 200 e **não** pode ter a linha `x-robots-tag`. 3. No código da mesma página: nenhum "noindex", e 4 ou 5 linhas de hreflang com o nosso endereço, não o do espelho. 4. /robots.txt cita GPTBot; /sitemap.xml tem milhares de endereços. 5. /world/huni-kuin e /world/itineraries desviam | Achou `noindex`: não fechar o site. É ajuste no Webflow ou no porteiro, e há horas de folga antes de o Google reler |
| **21h30** | 1. Painel de visitas: os números sobem. 2. Repetir 5 páginas. 3. Google Search Console e Bing: enviar o mapa do site e pedir a indexação de /, /en, /es e /fr. 4. Facebook e LinkedIn: pedir releitura do endereço, para a prévia deixar de mostrar o teaser. 5. Aviso prometido a quem se inscreveu no teaser: exportar os inscritos **depois** das 21h, para não perder os da última hora | Home com menos itens: limite da API do Webflow; melhora sozinha em minutos |

## Se der errado depois da abertura
1. **Uma página com problema:** não fechar o site. Desviar só ela no porteiro.
2. **Muitas páginas com "O portal volta já":** o Webflow caiu. Esperar; cada página volta sozinha.
3. **Portal todo quebrado:** ligar `WAS_SEGURAR`. O público vê "Estamos nos últimos ajustes"; o link secreto mostra o portal. Consertar, conferir e apagar a chave.
4. **Quebrou logo depois de um envio nosso:** Cloudflare > was-mapa-dados > Deployments > versão anterior > Rollback. Só desfaz mudança do Worker; não traz o teaser.
5. **Nunca** apagar as rotas do domínio no painel: tira o porteiro da frente e mostra as páginas escondidas.

**Plano B, sem o remendo 1:** em `worker/porteiro.js`, linha 7, trocar a data por uma nova e, nas 4 páginas de `worker/teaser-html.js`, trocar a mesma data em `Date.UTC(2026,11,31,23,59,0)`; subir. Leva de 2 a 5 minutos. O teaser volta sem recarregar em laço, mas ainda com a frase "o novo portal está no ar" e sem a contagem, porque essa parte está em `teaser-3.1.21.js`.
