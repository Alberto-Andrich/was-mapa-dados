# Fotos novas nos guias e no mapa: passo a passo (24/12/2026)

Caminho: escolhidas → **gerar** (Actions) → **olhar as folhas** → **aprovar** (aqui) → **gravar** (Actions) → publicar só o espelho.
Nada foi rodado ainda: nenhuma foto baixada, nenhum guia mudado.

## Antes
- Subir junto: esta pasta e os workflows `fotos-guias-gerar.yml` e `fotos-guias-gravar.yml`.
- **Subir `consultas/lote-02.txt` dispara a busca do lote 2 sozinha.** As folhas do lote 1 em `tmp/` somam 58 MB e a busca para em 60 MB, então ela faria quase nada. Subir esse arquivo só quando `tmp/lote-01` puder sair, ou trocar `LIMITE_MB` no workflow de busca.
- **Arquivos na Cloudflare:** hoje são cerca de 19.390 publicáveis. O lote 1 põe até 468 e o lote 2 passa de 20.000, o teto do plano grátis. O plano pago aceita 100.000, com Wrangler 4.34 ou mais novo (https://developers.cloudflare.com/workers/platform/limits/). Conferir se o build do lote 2 passa.

## 1. Baixar e reduzir (uns 20 a 30 minutos, estimativa)
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-gerar.yml/dispatches -f ref=main -f 'inputs[lote]=01'
```
Grava `v1/leves-h/<chave>-800.webp` e `-1600.webp`, `prontas/lote-01.json` e as folhas `conferencia/lote-01/<slug>.jpg`.
No fim do log: as fotos com bordas mais moles, os créditos pedidos pelos autores, licença que mudou e arquivo sumido (essas duas ficam de fora sozinhas). Terminou em vermelho? Rodar de novo continua de onde parou.

## 2. Olhar as folhas
Cada foto aparece inteira, com o corte do mapa em amarelo, ao lado de um pedaço em tamanho real. A primeira é a foto atual do guia (falta em atacama-desert, death-valley e salar-de-uyuni, que não têm cópia de 1600).
- Reprovada: escrever em `fora.txt`, uma por linha: `petra 22   # tremida`.
- Crédito pedido pelo autor diferente do nosso: pôr o nome em `autores.json`.
- Ver as dúvidas das NOTAS dos dois lotes (fotos parecidas com a atual, gente na borda do Preikestolen, xian n 16, mount-fuji n 28).

## 3. Aprovar (aqui, sem rede)
```
git pull; python3 ferramentas/fotos-guias/aprovar.py 01
```
Grava `escolhidas/mapa-lote-01.json` e avisa o guia que ficar com menos de 3 fotos. Subir no repo.
**A partir daqui o mapa já mostra as fotos**: a rotina "Mapa: guias" lê esse arquivo todo dia às 5h50, ou à mão. As páginas ainda não mudaram.

## 4. Gravar nos guias
```
R=repos/Alberto-Andrich/was-mapa-dados/actions/workflows/fotos-guias-gravar.yml/dispatches
gh api -X POST $R -f ref=main -f 'inputs[modo]=teste'  -f 'inputs[lote]=01'
gh api -X POST $R -f ref=main -f 'inputs[modo]=gravar' -f 'inputs[lote]=01' -f 'inputs[guias]=petra'
```
Só gravar depois que o build da Cloudflare do passo 1 terminar. Publicar o espelho e olhar **um** guia (petra) antes dos outros:
1. a galeria tem o mesmo desenho da de `frasassi-caves` (colunas, altura das fotos, espaços);
2. foto sem esticar, no claro e no escuro, no celular e no computador; tocar na foto abre a ampliada.

Deu certo: `modo=gravar` sem `guias` faz o resto (uns 10 minutos, estimativa; pula os que já têm esta mesma galeria). Publicar só o espelho.

## Mosaico completo, foto ampliada e mapa reserva (24/12/2026, noite)
**Galeria.** `galeria.py` agora escolhe as colunas pelo número de fotos, sem espaço vazio: 2 = 2 colunas; 3 = 3; 4 = 2 x 2; 5 = 3 + 2; celular (até 767 px) = 1. O CSS vai no `<style>` da própria seção.
`modo=gravar` **troca** a galeria antiga deste script pela nova, no mesmo lugar, sem desfazer antes (o log diz TROCADA). Galeria igual é pulada; galeria feita à mão ou de outro lote não é tocada.

Ordem:
1. Subir os arquivos e esperar o build da Cloudflare (`v1/site/emb-galeria-1.0.1.js`, `v1/mini/mini-mapa-destinos-v83.js`, `v1/mini/reserva-1.0.0.svg`).
2. Corrigir a petra: `gh api -X POST $R -f ref=main -f 'inputs[modo]=gravar' -f 'inputs[lote]=01' -f 'inputs[guias]=petra'` (`$R` é o do passo 4). Publicar o espelho e olhar.
3. Bom? O mesmo comando sem `guias` faz os outros 59.
4. Foto ampliada: no Designer, Destinos Template, no Code Embed que carrega `emb-galeria-1.0.0.js`, trocar por `emb-galeria-1.0.1.js` (é a única troca). Vale para todos os guias com galeria.
5. Mini-mapa: no rodapé do modelo Destinos (página `6b0837c91c01a8c7356ac753`), trocar `mini-mapa-destinos-v82.js` por `mini-mapa-destinos-v83.js`. Detalhes em `v1/mini/LEIA.md`.
6. Publicar só o espelho e olhar um guia no claro e no escuro.

Desfazer: voltar o número no embed (1.0.0) e no rodapé (v82); galeria: `modo=desfazer`.

Falta decidir: em petra, o corte da foto do camelo (`Camel_in_front_of_the_Treasury`, foco 50 50) mostra só a cabeça dele, e a legenda fala do camelo. O foco 50 100 resolve; muda também o corte no mapa.
Fora do lote 1: `peruacu` (2 fotos) foi gravado com a grade antiga e continua com um vazio. O gerador dele já faz a nova; falta gerar e gravar de novo, se ninguém tiver corrigido o texto no CMS depois.

## Desfazer
- **Páginas:** `modo=desfazer` (com ou sem `guias`). Tira só a galeria que o script pôs e deixa qualquer correção feita depois. Publicar o espelho.
- **Uma foto só:** `fora.txt`, `aprovar.py`, subir, `desfazer` e `gravar` no guia.
- **Corpo inteiro como era:** backup em `backup-webflow/fotos-guias/gravar-lote-01-*.json.gz`; descompactar em `ferramentas/cms/fila/` e usar o "CMS gravar". Apaga correções feitas depois.
- **Mapa:** tirar as páginas não basta; apagar também `escolhidas/mapa-lote-01.json` e rodar "Mapa: guias".

## Mudança pedida em `ferramentas/mapa/gerar_guias.py` (não fiz)
Quando a foto entra no corpo do guia, o mapa esquece o foco e corta pelo meio. Na função `album`, 2 trocas, testadas numa cópia:
```
    o = []                          ->  o = []; foco = {z.get('chave'): (z.get('fx', 50), z.get('fy', 50)) for z in escolha}
    ... for l in LG}, 50, 50))      ->  ... for l in LG}, *foco.get(os.path.basename(b), (50, 50))))
```

## Achado no site, já existia
- (Corrigido na 1.0.1, falta trocar o embed.) Foto ampliada repete a legenda, porque `emb-galeria-1.0.0.js` soma alt e legenda, e em todas as galerias os dois são quase iguais. Corrigir numa versão 1.0.1 (o embed do modelo Destinos teria de apontar para ela).
- (Corrigido na 1.0.1.) No tema claro, no teste local, as setas ‹ › da ampliada ficam escuras sobre fundo escuro. Conferir no espelho.
- A legenda no tema claro dá 4,46 de contraste nas seções mais escuras (o mínimo é 4,5). A nossa galeria já corrige para 5,27; as outras dependem do tema.

## Próximos lotes
Escolher em `escolhidas/lote-02*.json` (mesmos campos do lote 1) e repetir trocando 01 por 02.
