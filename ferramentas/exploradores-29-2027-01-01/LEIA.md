# Os 29 exploradores de 1/1/2027 (15h): montagem
Nada foi enviado, gravado no Webflow nem publicado. Mesma receita de `ferramentas/exploradores-26-2027-01-01/`. O que se gera fica em `saida/`; quem copia para o lugar é `instalar.py`. Os `.py` dos textos não mudam: são relidos a cada comando, e os ajustes ficam em `ajustes.py`.

| Lote | Textos | Perfis |
|---|---|---|
| **A** (19) | `lote7` e `lote8` | Babu Chiri, Darcy Ribeiro, Egéria, Hanão, Inge Lehmann, Jean Batten, Powell, Klenova, Poon Lim, Vital Brazil, Berta Ribeiro, Cecilia Payne, Erik o Vermelho, Stradelli, Graziela Barroso, Champollion, Jeannette Piccard, Kishen Singh, Saman Kunan |
| **B** (9) | `lote9` | Al-Masudi, Ann Davison, António de Andrade, Bento de Góis, Janaki Ammal, Katherine Johnson, Lotfia El Nadi, Mabel FitzGerald, Sheck Exley |
| **C** (1) | `lote9` | **Patyegarang**: texto conferido, mas a conferência pede contato com a comunidade dharug antes. Não tem o OK |

**Sem letra, valem A e B: 28 perfis.** O C só entra pedido pela letra (`montar.py ids C` e os outros com `C`), e só quando o `conf-patyegarang.md` disser OK PARA PUBLICAR. Para subir só uma parte, pôr `A` no fim de cada comando e, depois de terminar, `B`. Cada lote separado gasta um número de mini-mapa, de `cat-N` e de cada script.

## Antes
- **Textos:** `/home/claude/exploradores-2027/lote7`, `lote8` e `lote9`. Em outra máquina: `export WAS_TEXTOS=/pasta`. O `montar.py ids` guarda uma cópia em `perfis/`.
- **Só sobe quem tem `OK PARA PUBLICAR`** em `conf-<slug>.md`. Os 28 têm; o de Jeannette Piccard, com ressalva.
- **Criar os rascunhos** com `criar-lote.json` (29, nome e slug; o de Patyegarang pode ficar em rascunho) e escrever `ids.json` nesta pasta: `{"babu-chiri-sherpa": {"id": "24 letras e números"}, ...}`.
- **O texto mudou?** `montar.py mudou` mostra as frases. Rever `mapas.py`, `eventos.py` e `mapa_exploradores.py`; depois, `montar.py lidos`.
- **Copiar** para o repositório, sem a `saida/`:
```
cp -r /home/claude/montagem-exp29/repo/ferramentas/exploradores-29-2027-01-01 ferramentas/
P=ferramentas/exploradores-29-2027-01-01; rm -rf $P/saida
python3 -B $P/montar.py mudou
```

## Fotos
Todas já estão em `v1/leves-h`, e todos os recortes foram olhados. Falta pedir só o que está em `RECORTES-EM-ALTA.txt`: 5 bustos pequenos demais na versão de 1600, para cortar do original (`nome | x0,y0,x1,y1 em frações | chave`), em `v1/leves-h/<chave>-1600.webp` e `-800.webp`. Quando chegam, são usados sozinhos, e o "visto" é pedido de novo. **Se não chegarem, vale o corte da versão de 1600**, menor (Bento de Góis fica com só 426 px).

## Passos, em ordem (na raiz do repositório)
**1. Recortes.**
```
python3 -B $P/recortes29.py lista
python3 -B $P/recortes29.py fazer
python3 -B $P/recortes29.py prova /tmp/prova      # olhar só o que for novo
python3 -B $P/recortes29.py visto <slug> [main|sec|card]
```
**2. Gerar.**
```
python3 -B $P/montar.py ids           # recusa se faltar OK, id, foto ou recorte visto
python3 -B $P/categorias.py           # cat-15 e os 2 scripts
python3 -B $P/mapas_json.py           # mapas-29.json: {slug: config}, os 29
python3 -B $P/eventos.py
```
**2b. Mini-mapa (passo isolado).** Escolher um:
- *Arquivo único, como hoje:* `python3 -B $P/gerar_mini.py` (sai o v158, lido de `mapas-29.json`).
- *Um arquivo por página:* não rodar `gerar_mini.py`. Cada chave de `mapas-29.json` é a config da página, igual à da tabela `CFG`. **O de Patyegarang também está lá: não publicar antes da hora.** Se o v158 já tiver sido gerado aqui: `gerar_mini.py tirar`.

Nada mais depende deste passo.
```
python3 -B $P/conferir.py             # tem de terminar em "sem erro"
python3 -B $P/instalar.py ver
python3 -B $P/instalar.py copiar
```
Se outro mini-mapa ou outra `cat-N` tiver entrado antes, `instalar.py` para: repetir `gerar_mini.py` ou `categorias.py` e usar os números e o `integrity` que eles mostrarem.

**3. Enviar** com `ferramentas/envia.sh` a pasta `$P` e os arquivos da lista. Esperar o Worker responder 200 em `cat-15/ciencia.json` e, se for o caso, em `mini-mapa-v158.js`.

**4. Gravar os perfis** (112 itens, em 3 filas; a gravação tira do rascunho):
```
bash ferramentas/cms/dispara.sh exploradores-29jan-ab-1.json fim     # e -2, -3
```
Só o A: `exploradores-29jan-a-1.json` e `-2`. Data e hora em `lote.json` (1/1/2027, 15h00 a 15h27); se mudar, repetir o passo 2.

**5. Trocas no Webflow** (tabela abaixo). Só quem cuida da publicação publica.

**6. Guias de destino, nos dois sentidos** (11 guias):
```
bash ferramentas/cms/dispara.sh exploradores-29jan-ab-lugares-ler.json teste     # NUNCA gravar este arquivo
python3 -B $P/montar.py lugares && python3 -B $P/instalar.py copiar              # depois de trazer o backup; enviar
bash ferramentas/cms/dispara.sh exploradores-29jan-ab-lugares.json fim
```
**7. Edith Ronne e Lois Jones, uma com link para a outra** (já estão no ar; 8 itens, só o campo `corpo`):
```
python3 -B $P/pares.py mostrar                                                  # as 8 frases, antes e depois
python3 -B $P/pares.py ler && python3 -B $P/instalar.py copiar                  # enviar
bash ferramentas/cms/dispara.sh exploradores-29jan-pares-ler.json teste          # NUNCA gravar este arquivo
python3 -B $P/pares.py gravar && python3 -B $P/instalar.py copiar               # depois de trazer o backup; enviar
bash ferramentas/cms/dispara.sh exploradores-29jan-pares.json fim
```
Em português: *"Uma equipe feminina dos Estados Unidos, a de **Lois Jones**, só desembarcou para trabalhar em 1969."* (Ronne) e *"Em 1947, **Edith Ronne** tinha passado o inverno na Antártica. Cinco anos depois de Jones, duas mulheres…"* (Jones). Não depende dos 29: pode ir a qualquer hora.

**8. Com os perfis no ar:**
```
python3 -B $P/mapa_exploradores.py aplicar     # depois, o workflow "Mapa: exploradores"
python3 -B $P/aplicar-eventos.py mostrar
python3 -B $P/aplicar-eventos.py aplicar       # 53 fatos, todos com dia, e 7 links em fatos antigos
python3 -B $P/variantes.py aplicar             # outros nomes, para o ligador
```
**9. Registro:** somar `entradas.txt` a `ENTRADAS-NO-SITE.md` (a linha de Patyegarang, só quando sair).

## O que trocar no Webflow
Ler antes o que está lá e guardar cópia. Os `integrity` valem para A e B juntos, com os textos de agora. **Se um texto, recorte ou letra mudar, vale o que os scripts mostrarem.**

| Onde | Sai | Entra |
|---|---|---|
| Rodapé do modelo dos exploradores, `6b0837c0a87db1ef502abea0` (só no arquivo único) | `v1/mini/mini-mapa-v157.js` | `v1/mini/mini-mapa-v158.js` · `sha384-lsykMahCc2riTp9e+81hbGcJlWRHCzbsEFKgmGgrbtzU0uUH7Rn06YXnKzWc6GXt` |
| `wascatgaleria`, só no índice `6b06eba4a94eb08bc36d10e3` | 1.0.12 (cat-14) | 1.0.13 · `v1/exploradores/catgaleria-1.0.13.js` · `sha384-cJnOmsJKLcCkBxXPhftdyphHfQEWl8O458lG3tIWZOALN/EYYq6kdXqNdWagKHaI` |
| `wascatexploradores`, nas 11 páginas de categoria | 1.0.11 (cat-14) | 1.0.12 · `v1/exploradores/categorias-exploradores-1.0.12.js` · `sha384-LanPM4zn2FTrYchB26M1c4GZ4iydRGgq7xTXsEsRpisprS+wZF5rSB83oaHiOJTK` |

Os ids das 11 páginas estão no passo 6 de `ferramentas/integra-perfis-2026-12-29/APLICAR.md`. Não usar `set_page_scripts`: `register_hosted_script`, `remove_page_script` da velha e `add_page_script` da nova, em `footer`. Ganham gente: Ciência 9, Desertos 5, Montanhas 5, Oceanos 5, Aviação 3, Sertão 3, Cavernas 2, Espaço 2, Rios 2, Selvas 2, Polos 1.

## O que os scripts mudam nos textos
- **Jeannette Piccard:** fica só com a foto de 1934. A segunda (livro sueco de 1946) é domínio público na Suécia, e o Commons avisa que falta a etiqueta dos Estados Unidos.
- **Bento de Góis e António de Andrade:** uma frase a mais no legado de cada um, com o link para o outro (`PARES`, em `ajustes.py`). Não se repete se o texto ganhar o link.
- **Datas para o Google:** saem "c. 896", "956" e "c. 1775" (a ficha mostra o texto). Vazias também em Egéria, Hanão, Erik e no nascimento de Kishen Singh: o gerador aceita.
- **Nome do item por língua:** Egéria, Hanão e Erik.
- **Texto alternativo** de Darcy Ribeiro, Cecilia Payne, Al-Masudi, Bento de Góis e Janaki Ammal, e dos cartões de Darcy, Poon Lim, Vital Brazil e Cecilia Payne. Legenda própria nos cartões de Poon Lim e Vital Brazil.
- **Busca:** título em espanhol de Stradelli (tinha 61 letras). **Fotos cortadas:** "Recorte da WAS." na legenda e no crédito.

## Para decidir
- **Patyegarang:** esperar a comunidade ou publicar sem a citação de Richard Green (ver o conf). A segunda foto dela tem origem fraca.
- **Kishen Singh:** há um retrato de 1912, de só 433 px. Ficou a paisagem.
- **Poon Lim e Vital Brazil:** o corpo abre com a cena inteira; o cartão de Poon Lim é o busto, o de Vital Brazil mostra também Roosevelt (o busto teria 632 px e metade de outro rosto).
- **Guias fora da lista**, com o motivo: `lote.json`, "duvida". Os principais: Camarões (não se sabe se Hanão chegou lá), Zanzibar (Al-Masudi foi a Pemba, talvez) e Taj Mahal (Andrade chefiou a missão de Agra, antes do monumento).
- **Fatos deixados de fora:** começo de `eventos.py`. As mortes de Babu Chiri e de Saman Kunan, por respeito; a de Janaki Ammal, porque já há outro fato em 7/2/1984. Nomes ambíguos fora do ligador: `ajustes.py`.
- **Cecilia Payne e Stradelli:** os arquivos dos textos foram mexidos minutos depois do OK. O script só avisa.
- Mapas, fatos e fichas foram escritos a partir dos perfis e não tiveram leitura de outra pessoa.

## Testado
`python3 -B $P/ensaio.py /pasta/nova` refaz tudo numa cópia, com ids fictícios e OK fictício para quem não tem (leva uns 2 minutos; apagar a pasta depois). Em 1/1/2027 foi até o fim: A e B juntos, com e sem o mini-mapa único; só o A, sem os textos do lote9; depois o B, com o mesmo resultado; depois o C; aplicar duas vezes sem duplicar; a troca dos pares; a chegada de um recorte em alta; desfazer. O desfazer devolve tudo, menos traduções soltas nos dois dicionários de francês e uma lista de links vazia num fato antigo (Xingu, `r45`), sem efeito.
`ver_mapas.py <pasta>` desenha cada mapa com os rótulos: os 29 foram olhados. **Não testado:** a página montada e o mapa interativo na tela (claro, escuro, celular) e qualquer coisa no Webflow.

## Desfazer
- Rodapé: voltar para `mini-mapa-v157.js`. Scripts: `wascatgaleria` 1.0.12 e `wascatexploradores` 1.0.11. Os arquivos novos podem ficar.
- `aplicar-eventos.py desfazer`, `mapa_exploradores.py desfazer`, `variantes.py desfazer`, e enviar.
- Guias e pares: gravar as cópias dos passos 6 e 7, de `backup-webflow/cms-gravar/`. Perfis: itens de volta a rascunho.
