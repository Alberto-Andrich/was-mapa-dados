# Os 26 exploradores de 1/1/2027: montagem
Nada foi enviado, gravado no Webflow nem publicado. Mesma receita de `ferramentas/exploradores-23-2027-01-01/`. O que se gera fica em `saida/`; quem copia para o lugar é `instalar.py`. Os `.py` dos textos não mudam: são relidos a cada comando, e os ajustes ficam em `ajustes.py`.

| Lote | Textos | Perfis |
|---|---|---|
| **A** (16) | `lote4` e `lote5` | Lucy Walker, Alexander Mackenzie, Stefansson, Raymonde de Laroche, Dian Fossey, Phanthog, Bertha Lutz, Florence Baker, Gudrid, Harkhuf, Ipiirvik, Jean de Léry, Johanna Döbereiner, John Ross, Flinders, Nawang Gombu |
| **B** (10) | `lote6` | Alain Bombard, Amy Johnson, Raposo Tavares, Edith Ronne, Lacerda e Almeida, Ibn al-Haytham, Lois Jones, Valcárcel, Rachel Carson, Wu Lien-teh |

Orundellico ficou de fora. Sem letra, valem os 26. Para subir só uma parte, pôr `A` no fim de cada comando (nada do lote6 é lido) e, depois de terminar o A, `B`. Juntos é mais simples: cada lote separado gasta um número de mini-mapa, de `cat-N` e de cada script.

## Antes
- **Textos:** `/home/claude/exploradores-2027/lote4`, `lote5` e `lote6`. Em outra máquina: `export WAS_TEXTOS=/pasta`. O `montar.py ids` guarda uma cópia em `perfis/`.
- **Só sobe quem tem `OK PARA PUBLICAR`** em `conf-<slug>.md`. Os 26 têm; Lucy Walker e Dian Fossey, com ressalva.
- **Criar os 26 rascunhos** com `criar-lote.json` (nome e slug) e escrever `ids.json` nesta pasta: `{"lucy-walker": {"id": "24 letras e números"}, ...}`.
- **O texto mudou?** `montar.py mudou` mostra as frases. Rever `mapas.py`, `eventos.py` e `mapa_exploradores.py`; depois, `montar.py lidos`.
- **Copiar** para o repositório, sem a `saida/`:
```
cp -r /home/claude/montagem-exp26/repo/ferramentas/exploradores-26-2027-01-01 ferramentas/
P=ferramentas/exploradores-26-2027-01-01; rm -rf $P/saida
python3 -B $P/montar.py mudou
```

## Fotos: o que pedir
- `FOTOS-A-PEDIR.txt`: nomes do Commons que ainda não estão em `v1/leves-h` (refeito por `recortes26.py lista`).
- `RECORTES-EM-ALTA.txt`: 8 bustos pequenos demais na versão de 1600, para cortar do original: `nome | x0,y0,x1,y1 em frações | chave`. Entram em `v1/leves-h/<chave>-1600.webp` e `-800.webp`. Quando chegam, são usados sozinhos, e o "visto" é pedido de novo. Se não chegarem, vale o corte da versão de 1600.
- **Lois Jones, segunda foto:** não está no Commons. Pôr https://southpolestation.com/trivia/igy2/welch/welch30.jpg em `v1/leves-h` com a chave `mulheres-polo-sul-1969-usnavy` (`-1600.webp` e `-800.webp`). Sem ela, o lote B não grava.
- **Lucy Walker, troca recomendada:** o retrato de 1871 do Alpine Journal (página 3 do PDF em `ajustes.py`, TROCA), sem o fio preto da borda, com a chave `lucy-walker-retrato-1871`. Se chegar, legenda, texto alternativo, crédito e cartão trocam sozinhos. Sem ela, fica a gravura de Zermatt.

## Passos, em ordem (na raiz do repositório)
**1. Recortes.**
```
python3 -B $P/recortes26.py lista
python3 -B $P/recortes26.py fazer
python3 -B $P/recortes26.py prova /tmp/prova      # abrir prova-1.png a prova-6.png
python3 -B $P/recortes26.py visto <slug> [main|sec|card]
```
Sem "visto", o passo 2 recusa. Conferir em todas: cabeça inteira e respiro em cima. **Jean de Léry, segunda foto:** o corte é obrigatório; abaixo dele há nudez.

**2. Gerar.**
```
python3 -B $P/montar.py ids           # recusa se faltar OK, foto ou recorte visto
python3 -B $P/categorias.py           # cat-14 e os 2 scripts
python3 -B $P/gerar_mini.py           # mini-mapa v157
python3 -B $P/eventos.py
python3 -B $P/conferir.py             # tem de terminar em "sem erro"
python3 -B $P/instalar.py ver
python3 -B $P/instalar.py copiar
```
Se outro mini-mapa ou outra `cat-N` tiver entrado antes, `instalar.py` para: repetir `gerar_mini.py` ou `categorias.py` e usar os números e o `integrity` que eles mostrarem.

**3. Enviar** com `ferramentas/envia.sh` a pasta `$P` e os arquivos da lista. Esperar o Worker responder 200 em `mini-mapa-v157.js` e `cat-14/ciencia.json`.

**4. Gravar os perfis** (104 itens, em 3 filas; a gravação tira do rascunho):
```
bash ferramentas/cms/dispara.sh exploradores-26jan-ab-1.json fim     # e -2, -3
```
Só o A: `exploradores-26jan-a-1.json` e `-2`. Data e hora em `lote.json` (1/1/2027, 14h00 a 14h25); se mudar, repetir o passo 2.

**5. Trocas no Webflow** (tabela abaixo). Só quem cuida da publicação publica.

**6. Guias de destino, nos dois sentidos** (13 guias):
```
bash ferramentas/cms/dispara.sh exploradores-26jan-ab-lugares-ler.json teste     # NUNCA gravar este arquivo
python3 -B $P/montar.py lugares && python3 -B $P/instalar.py copiar              # depois de trazer o backup; enviar
bash ferramentas/cms/dispara.sh exploradores-26jan-ab-lugares.json fim
```

**7. Com os perfis no ar:**
```
python3 -B $P/mapa_exploradores.py aplicar     # depois, o workflow "Mapa: exploradores"
python3 -B $P/aplicar-eventos.py mostrar
python3 -B $P/aplicar-eventos.py aplicar       # 50 fatos (44 com dia) e links em 10 fatos antigos
python3 -B $P/variantes.py aplicar             # outros nomes, para o ligador
```
**8. Registro:** somar `entradas.txt` a `ENTRADAS-NO-SITE.md`.

## O que trocar no Webflow
Ler antes o que está lá e guardar cópia. Os `integrity` valem para os 26 juntos. Só com o A, ou se os scripts mostrarem outro, vale o deles.

| Onde | Sai | Entra |
|---|---|---|
| Rodapé do modelo dos exploradores, `6b0837c0a87db1ef502abea0` | `v1/mini/mini-mapa-v156.js` | `v1/mini/mini-mapa-v157.js` · `sha384-jwoP9+IE6YmphaF7Ai+USBw+b6LToGnrEFSWd1/QbdbmIYdEPwgFY1r4pdmkNxEJ` |
| `wascatgaleria`, só no índice `6b06eba4a94eb08bc36d10e3` | 1.0.11 (cat-13) | 1.0.12 · `v1/exploradores/catgaleria-1.0.12.js` · `sha384-sguw9nMq52kfvbfwcbCF9fQeNlHQnkjZR2HgCIGCKgvE4Qn4OqXmg0QlSOpJvpvn` |
| `wascatexploradores`, nas 11 páginas de categoria | 1.0.10 (cat-13) | 1.0.11 · `v1/exploradores/categorias-exploradores-1.0.11.js` · `sha384-VudKRyPpsC1c6QyUIqEyayb8AMWfXA/A9l70VrERF9Mqovs7d4AbtOZ+487X3sdv` |

Os ids das 11 páginas estão no passo 6 de `ferramentas/integra-perfis-2026-12-29/APLICAR.md`. Não usar `set_page_scripts`: `register_hosted_script`, `remove_page_script` da velha e `add_page_script` da nova, em `footer`. Ganham gente: Polos 5, Ciência 4, Oceanos 4, Rios 4, Montanhas 3, Aviação 2, Sertão 2, Desertos 1, Selvas 1.

## O que os scripts mudam nos textos
- **Dian Fossey:** abre com a foto da cabana de Karisoke, sem segunda foto. A do jornal de 1968 saiu (domínio público só nos Estados Unidos). A legenda ganhou uma frase sobre a falta de retrato.
- **Ibn al-Haytham:** a principal é refeita da folha de rosto inteira (`Selenographia 1647 (122459248).jpg`), e o crédito leva a ela.
- **Lacerda e Almeida:** 22/8/1753 é batismo; os dados para o Google levam só o ano.
- **Texto alternativo** de Mackenzie, Stefansson, Harkhuf, Léry e Bombard, e do cartão de Lucy Walker (o corte tira coisas que eles descreviam).
- **Busca:** título em francês de Bertha Lutz (61 letras) e descrição em inglês de Stefansson (161).
- **Harkhuf:** em francês, o item se chama Herkhouf, como no texto. **Fotos cortadas:** "Recorte da WAS." na legenda e no crédito.
- **Datas vazias** (Harkhuf, Gudrid, Ibn al-Haytham; nascimento de Lucy Walker e Raposo Tavares): o gerador aceita; a ficha mostra o texto, e os dados para o Google saem sem a data.

## Para decidir
- Guias fora da lista, com o motivo: `lote.json`, "duvida". Os principais: ilha Wrangel (Stefansson não foi), L'Anse aux Meadows (não se sabe se Gudrid esteve ali) e Missões (Raposo Tavares atacou guaranis das missões).
- Fatos deixados de fora: começo de `eventos.py`. A morte de Dian Fossey ficou fora por respeito. Nomes ambíguos fora do ligador: `ajustes.py`.
- Mapas, fatos e fichas foram escritos a partir dos perfis e não tiveram leitura de outra pessoa.

## Testado
`python3 -B $P/ensaio.py /pasta/nova` refaz tudo numa cópia, com ids fictícios e foto de mentira para o que faltar (apagar a pasta depois). Em 1/1/2027 foi até o fim: os 26 juntos; só o A, sem os textos do lote6; depois o B, com o mesmo resultado dos dois juntos; aplicar duas vezes sem duplicar; desfazer. O desfazer devolve tudo, menos traduções soltas nos dois dicionários de francês, sem efeito.
`ver_mapas.py <pasta>` desenha cada mapa com os rótulos. **Não testado:** a página montada e o mapa interativo na tela (claro, escuro, celular) e qualquer coisa no Webflow.

## Desfazer
- Rodapé: voltar para `mini-mapa-v156.js`. Scripts: `wascatgaleria` 1.0.11 e `wascatexploradores` 1.0.10. Os arquivos novos podem ficar.
- `aplicar-eventos.py desfazer`, `mapa_exploradores.py desfazer`, `variantes.py desfazer`, e enviar.
- Guias: gravar a cópia do passo 6, de `backup-webflow/cms-gravar/`. Perfis: itens de volta a rascunho.
