# Os 23 exploradores de 1/1/2027: montagem
Nada foi enviado, gravado no Webflow nem publicado. O que se gera fica em `saida/`; quem copia para o lugar é `instalar.py`. Os `.py` dos textos não mudam: são relidos a cada comando, e os ajustes ficam em `ajustes.py`.

| Lote | Textos | Perfis |
|---|---|---|
| **A** | `lote2` | Anésia Pinheiro Machado, Pigafetta, Cherry-Garrard, Diogo Cão, Jacob Wainwright, La Pérouse, Ma Huan, Margaret Mee, Mary Anning, Mina Hubbard |
| **B** | `lote3` | Annie Londonderry, Barbara Hillary, Kawaguchi, Caldas, Beckwourth, Louise Boyd, Piedrabuena, Mamiya, Nasir Khusraw, Maldonado, Selim Aga, Yijing, Zhou Daguan |

Sem letra, valem os 23. Para subir só uma parte, pôr `A` ou `B` no fim de cada comando. Subir juntos é mais simples: cada lote separado gasta um número de mini-mapa, um de `cat-N` e um de cada script. Separados, terminar um (até o passo 7) antes de gerar o outro.

## Antes
- **Textos:** lidos de `/home/claude/exploradores-2027/lote2` e `lote3`. Em outra máquina: `export WAS_TEXTOS=/pasta` (com `lote2` e `lote3` dentro). O passo 3 guarda uma cópia em `perfis/`.
- **Só sobe quem tem `OK PARA PUBLICAR`**, sozinho ou com ressalva (", com ..." ou um parêntese), em `lote2/conf-<slug>.md` ou `lote3/<slug>-conf.md`. A ressalva aparece como AVISO.
- **Ids:** `ids.json` já tem os 23 rascunhos. Não criar de novo.
- **O texto mudou depois da montagem?** `montar.py mudou` mostra as frases. Rever `mapas.py`, `eventos.py` e `mapa_exploradores.py`; depois, `montar.py lidos`. Caldas, Selim Aga, Yijing e Mamiya ainda teriam uma última leitura.
- **Copiar** para o repositório, sem a `saida/`, que é refeita lá:
```
cd /home/claude/was-mapa-dados && git pull
cp -r /home/claude/montagem-exp23/repo/ferramentas/exploradores-23-2027-01-01 ferramentas/
P=ferramentas/exploradores-23-2027-01-01; rm -rf $P/saida
python3 -B $P/montar.py mudou
```

## Passos, em ordem (na raiz do repositório)
**1. Fotos.** `python3 -B $P/recortes23.py atualizar` (se alguma foto trocou) e `python3 -B $P/recortes23.py lista`. O que faltar sai em `FOTOS-A-PEDIR.txt`.

**2. Recortes.**
```
python3 -B $P/recortes23.py fazer
python3 -B $P/recortes23.py prova /tmp/prova      # abrir prova-1.png a prova-5.png
python3 -B $P/recortes23.py visto <slug> [main|sec|card]
```
As 46 fotos chegaram e todos os recortes já foram olhados. Sem "visto", o passo 3 recusa.

**3. Gerar.**
```
python3 -B $P/montar.py ids           # recusa se faltar OK, foto ou recorte visto
python3 -B $P/categorias.py           # cat-13 e os 2 scripts
python3 -B $P/gerar_mini.py           # mini-mapa v156
python3 -B $P/eventos.py
python3 -B $P/conferir.py             # tem de terminar em "sem erro"
python3 -B $P/instalar.py ver
python3 -B $P/instalar.py copiar
```
Se outro mini-mapa ou outra `cat-N` tiver entrado antes, `instalar.py` para: repetir `gerar_mini.py` ou `categorias.py` e usar os números e o `integrity` que eles mostrarem.

**4. Enviar** com `ferramentas/envia.sh` a pasta `$P` e os arquivos da lista. Esperar o Worker responder 200 em `mini-mapa-v156.js` e `cat-13/ciencia.json`.

**5. Gravar os perfis** (92 itens, em 2 filas; a gravação tira do rascunho):
```
bash ferramentas/cms/dispara.sh exploradores-23jan-ab-1.json fim
bash ferramentas/cms/dispara.sh exploradores-23jan-ab-2.json fim
```
Data e hora em `lote.json` (1/1/2027, 18h00 a 18h22); se mudar, repetir o passo 3.

**6. Trocas no Webflow** (tabela abaixo). Só quem cuida da publicação publica.

**7. Guias de destino, nos dois sentidos** (17 guias):
```
bash ferramentas/cms/dispara.sh exploradores-23jan-ab-lugares-ler.json teste     # NUNCA gravar este arquivo
git pull
python3 -B $P/montar.py lugares && python3 -B $P/instalar.py copiar              # enviar
bash ferramentas/cms/dispara.sh exploradores-23jan-ab-lugares.json fim
```

**8. Com os perfis no ar:**
```
python3 -B $P/mapa_exploradores.py aplicar     # depois, o workflow "Mapa: exploradores"
python3 -B $P/aplicar-eventos.py mostrar
python3 -B $P/aplicar-eventos.py aplicar       # 43 fatos (35 com dia) e links em 7 fatos antigos
python3 -B $P/variantes.py aplicar             # outros nomes, para o ligador
```
Estes três mudam arquivos de endereço fixo que já existem, como em todos os lotes. As outras páginas que já falam destas pessoas (ex.: o dia que sumiu, os ovos de pinguim, a bicicleta de Annie, Vanikoro, Botany Bay, Cuvier x Anning, La Condamine) devem ganhar o link pelo ligador, sem mexer no CMS (conferir uma ou duas por amostragem). Os perfis já têm o link de ida.

**9. Registro:** somar `entradas.txt` a `ENTRADAS-NO-SITE.md`.

## O que trocar no Webflow
Ler antes o que está lá e guardar cópia. Se os scripts mostrarem outro `integrity`, vale o deles.

| Onde | Sai | Entra |
|---|---|---|
| Rodapé do modelo dos exploradores, `6b0837c0a87db1ef502abea0` | `v1/mini/mini-mapa-v155.js` | `v1/mini/mini-mapa-v156.js` · `sha384-uFXhpVI0YT3YEqLeyCGL8ljHyuqhH+/UcbBPB0mg+8dRd9Hm+6BbZgn3f/O9Yq/b` |
| `wascatgaleria`, só no índice `6b06eba4a94eb08bc36d10e3` | 1.0.10 (cat-12) | 1.0.11 · `v1/exploradores/catgaleria-1.0.11.js` · `sha384-8iaEAxCddQjxLlAEr5E7itmBCBrUszswQ2DwG8q2j1h1qvBvBws5jZRPhJYBv8rJ` |
| `wascatexploradores`, nas 11 páginas de categoria | 1.0.9 (cat-12) | 1.0.10 · `v1/exploradores/categorias-exploradores-1.0.10.js` · `sha384-yaK+v485rHWVhcWFqRz8GSDPv2MD9IKKwL572G+bVDA+JRmQxdEZ7dHhDXp5j5eQ` |

Os ids das 11 páginas estão no passo 6 de `ferramentas/integra-perfis-2026-12-29/APLICAR.md`. Não usar `set_page_scripts`: `register_hosted_script`, `remove_page_script` da velha e `add_page_script` da nova, em `footer`. Ganham gente: Oceanos 8, Ciência 7, Desertos 5, Montanhas 3, Polos 3, Rios 3, Selvas 2, Aviação 1.

## O que os scripts mudam nos textos
- **Legenda e texto alternativo** de Cherry-Garrard e Mary Anning (o busto tira os companheiros e o cachorro), e só o texto alternativo de Kawaguchi e Ma Huan, e dos cartões de Mina, Annie, Mamiya e Caldas (`DET` e `ALT_CARD`, em `ajustes.py`).
- **Jacob Wainwright:** título de busca em espanhol, que tinha 61 letras.
- **Nasir Khusraw:** o nome do item muda com a língua (Nasir Jusraw, Nasir-i Khusraw).
- **Fotos cortadas:** "Recorte da WAS." na legenda e no crédito.

## Para decidir
- Guias fora da lista, com o motivo: `lote.json`, "duvida". Selim Aga entrou em Sudão, Nigéria e Camarões, e Piedrabuena em Cabo Horn, sem link no corpo do texto (em Cabo Horn, o link está no mapa e no botão).
- Fatos deixados de fora: começo de `eventos.py`. Nomes ambíguos fora do ligador: `ajustes.py`.
- Mapas, fatos e fichas foram escritos a partir dos perfis e não tiveram leitura de outra pessoa.

## Testado
`python3 -B $P/ensaio.py /pasta/nova` refaz tudo numa cópia do repositório, com ids fictícios, e OK e foto fictícios para o que faltar (apagar a pasta depois, uns GB). Em 1/1/2027 foi até o fim com os 23 juntos: gerar, conferir, instalar, guias, aplicar duas vezes sem duplicar, desfazer. Também A e depois B, separados. O desfazer devolve tudo, menos traduções soltas nos dois dicionários de francês, sem efeito.
`ver_mapas.py <pasta>` desenha cada mapa com os rótulos. **Não testado:** a página montada e o mapa interativo na tela (claro, escuro, celular) e qualquer coisa no Webflow.

## Desfazer
- Rodapé: voltar para `mini-mapa-v155.js`. Scripts: `wascatgaleria` 1.0.10 e `wascatexploradores` 1.0.9. Os arquivos novos podem ficar.
- `aplicar-eventos.py desfazer`, `mapa_exploradores.py desfazer`, `variantes.py desfazer`, e enviar.
- Guias: gravar a cópia do passo 7, de `backup-webflow/cms-gravar/`. Perfis: itens de volta a rascunho.
