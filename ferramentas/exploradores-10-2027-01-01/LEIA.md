# Os 10 exploradores de 1/1/2027: montagem
Nada foi enviado, gravado no Webflow nem publicado. Tudo o que se gera fica em `saida/`, com o caminho do repositório; quem copia é `instalar.py`. Os `.py` dos textos não mudam: são relidos a cada comando, e os ajustes ficam em `ajustes.py`.

| Lote | Perfis |
|---|---|
| **A** | Gil Eanes, René Caillié, Ludwig Leichhardt, Maria Graham, Johann Baptist von Spix |
| **B** | Auguste de Saint-Hilaire, Johann Ludwig Burckhardt, Hester Stanhope, Alexine Tinne, Píteas |

Sem letra, valem os 10. Para subir só uma parte, pôr `A` ou `B` no fim de cada comando (`gerar_mini.py`, `categorias.py`, `aplicar-eventos.py` e os outros). Subir os 10 juntos é mais simples: cada lote separado gasta um número de mini-mapa e um de `cat-N`.

## Antes
- **Textos:** lidos de `/home/claude/exploradores-2027`. Em outra máquina: `export WAS_TEXTOS=/pasta`. Depois do passo 4 há uma cópia em `perfis/`, e o script usa essa se as outras não existirem.
- **Só sobe quem tem `OK PARA PUBLICAR`** no `conf-<slug>.md`. Às vezes a conferência troca a foto ou o parágrafo: os scripts avisam onde acertar.
- **Copiar esta pasta** para `ferramentas/` do repositório real, sem a `saida/`, que é refeita lá:
```
cd /home/claude/was-mapa-dados && git pull
cp -r /home/claude/montagem-exp/repo/ferramentas/exploradores-10-2027-01-01 ferramentas/
P=ferramentas/exploradores-10-2027-01-01; rm -rf $P/saida
```

## Passos, em ordem
Na raiz do repositório, com `P` como acima.

**1. Fotos.**
```
python3 -B $P/recortes10.py atualizar        # se a conferência trocou alguma foto
python3 -B $P/recortes10.py lista            # FOTOS-A-PEDIR.txt (18 em 1/1/2027)
```
Somar as linhas ao fim de `ferramentas/fotos-leves/commons-capas-2.txt`, enviar, esperar "Fotos leves" e `git pull`. Já estavam no site: o retrato de Maria Graham e a Hester a cavalo.

**2. Recortes.**
```
python3 -B $P/recortes10.py fazer
python3 -B $P/recortes10.py prova /tmp/prova    # abrir prova-1.png e prova-2.png
```
Olhar cada um. Se precisar, mudar a caixa em `caixas.json` (frações: esquerda, topo, direita, base) e repetir. Quando estiver bom: `python3 -B $P/recortes10.py visto <slug>`. Sem isso o passo 4 recusa. **As caixas de foto que ainda não chegou são palpites.** Cuidados:
- Gil Eanes: o cartão só corta em cima, e o script para se alguém mexer no canto inferior esquerdo. O Bojador fica nele.
- Spix e Leichhardt: não cortar em cima. O script põe uma faixa da cor do papel acima do cabelo.
- Caillié: corte até o peito. A pena e os papéis saíram também do texto alternativo.
- Píteas, Saint-Hilaire e Tinne: conferir onde a cabeça começa.

**3. Criar os itens.** Coleção `6b0837c0a87db1ef502abe95`, em rascunho, nas 4 línguas, só nome e slug: `criar-lote.json`. Guardar em `$P/ids.json`: `{"gil-eanes": {"id": "24 letras"}, ...}`.

**4. Gerar.**
```
python3 -B $P/montar.py ids           # recusa se faltar OK, foto ou recorte visto
python3 -B $P/categorias.py           # cat-12 e os 2 scripts
python3 -B $P/gerar_mini.py           # mini-mapa v155
python3 -B $P/eventos.py
python3 -B $P/conferir.py             # tem de terminar em "sem erro", sem marcador ID:
python3 -B $P/instalar.py ver
python3 -B $P/instalar.py copiar
```
Se um AVISO disser que um número não está mais no perfil, acertar `mapas.py`, `eventos.py` ou `mapa_exploradores.py`. Se outro mini-mapa ou outra `cat-N` tiver entrado antes, `instalar.py` para: repetir `gerar_mini.py` ou `categorias.py` e usar os números e o `integrity` que eles mostrarem.

**5. Enviar** com `ferramentas/envia.sh` a pasta `$P` e os arquivos da lista. Esperar o Worker responder 200 em `mini-mapa-v155.js` e `cat-12/ciencia.json`.

**6. Gravar os perfis:** `bash ferramentas/cms/dispara.sh exploradores-10ab-1.json fim` (40 itens). A gravação tira do rascunho. Data e hora em `lote.json` (1/1/2027, 12h); se mudar, repetir o passo 4.

**7. Trocas no Webflow** (ver a tabela abaixo). Não publicar: só quem cuida da publicação.

**8. Guias de destino, nos dois sentidos** (16 guias):
```
bash ferramentas/cms/dispara.sh exploradores-10ab-lugares-ler.json teste     # NUNCA gravar este arquivo
git pull
python3 -B $P/montar.py lugares && python3 -B $P/instalar.py copiar          # enviar
bash ferramentas/cms/dispara.sh exploradores-10ab-lugares.json fim
```

**9. Com os perfis no ar:**
```
python3 -B $P/mapa_exploradores.py aplicar     # depois, o workflow "Mapa: exploradores"
python3 -B $P/aplicar-eventos.py mostrar
python3 -B $P/aplicar-eventos.py aplicar       # 20 fatos (18 com dia) e 5 links em fatos antigos
python3 -B $P/variantes.py aplicar             # outros nomes, para o ligador
```
Estes três mudam arquivos de endereço fixo que já existem (linha do tempo, Neste dia, `grupos.json`, `nascimentos.json` e fichas), como em todos os lotes: as páginas e os robôs leem esses nomes, e não há versão nova deles. Nenhum `.js` nem `.json` com número de versão é editado.

**10. Registro:** somar `entradas.txt` a `ENTRADAS-NO-SITE.md`.

## O que trocar no Webflow (nunca publicar)
Ler antes o que está lá e guardar cópia. Os `integrity` valem para os textos de 1/1/2027; se `gerar_mini.py` ou `categorias.py` mostrarem outro, vale o deles.

| Onde | Sai | Entra |
|---|---|---|
| Rodapé do modelo dos exploradores, `6b0837c0a87db1ef502abea0` | `v1/mini/mini-mapa-v154.js` | `v1/mini/mini-mapa-v155.js` · `sha384-yNDCp+WZDnjvJf0RIPhd2l5Gv/A3n+BB5iWvsqgZmKYrCtDhkc+gh/DvervrMd5I` |
| `wascatgaleria`, só no índice `6b06eba4a94eb08bc36d10e3` | 1.0.9 (cat-11) | 1.0.10 · `v1/exploradores/catgaleria-1.0.10.js` · `sha384-zP7T4LnmOIYa4fPkVURikTJgCClj4xjDYEa/LDkLPhPSseZJM9K9Gk2h/23kITCl` |
| `wascatexploradores`, nas 11 páginas de categoria | 1.0.8 (cat-10) | 1.0.9 · `v1/exploradores/categorias-exploradores-1.0.9.js` · `sha384-Tlj+J04YX9QIwhaa6NpJVFRDeNLVjFlFV2jz465YFYE9XByTzs42bt20Bb7ArAYh` |

Os ids das 11 páginas estão no passo 6 de `ferramentas/integra-perfis-2026-12-29/APLICAR.md`. Não usar `set_page_scripts`: `register_hosted_script`, `remove_page_script` da velha e `add_page_script` da nova, em `footer`. Ganham gente: Ciência 6, Desertos 5, Oceanos 2, Rios 1, Selvas 1, Sertão 1. As categorias só depois de os perfis estarem no ar. Hoje os dois scripts leem cats diferentes; depois da troca, os dois leem a `cat-12`.

## O que os scripts mudam nos textos
- **Maria Graham:** link para `/mishaps/maria-graham-raised-beach`, nas 4 línguas, no fim do parágrafo sobre Greenough e Darwin. Se o texto mudar e a frase não couber, o script para.
- **Gil Eanes e Píteas:** sem data de nascimento nem de morte. A ficha mostra o texto; os dados para o Google ficam sem a data. Leichhardt, igual, só na morte.
- **Píteas:** o nome do item muda com a língua (Píteas, Pytheas, Piteas, Pythéas).
- **Fotos cortadas:** "Recorte da WAS." na legenda e no crédito.
- **Elizabeth Gould:** a base das categorias ainda tinha a prancha; agora leva o retrato que está na `cat-11`.

## Para decidir ou conferir
- Guias fora da lista, com o motivo, em `lote.json`, "duvida": Gibraltar e Lofoten (Píteas), Banc d’Arguin (Gil Eanes).
- Fatos deixados de fora porque o dia varia entre as fontes: começo de `eventos.py`.
- Mapas, fatos e fichas foram escritos a partir dos perfis e não tiveram leitura de outra pessoa.

## Testado
`python3 -B $P/ensaio.py /pasta/nova` refaz tudo numa cópia, com ids fictícios, fotos de mentira e OK fictício para quem falta (a cópia ocupa uns 4 GB; apagar depois). Em 1/1/2027 foi até o fim: gerar, conferir, instalar, guias, e aplicar duas vezes sem duplicar. O desfazer devolveu os arquivos ao que eram, menos traduções soltas nos dois dicionários de francês, sem efeito.
**Não testado:** a página montada e o mapa interativo na tela (claro, escuro, celular), os recortes das 18 fotos que faltam, e qualquer coisa no Webflow.

## Desfazer
- Rodapé: voltar para `mini-mapa-v154.js`. Scripts: `wascatgaleria` 1.0.9 e `wascatexploradores` 1.0.8. Os arquivos novos podem ficar.
- `aplicar-eventos.py desfazer`, `mapa_exploradores.py desfazer`, `variantes.py desfazer`, e enviar.
- Guias: gravar a cópia do passo 8, de `backup-webflow/cms-gravar/`. Perfis: itens de volta a rascunho.
