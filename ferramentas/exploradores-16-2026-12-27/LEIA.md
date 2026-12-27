# Os 16 exploradores da Conta 2, prontos para gravar (27/12/2026)

Nada foi enviado, gravado no Webflow nem publicado. Os `.py` da Conta 2 não mudaram: os ajustes ficam em `ajustes.py`.

**Só falta de fora: 32 fotos, os ids e a vista na tela.** Nenhum dos 16 existe no site (índice de busca, com outros nomes).

| Lote | Perfis (nesta ordem) | Por quê |
|---|---|---|
| **A** | luis-pardo, jose-maria-sobral, heinrich-barth, dorugu, marianne-north, luiz-cruls, edgard-roquette-pinto, evliya-celebi | 7 têm a pessoa na foto; Evliya abre com a folha de rosto do livro |
| **B** | faxian, ibn-fadlan, ibn-jubayr, enrique-of-malacca, isabel-barreto, nobu-shirase, naomi-uemura, therese-of-bavaria | texto e mapa iguais em qualidade, mas sem retrato: a foto é lugar, objeto ou desenho, e a legenda diz isso |

Barth e Dorugu têm link um para o outro: gravar juntos (já estão no mesmo arquivo).

## Situação em 27/12, 17h45
**Feitos, para A e B de uma vez:** 1 a 6. Os 16 itens existem em rascunho (`ids.json`), as filas têm id, o `mini-mapa-v150.js`, a `cat-7` e os dois scripts 1.0.5 estão em `v1/`. **Falta:** 7 a 13. O 11 pode ir antes; o 12 só com os perfis no ar.

**Recortes da WAS** (`recortes.py`, chaves em `lote.json`, "Recorte da WAS" na legenda e no crédito, 4 línguas): Barth, Cruls, North e Barreto (principal) e Dorugu (segunda). A assinatura de Barth ficou fora, porque está colada ao carimbo da biblioteca. Os arquivos de `textos/` e `fotos-16.txt` são de antes dos recortes.

**Retratos:** nada melhor na busca. "HenriqueofMalacca.jpg" (abdullatif hamidin, CC BY-SA 2.0) é foto de uma estátua imaginada, do Museu Marítimo de Malaca. "Enrique melaka.png" é um mapa. "Le monument de pierre" é a pedra com a história do túmulo de Shirase.

## O que fazer, em ordem
Na raiz, com `P=ferramentas/exploradores-16-2026-12-27`. Os passos 3 a 12 podem ser só com `A` e, depois, com `B`.

1. **Data.** `lote.json` está com `2026-12-28`, 12h. Se for outro dia, trocar `data` e rodar `python3 -B $P/montar.py`.
2. **Fotos.** Somar `fotos-so-nomes.txt` ao fim de `ferramentas/fotos-leves/commons-capas-2.txt` (ver antes se termina em quebra de linha), enviar, esperar o workflow **Fotos leves**, `git pull` e `python3 -B $P/montar.py fotos AB`.
   Abrir as 32 e comparar com `fotos-16.txt`, que traz crédito, licença, página e o que olhar em cada uma. **Ninguém viu as fotos nesta conta.**
   - Margem, carimbo ou marca do Google (Barth, Dorugu, talvez Cruls): `commons-recortes.txt`, depois `"chaves": {"dorugu": {"sec": "chave-nova"}}` em `lote.json`. O recorte só serve para a segunda foto; a principal precisa também da cópia de 800.
   - **Busca de retratos (opcional, antes do lote B):** copiar `buscas/rodada-1-retratos.txt` por cima de `ferramentas/buscar-commons/consultas.txt` e enviar. São 10 buscas: Shirase, Uemura, Teresa da Baviera e outros. As rodadas 2 a 5 só reconferem a licença das 32 pelo nome do arquivo.
3. **Criar os itens** de `criar-lote-A.json` em rascunho, 4 línguas, coleção `6b0837c0a87db1ef502abe95`, só nome e slug. Guardar em `$P/ids.json`: `{"luis-pardo":{"id":"24 letras"}, ...}`. O nome sai em português; a fila põe o de cada língua.
4. `python3 -B $P/montar.py ids A` põe os ids em `ferramentas/cms/fila/exploradores-16a-1.json`. Antes disso a fila tem marcador `ID:` e a API recusa.
5. **Mini-mapa.** `python3 -B $P/gerar_mini.py instalar` grava `v1/mini/mini-mapa-v150.js`, com os 16 de uma vez. Se já houver outro mais novo que o v149, ele parte do mais novo sozinho. A prévia está em `saida/v1/mini/`.
6. **Categorias.** `python3 -B $P/montar.py categorias A` cria a pasta `v1/exploradores/cat-7` e os scripts `categorias-exploradores-1.0.5.js` e `catgaleria-1.0.5.js`, e mostra o `integrity`. Rodando B depois, sai a `cat-8`; com `AB`, uma só vez.
7. **Enviar**, esperar o Worker e gravar: `bash ferramentas/cms/dispara.sh exploradores-16a-1.json fim`. A gravação tira do rascunho.
8. **Webflow.** No rodapé do modelo `6b0837c0a87db1ef502abea0`, guardar cópia e trocar só o número do mini-mapa. Trocar os 2 scripts de categoria (páginas e ids: passo 9 de `ferramentas/exploradores/lote-w78/APLICAR-PASSO-A-PASSO.md`).
9. **Guias, mão dupla.** "CMS gravar" em modo teste com `exploradores-16a-lugares-ler.json`, `git pull`, `python3 -B $P/montar.py lugares A`, enviar e gravar `exploradores-16a-lugares.json`. Nunca gravar o `-ler`.
10. **Publicar no espelho e olhar**: 1 página por língua, claro e escuro, celular e computador, sempre com o mapa. Primeiro Shirase e Uemura (globo polar), Isabel Barreto (passa pela linha da data) e Enrique (abre no plano). Só então o oficial.
11. **Mapa dos exploradores.** `python3 -B $P/mapa_exploradores.py aplicar` e o workflow **Mapa: exploradores**. Soma nascimento, ficha e lugares da vida. Os 16 podem entrar já: perfil não publicado fica fora sozinho. Ibn Fadlan e Enrique não têm ponto, porque a origem é desconhecida ou disputada.
12. **Linha do tempo e Neste dia**, com os perfis no ar: `python3 -B $P/aplicar-eventos.py mostrar A`, depois `aplicar A`. São 26 fatos (24 com dia; Faxian e Dorugu só na Linha do tempo) e 3 links em fatos antigos. Para o texto de contexto do Neste dia, rodar `ferramentas/neste-dia/contexto-2026-12-26/gerar.py` como no `LEIA.md` de lá.
13. **Outros nomes**, para o ligador: `python3 -B $P/variantes.py aplicar A`. E a linha em `ENTRADAS-NO-SITE.md`.

Os arquivos dos passos 11 a 13 têm endereço fixo e mudam no lugar, como nos lotes anteriores.

## O que mudou nos textos
- **Mapa da WAS, um por página**, com data e texto em cada ponto. O mapa desenhado saiu: se o interativo não abrir, aparece o globo neutro.
- **Enrique:** link e botão para o caso do Tribunal (Elcano ou Enrique?), que não existia quando o perfil foi escrito.
- **Shirase:** a ficha explica por que outros sites dizem 13 de junho: é o dia 13 do sexto mês no calendário antigo.
- **Sobral:** o dia do doutorado varia entre 28 e 31 de maio de 1913.
- **Ibn Jubayr e Faxian:** nos dados para o Google saíram os dias e a data de morte que as fontes não sustentam.
- **Cruls:** no mapa, "fronteira do Javari", com ponto só aproximado. Nenhum mapa traz aldeia ou lugar de povo isolado.
- **Nomes no cartão:** Luis Pardo, Nobu Shirase, Naomi Uemura e Teresa da Baviera (com a forma de cada língua), iguais ao título de busca.
- **Roquette-Pinto** agora leva a Luiz Cruls.

## Mini-mapa v150
É o v149 com os 16 mapas e o do Aleixo Belov corrigido (Cambridge Bay em agosto de 2022; ver `ferramentas/belov-cambridge-bay-2026-12-27/`), `mapa-vulcoes-v5` e `dados-v9` (ficha nova do Kīlauea). A `dados-v9` tem todas as frases da `dados-v6`, sem tradução diferente, e mais 5.

## Páginas que devem apontar para eles
O ligador cobre boa parte. Olhar: Endurance, Shackleton, Frank Wild (Pardo); Otto Nordenskjöld e o livro de Sobral; Magalhães, Elcano e o caso do Tribunal (Enrique); Marquesas e Torres (Barreto); Ibn Battuta (Ibn Jubayr); Rondon (Roquette-Pinto); Ynés Mexía e Peter Lund (North); Xuanzang e Hyecho (Faxian). Os livros South, The Endurance e Dos años entre los hielos: ligar pela API, os ids não estão no repositório.

## Desfazer
- Perfis: itens de volta a rascunho e publicar. Não apagar.
- Guias: gravar de volta a cópia que o workflow deixa em `backup-webflow/cms-gravar/`.
- Rodapé: número antigo do mini-mapa. Categorias: scripts 1.0.4 (leem a `cat-6`, que não muda).
- `aplicar-eventos.py desfazer A` e `mapa_exploradores.py desfazer`. Nomes: tirar as entradas de `v1/links/grupos.json`.

## Conferência
Ver `CONFERENCIA.md`. Textos inteiros para ler: `textos/pt.md`, `en.md`, `es.md`, `fr.md`.
