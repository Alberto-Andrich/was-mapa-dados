# Os 23 exploradores de 28/12/2026, prontos para gravar

Nada foi enviado, gravado no Webflow nem publicado, e nada foi escrito fora desta pasta. Tudo o que é para o repositório está em `saida/`, com o mesmo caminho; quem copia é `instalar.py`. Os `.py` de origem não mudaram: os ajustes ficam em `ajustes.py`, e os scripts releem os textos a cada vez.

| Lote | Perfis | Subir juntos |
|---|---|---|
| **N** (9) | Haeckel, Miklouho-Maclay, Serpa Pinto, Capelo, Ivens, La Condamine, Maupertuis, Hooker, Caton-Thompson | Haeckel e Maclay; os 3 portugueses; La Condamine e Maupertuis |
| **A** (4) | Agassiz, Hartt, Fritz Müller, Chagas | Agassiz, Hartt e Müller |
| **C** (5) | Habeler, Kellas, Roosevelt, Meggers, Uhle | Habeler e Kellas; Roosevelt e Meggers |
| **D** (5) | Kane, Hayes, De Long, Finney, Bretz | Kane, Hayes e De Long |

Os 23 têm PODE nas LEITURA.md, e o script recusa quem não tiver. **Mais simples: os 23 de uma vez.** Para um lote só, pôr a letra no fim de cada comando (`N`, `A`, `C`, `D` ou juntas); sem letra, valem todos.

## Situação (28/12, 13h55)
Fotos no lugar, ids nas 4 filas e na base das categorias, `conferir_fila.py` sem erro nos 92 itens. **Começar no passo 3, só `instalar.py`** (os outros comandos já rodaram; repetir se algum texto mudar). Falta ver na tela, claro e escuro, com o mapa.

**Segunda leitura feita (14h): PODE nos 4 lotes.** O que mudou está em `LEITURA.md`; tudo já foi gerado de novo.

## O que fazer, em ordem
Na raiz, com `P=ferramentas/exploradores-23-2026-12-28`.

1. **Fotos: feito.** Era: somar as 3 linhas de `FOTOS-A-PEDIR.txt` ao fim de `ferramentas/fotos-leves/commons-capas-2.txt`, enviar, esperar "Fotos leves" e trazer.
2. **Itens: feito**, pela conversa principal. Era: criar os itens de `criar-lote-N.json`, `-A`, `-C` e `-D` em rascunho, 4 línguas, coleção `6b0837c0a87db1ef502abe95`, só nome e slug. Guardar em `$P/ids.json`: `{"ernst-haeckel":{"id":"24 letras"}, ...}`.
3. **Gerar tudo de novo**, nesta ordem:
   ```
   python3 -B $P/recortes23.py
   python3 -B $P/montar.py ids
   python3 -B $P/montar.py categorias
   python3 -B $P/gerar_mini.py
   python3 -B $P/eventos.py
   python3 -B $P/conferir_fila.py     # tem de dizer "todas as fotos existem" e "sem erro"
   python3 -B $P/instalar.py ver
   python3 -B $P/instalar.py copiar
   ```
   `instalar.py` só copia arquivo novo e para se outro mini-mapa ou outra `cat-N` tiver entrado antes: aí é só repetir `gerar_mini.py` e `montar.py categorias`.
4. **Enviar**, esperar o Worker e gravar as 4 filas: `bash ferramentas/cms/dispara.sh exploradores-23n-1.json fim`, e o mesmo com `23a`, `23c` e `23d`. A gravação tira do rascunho. Data e hora: `lote.json` (28/12, 15h); se mudar, repetir o passo 3.
5. **Webflow:** no rodapé do modelo dos exploradores (`6b0837c0a87db1ef502abea0`), trocar `mini-mapa-v152` por `mini-mapa-v153`.
6. **Guias, mão dupla** (21 guias): "CMS gravar" em modo teste com os 4 `exploradores-23x-lugares-ler.json`, trazer os backups, `python3 -B $P/montar.py lugares`, `instalar.py copiar`, enviar e gravar `exploradores-23nacd-lugares.json`. Nunca gravar os `-ler`. **Usar um arquivo só para os 4 lotes:** Manaus, Marajó, Kangchenjunga e Timanfaya aparecem em mais de um perfil.
7. **Publicar no espelho e olhar.** Primeiro De Long e Finney (passam da linha da data), Hooker, Kellas, Müller e Bretz (mapa de perto, com seletor), Habeler e Roosevelt (vivos: sem a linha "Morte").
8. **Categorias:** trocar os 2 scripts para 1.0.7 (`cat-9`), só com os perfis no ar. A `cat-9` já corrige o cartão de **Amir Mehdi**, com a foto do piolet, a legenda e o texto alternativo que estão no CMS.
9. **Mapa dos exploradores:** `python3 -B $P/mapa_exploradores.py aplicar` e o workflow "Mapa: exploradores".
10. **Linha do tempo e Neste dia**, com os perfis no ar: `python3 -B $P/aplicar-eventos.py mostrar`, depois `aplicar`. São 28 fatos (27 com dia) e 10 links em fatos antigos.
11. **Outros nomes**, para o ligador: `python3 -B $P/variantes.py aplicar`. E as linhas em `ENTRADAS-NO-SITE.md`.
12. **Livros:** as 3 fichas de Serpa Pinto, Capelo e Ivens têm guia próprio em `ferramentas/exploradores-serpa-capelo-ivens-2026-12-28/livros/LEIA.md` e dependem destes ids.

## O que mudou nos textos (`ajustes.py`)
- **Maclay:** Siroya deixa de ser "de Bongu" nas 4 línguas; agora é "um menino de cabelo curto que veio com Kolle, de Bongu".
- **Créditos que diziam "a conferir":** resolvidos com a página de cada arquivo no Commons. Uhle: domínio público no Peru e nos Estados Unidos. Kampa Dzong: a página do livro traz esse nome na legenda; o fotógrafo não é dado. Caton-Thompson: a torre é CC BY-SA 3.0, não 2.5.
- **Textos alternativos** reescritos depois de ver as fotos.
- **Hooker e Chagas:** fotos novas, com legenda e crédito.

## Fotos
Cada perfil tem 3 chaves: principal, segunda e **cartão 3:2** (cartões, categorias e compartilhamento). Lista completa em `fotos-23.txt`. O corpo mostra a foto inteira, só sem margem, moldura ou carimbo.

## Proposta, não aplicada: perfil de Suersaq (Hans Hendrik)
Em `ajustes.py`, `SUERSAQ_PROPOSTA`, nas 4 línguas: "No próprio livro, porém, Hayes escreve que seria injusto suspeitar que ele tivesse abandonado Sonntag." Entra depois da frase "Hayes, que nunca confiou em Suersaq, o culpou por essa morte...". Fonte na LEITURA.md da pasta D.

## Desfazer
- Perfis: itens de volta a rascunho. Guias: gravar a cópia de `backup-webflow/cms-gravar/`.
- Rodapé: v152. Categorias: scripts 1.0.6 (leem a `cat-8`).
- `aplicar-eventos.py desfazer` e `mapa_exploradores.py desfazer`. Nomes: tirar de `v1/links/grupos.json`.
