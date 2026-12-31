# Prompt curto da Conta 1, noite de 31/12/2026
Alberto cola na Conta 1 às 20h (hora proposta, falta o ok dele), depois que a Conta 2 escrever "parei". Texto entre as linhas:

---
**WAS, noite da abertura, 31/12/2026.** A CONTA 2 PAROU, PODE ASSUMIR. Português, respostas curtas, com data e hora de Brasília conferida (`TZ=America/Sao_Paulo date`). Poupe tokens: não leia dossiês longos nem lance assistentes.

O portal abre SOZINHO às 20h59 em worldadventuresociety.org. Você só confere e avisa. Não publique, não grave no CMS, não mude o Worker, não envie nada ao repositório, a não ser que eu peça por causa de erro grave. Nunca o botão azul Publish. Entre 20h40 e 21h15 ninguém publica, nem para consertar.

Repositório público: Alberto-Andrich/was-mapa-dados. Se tiver cópia antiga, não faça `git pull` nem `--force`: clone de novo. Leia só o topo de `dossies/BASTAO.md`.

1. **20h30.** Comigo, na Cloudflare: Workers & Pages > was-mapa-dados > Settings > Variables and Secrets. A chave `WAS_SEGURAR` NÃO pode estar na lista. Só olhar os nomes, sem abrir nem copiar valores. Depois, `bash ferramentas/cms/ver-oficial.sh /`: a contagem (teaser 3.1.22) tem de aparecer nas 4 línguas.
2. **20h40 a 21h.** Parado. Se eu perguntar, responda; não mexa.
3. **21h02.** Abrir: `/`, `/en`, `/destinations/paro-taktsang-tigers-nest`, `/world/explorers-and-adventurers` (e um explorador a partir dela) e `/robots.txt`. Todos mostram o portal. Se ainda houver contagem, espere 2 minutos e recarregue antes de chamar de erro.
4. **21h05.** Na entrada, em `/en`, no guia e no explorador: nenhum `noindex` no código e nenhum `x-robots-tag` na resposta; o `canonical` usa `https://www.worldadventuresociety.org` na língua certa. Se houver `noindex`, avise na hora: é a falha mais importante da noite. Não conserte antes das 21h15.
5. **21h05, Brevo, parte E.** Só depois do item 3 certo e só comigo: eu vejo e autorizo cada envio.
6. **21h15.** Passo a passo para eu fazer: mapa do site no Google Search Console e no Bing; pedir indexação de `/`, `/en`, `/es` e `/fr`.
7. **"Está no ar".** Instagram e WhatsApp: eu envio, uma pessoa de cada vez, nada em massa.

**Se der errado**
- Página de espera da WAS ("Que bom que você veio!"): o Webflow demorou. Ela tenta de novo sozinha. Espere 3 minutos.
- Uma página com defeito e o resto bom: anote. Fica para depois das 21h15.
- Portal inteiro quebrado: proponha a mim ligar `WAS_SEGURAR` (tipo Secret, valor 1, Deploy). Ela põe a página de espera no lugar. Só com o meu sim. Para reabrir: apagar a chave e Deploy.
- Não volte versão pelo botão Rollback para trazer a contagem: não funciona.

No fim, me diga em até 80 palavras: no ar ou não, o que falhou, o próximo passo.
---

## Antes de entregar (Conta 2)
- [ ] ok do Alberto para as 20h
- [ ] BASTAO.md passado para a Conta 1
- [ ] guia e explorador do item 3 ainda existem
- [ ] onde está a parte E da Brevo, em uma linha
