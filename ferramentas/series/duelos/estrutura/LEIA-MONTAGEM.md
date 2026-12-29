# Montagem dos 52 duelos: versão 1.1.0 (28/12/2026)
Nada foi publicado, gravado no Webflow nem enviado. 51 duelos prontos; Vercoutter x Diop está pronto no texto e no mapa, mas segurado (`SEGURADOS`, em `textos.py`).

## O comando
Na raiz do repositório, sempre que mudar texto, mapa, ficha ou foto:
```
sh ferramentas/series/duelos/estrutura/refaz.sh --data=2026-12-29
```
`--data` = dia em que os 45 novos vão ao ar (sem ela, 2026-12-28; os seis primeiros guardam a data deles). Tem de terminar com `OK`, `faltam: nenhum` e `porteiro/corpos.js pronto, versão 1.1.0`. Um aviso é esperado: Ameghino sem foto de abertura.
Escreve em `v1-novos/1.1.0/`: 292 páginas, css, js e miniaturas dos cartões em `series/duelos/`, 11 recortes em `leves-h/`. Escreve também `webflow.json` e `porteiro/corpos.js`.
**Depois que a 1.1.0 estiver em v1/, o comando se recusa.** Aí é versão nova: `refaz.sh --ver=1.1.1 --data=...`.

## Pôr no ar, nesta ordem
1. Rodar o comando com a data certa.
2. `cp -rn ferramentas/series/duelos/estrutura/v1-novos/1.1.0/. v1/` (não regrava nada; conferi que nenhum nome existe em v1/). Enviar e esperar o Worker (`bash ferramentas/cms/espera-worker.sh`).
3. **Webflow, itens:** uma chamada `create_collection_items` na coleção `6b32909c458c6591d94e4179`, com `webflow.json` > `criar_itens` (45 itens, todas as línguas, rascunho). Se a ferramenta limitar o número por chamada, dividir.
4. Juntar os 45 ids em `ids.json`, no formato dos seis que já estão lá: `"<slug>":"<id>"`.
5. `python3 -B ferramentas/series/duelos/estrutura/montar.py --fila=2` escreve `fila/duelos-2.json`: os 45 novos e mais os da primeira leva cujo cartão ou SEO mudou (Haeckel, Wallace, Agassiz e Newton x Cassini: "vs." e "contra"). Copiar para `ferramentas/cms/fila/` e `bash ferramentas/cms/dispara.sh duelos-2.json fim`. Esperado: 4 "conferido igual" por duelo.
6. **Código das páginas:** no modelo e na entrada, trocar `head` e `footer` pelos de `webflow.json` (`modelo` e `entrada`): só muda o número, de 1.0.0 para 1.1.0. A foto de compartilhamento da entrada continua a `og-entrada-1.0.0.jpg`.
7. Publicar o espelho, olhar a entrada (filtros, busca) e 2 ou 3 duelos. Depois, com o sim do Alberto, o oficial.
8. Só então `porteiro/corpos.js` → `worker/corpos.js` (rodar `porteiro/gera.py 1.1.0` de novo antes, se o arquivo do Worker tiver mudado) e enviar. Testei com o Worker simulado: 25 de 25.
Entre 6 e 8 o oficial serve o texto 1.0.0 com o css 1.1.0: nos seis duelos não muda nada; a entrada mostra os seis até o passo 8. Fazer 7 e 8 seguidos.

`webflow.json` > `cartoes` tem, por duelo e língua, tudo o que vai ao CMS: nome, chapéu, resumo, título e descrição de SEO, quando, onde e foto.

## O que mudou no desenho
- **Quarto final:** "Segue em aberto", fundo #7a4d00 com letra branca.
- **Entrada:** 51 cartões, busca e quatro filtros (assunto, época, lugar, final). A escolha fica no `#` do endereço: o botão voltar funciona e robô não ganha endereço novo. No celular os filtros ficam recolhidos e o cartão é curto. Miniaturas próprias, de uns 30 KB, carregadas só quando chegam perto da tela.
- **Classificação e ordem:** tabela `CLASSE`, em `textos.py`. A ordem das linhas é a ordem da entrada.
- **Mais duelos:** os dois seguintes e dois do mesmo assunto. **Tribunal:** o caso que o texto cita; caso solto só quando não há nenhum.

## Arquivos
`fichas-1.txt` a `fichas-4.txt` (legendas, alt e corte) → `fichas.py` → `imagens.json`. `mapas-junta.py` → `mapas.json`. `recorta.py`: recortes. `confere-arquivos.py`: tudo que a página pede existe? `FOTOS-LICENCAS.md`: provas e o que ficou fora. `olha.py`: telas (`VER=1.1.0`).
**Para soltar Vercoutter x Diop:** tirar de `SEGURADOS`, escrever a ficha das fotos (Meroé e o Museu Egípcio já estão em v1/leves-h, vistas), versão nova.
