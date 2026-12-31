# Fechar cinco formulários antigos (APLICADO em 31/12/2026, 15h40, com o sim do Alberto às 15h29; ensaio com 0 falhas, execução 53017865623)

Mudou **uma linha** em `worker/porteiro.js`, dentro da lista FECHADAS.

## O que muda
Depois da abertura (31/12, 20h59), quem abrir um destes endereços vai para `/contact/send-a-message`, na mesma língua (302, sem cache). Eles também saem do mapa do site. Antes da abertura, o público não vê diferença; quem entra pelo link secreto já vê o desvio.

| Formulário | Endereço de hoje | Endereços antigos |
|---|---|---|
| Colaborador | /contact/members-area/register-contributor | cadastrar-colaborador, cadastrar-membro-colaborador |
| Galeria de fotos | /contact/members-area/submit-photo-gallery | enviar-galeria-de-fotos |
| Arquivos | /contact/members-area/upload-files | enviar-arquivos |
| Live | /contact/members-area/register-live | cadastrar-live, restrito/cadastro-de-lives |
| Parceiro operacional | /contact/members-area/register-operating-partner | cadastrar-parceiro-operacional, cadastrar-parceiro-institucional |

Os antigos valem em `/contact/members-area/` e `/contato/area-restrita/`. Tudo vale em português, /en, /es e /fr, com barra no fim e com parâmetros.

**Não muda:** send-a-message, mailing-list, report-an-error, `/contact/members-area`, parceiros, colaboradores.

## Antes do sim: três coisas para o Alberto saber
1. Em 26/12, 13h13, ele decidiu que estes formulários NÃO fecham (decisão 80). Às 22h10, que vão só para quem já combinou de colaborar. Em 29/12, que a abertura deles espera o jurídico. Fechar agora combina com a última; se alguém já recebeu o endereço, deixa de conseguir enviar por ele.
2. `/contact/members-area/submit-content` (enviar conteúdo) é um sexto endereço, "em construção" e sem campos em 26/12. Ficou de fora porque não estava no pedido. Para incluir: acrescentar `submit-content` e `enviar-conteudo` à linha e testar de novo.
3. Os envios já recebidos continuam no Webflow. Nada é apagado.

## Links que levam a eles
Menu 3.81: nenhum. Busca: nenhum. CMS guardado (aventureiros, destinos, expedições, exploradores): nenhum. Só 8 páginas antigas de planos de associação apontam para a área restrita, e elas já são desviadas. As outras coleções do CMS e o texto atual de todas as páginas não estavam na cópia: não conferidos.

## Passos
1. Na raiz do repositório atualizado: `patch -p1 --dry-run < /home/claude/formularios/porteiro.patch`. Se reclamar, parar: o porteiro mudou.
2. Ensaio no GitHub, com o simulador de verdade: pôr o .patch em `ferramentas/`, subir, e em Actions > "Ensaio da abertura" informar o caminho. Esperar 0 falhas. O repositório é público; o .patch só traz endereços.
3. `patch -p1 < /home/claude/formularios/porteiro.patch` e `node --check worker/porteiro.js`.
4. Subir só `worker/porteiro.js`. A Cloudflare publica em cerca de 1 minuto.
5. Conferir: a página inicial mostra o teaser nas 4 línguas; pelo link secreto, `/en/contact/members-area/register-live` cai em `/en/contact/send-a-message`, e essa página abre.

## Desfazer
Apagar a linha (ou `patch -R -p1 < /home/claude/formularios/porteiro.patch`) e subir. Mais rápido, em emergência: Cloudflare > was-mapa-dados > Deployments > versão anterior > Rollback.

## Limites
Endereço com maiúsculas, barra dupla ou letra codificada não é pego pela linha, como nas outras páginas fechadas. Quem já estiver com o formulário aberto na tela ainda pode conseguir enviar.

Testes: `TESTES.txt`. Comparador: `8_formularios.mjs`.
