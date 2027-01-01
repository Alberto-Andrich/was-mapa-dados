# Tempo de permanência no painel de visitas (1/1/2027, pedido do Alberto)
**Estado: proposta testada no simulador. Nada foi publicado.**

## Como funciona
- `v1/site/medicao-1.0.4.js` conta o tempo em que a página está **à vista e em uso**. Para quando a aba some e depois de 2 minutos sem nenhum sinal (rolar, tocar, mexer o mouse, teclar). Vídeo ou áudio com som, e vídeo de fora (YouTube) em que a pessoa tocou, continuam contando. Teto de 30 minutos por página.
- Ao esconder ou fechar a página, manda um aviso a `/porta/tempo` (`sendBeacon`; se falhar, `fetch` com `keepalive`). Se a pessoa volta, vai só a diferença. No máximo 20 avisos por página, e só depois dos 2 segundos que confirmam a visita.
- **Privacidade:** mesma base da contagem que já roda sem aceite. Sem cookie, sem `sessionStorage`, sem número de identificação, sem IP. O tempo vive na memória da página e o servidor guarda só somas por hora.
- **Tempo médio por visita** = tempo somado de todas as páginas ÷ chegadas de fora medidas. Assim não é preciso ligar uma página à outra, nem criar identificador.
- **Mediana:** só por página, aproximada (17 faixas de tempo). Por visita exigiria ligar as páginas da mesma pessoa; não foi feita.
- **Só gente confirmada:** mesma regra do painel. Robô declarado, disfarçado, de servidor alugado e a equipe (link secreto) ficam fora.
- **Servidor recusa:** tempo abaixo de 1 segundo ou acima de 30 minutos, número torto, texto grande, outro site (403), aviso repetido, mais de 600 por minuto.
- **Painel:** bloco "Tempo de permanência", com o dia escolhido, 7 dias, 30 dias e desde o início. A frase "Conta a partir de ..." usa a data do primeiro aviso recebido: se publicar em 1/1/2027, mostra 1/1/2027; se publicar depois, mostra a data verdadeira. Página só entra na lista com 5 medidas ou mais.

## Armazenamento
- O mesmo Durable Object de hoje, na mesma tabela `horas`. **Nenhuma tabela nova nem migração**: só divisões novas, `t-pagina`, `t-soma`, `t-faixa` e `t-total`. Nenhum número antigo muda.
- Poucas gravações: os avisos de 1 segundo viram um envio só, com 3 a 5 somas por página. O Webflow não recebe nada a mais.

## Aplicar
Na raiz: `git apply --check permanencia.patch`, depois `git apply permanencia.patch`. O patch já traz o `medicao-1.0.4.js`. Publicar tudo no mesmo envio.
Não precisa mexer em `wrangler.jsonc`.

## Desfazer
- **Só o tempo:** em `worker/porteiro.js`, voltar `MEDICAO` para `/v1/site/medicao-1.0.3.js`. O painel continua mostrando o que já mediu.
- **Tudo:** reverter o commit. Testado: o Worker antigo lê o mesmo cofre, conta normalmente e ignora os avisos novos; ao refazer, as medidas guardadas voltam.

## Limites
- Nem todo aparelho avisa a saída (celular que fecha o navegador à força, bloqueador). As visitas medidas serão menos que as confirmadas.
- Quem larga a página aberta conta até 2 minutos a mais. Num vídeo de fora não dá para saber se parou: conta até o teto de 30 minutos ou até a pessoa mexer na página.
- Aviso repetido é reconhecido por 1 a 2 minutos, na memória de cada cópia do Worker. Se a repetição cair em outra cópia, conta duas vezes; deve ser raro.
- Alguém pode forjar avisos, como já pode forjar confirmações. Robô com navegador de verdade também passa. O teto por minuto limita o estrago.
- Visita que atravessa a meia-noite tem a chegada num dia e parte do tempo no outro.
- Testado em Chromium. Safari e Firefox não foram testados.

## Testes
- `MF=/tmp/mf WORKER_ANTIGO=<pasta do worker de antes> node ferramentas/permanencia-2027-01-01/tempo.mjs [pasta das fotos]`: 56 certos, 0 falhas.
- Ensaios da abertura: 1 (2.539), 4 (5.293) e 5 (55), 0 falhas.
- Testes antigos do painel: `teste`, `cidades`, `ranking`, `confirmada`, `barras` e `atalho` passaram. `confirmada.mjs` só mudou o nome do arquivo esperado.
- As fotos usam visitas inventadas no simulador.

## Política de Privacidade (depende do Alberto)
A lista da "Contagem própria" (parte 3) não cita o tempo. Trocar a frase, em versão nova dos arquivos (`privacy-1.0.1-*.html`, apontada em `worker/corpos.js`), de preferência no mesmo envio:
- **pt:** soma visitas por hora e, por cerca de dois dias, por minuto, com página, língua, país, cidade aproximada, origem e tipo de aparelho. **Soma também o tempo em que cada página fica à vista, para calcular médias.** Não guarda IP, não usa cookie e não identifica você.
- **en:** (depois de "type of device.") **It also adds up how long each page stays in view, to work out averages.**
- **es:** (depois de "tipo de dispositivo.") **Suma también el tiempo que cada página permanece a la vista, para calcular promedios.**
- **fr:** (depois de "type d’appareil.") **Il additionne aussi le temps pendant lequel chaque page reste visible, pour calculer des moyennes.**
