# Integração dos 22 perfis de 29/12/2026: ordem exata
Nada foi enviado, gravado nem publicado. Tudo está em `saida/`, com o caminho do repositório. Na raiz, com `P=ferramentas/integra-perfis-2026-12-29`.

**Quem:** 10 das reportagens (lote P), Kimeu e Mary Leakey (L), 10 artistas (H). Nos comandos, sem letra valem os 22; para uma parte, `PH`, `L` etc.
**Kimeu e Mary Leakey: PODE.** As 3 fotos foram vistas; autor e licença batem com o Commons. Só falta gravar (passo 2).

## 0. Antes
```
git pull
python3 -B $P/conferir.py        # "sem erro"
python3 -B $P/instalar.py ver    # 21 arquivos
```
Se disser que entrou outro mini-mapa ou outra `cat-N`: rodar `gerar_mini.py` ou `categorias.py`, e trocar os números e os `integrity` deste guia pelos que eles mostrarem.

## 1. Copiar e enviar
```
python3 -B $P/instalar.py copiar
```
Enviar com `ferramentas/envia.sh` a pasta `$P`, a pasta `ferramentas/pessoas-das-reportagens-2026-12-29` e os 21 arquivos da lista. Esperar o Worker responder 200 em `mini-mapa-v154.js`, `cat-10/ciencia.json` e `lago-turkana-ilha-south-cartao-1600.webp`.

## 2. Perfis que faltam no CMS
```
bash ferramentas/cms/dispara.sh exploradores-pessoas-2.json fim
bash ferramentas/cms/dispara.sh integra-22-perfis-lugares.json fim
```
A primeira grava Kimeu e Mary Leakey (8 itens; tira do rascunho). A segunda põe Grand Canyon e Banff no perfil de Walcott, que foi gravado sem eles (4 itens, só esse campo).

## 3. Rodapé do modelo dos exploradores (Webflow)
Página `6b0837c0a87db1ef502abea0`, footer. Guardar cópia e trocar só esta linha:

Sai:
```
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/mini-mapa-v153.js" defer onerror="window.wasSemMapa&&wasSemMapa()"></script>
```
Entra:
```
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/mini-mapa-v154.js" defer onerror="window.wasSemMapa&&wasSemMapa()"></script>
```
A linha que sai vem da cópia de 28/12, 12h, que tinha a v152. Conferir que hoje está a v153. Se a linha tiver `integrity`: `sha384-wDyJRRwr5yDAqGgY6lqgZ3r9HQIFBs+P0EeHZaL1FfpFIXsrudQDtaLRwe7bNklI`.

## 4. Guias de destino, nos dois sentidos (21 guias)
```
bash ferramentas/cms/dispara.sh integra-22-lugares-ler.json teste     # NUNCA gravar este arquivo
git pull                                                              # traz a cópia de backup-webflow/cms-gravar
python3 -B $P/lugares.py somar
cp $P/saida/ferramentas/cms/fila/integra-22-lugares.json ferramentas/cms/fila/     # enviar
bash ferramentas/cms/dispara.sh integra-22-lugares.json fim
```

## 5. Publicar no espelho e olhar
Por amostra, claro e escuro, celular e computador: Sullivan (viva, sem a linha "Morte"), Janssen (mapa com seletor), Lambton (linhas), Kimeu, e um artista em francês.

## 6. Categorias (com os 22 no ar: a `cat-10` já mostra todos)
Não usar `set_page_scripts`. `register_hosted_script` 1.0.8, `remove_page_script` da 1.0.7, `add_page_script` da 1.0.8, em `footer`. Ler antes o que está em cada página.

| Sai | Entra | Endereço novo | integrity |
|---|---|---|---|
| `wascatexploradores` 1.0.7 | 1.0.8 | `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/categorias-exploradores-1.0.8.js` | `sha384-rstdlGqACFZxu2oZRJ4Sb5V7Mw70ack7yLa9dixeRtUQq2uR4al0qUT/03S5UkZU` |
| `wascatgaleria` 1.0.7 | 1.0.8 | `https://was-mapa-dados.albertoandrich.workers.dev/v1/exploradores/catgaleria-1.0.8.js` | `sha384-XQu+DnQBDwZtediC0zVbSP8ztoj/wWmVt/BWa0h+ICMNwTQBVElaOKwBp2VgLWED` |

`wascatgaleria`: só `6b06eba4a94eb08bc36d10e3` (índice). `wascatexploradores`, nas 11:

| Página | Id | Entram |
|---|---|---|
| Polos | `6b06f69beba49f251069b7e9` | 1 |
| Oceanos e navegação | `6b06f69c0419854805cc699c` | 1 |
| Aviação | `6b06f69d37effe81a4904646` | 0 |
| Montanhas | `6b06f69fdfd29715e058f7eb` | 3 |
| Sertão e povos indígenas | `6b06f69f19afdea11e46b37d` | 3 |
| Ciência | `6b06f69f90b17d0290b56ca3` | 10 |
| Desertos e grandes travessias | `6b0787455aa453847bd44a5d` | 2 |
| Selvas e florestas tropicais | `6b081ca5bab11ca76b8dbcc4` | 0 |
| Rios e grandes descidas | `6b0823c962cf93e2a3744302` | 0 |
| Cavernas e mundo subterrâneo | `6b082dde062c95cfb2c69ff7` | 0 |
| Espaço e estratosfera | `6b0834a0bab11ca76b92a2d9` | 1 |

Se Kimeu e Mary Leakey não subirem agora: antes do passo 1, `python3 -B $P/categorias.py PH` (os `integrity` mudam; `conferir.py` vai avisar que faltam os dois).

## 7. Heróis Invisíveis
```
python3 -B $P/herois.py aplicar      # 32 -> 42, grupo novo "Artistas e desenhistas das viagens"
```
Enviar `v1/herois/herois.json`. Não há troca no Webflow: a página lê esse endereço fixo, com `?v=3`. Se a lista velha continuar, é cache.

## 8. Mapa dos exploradores
```
python3 -B $P/mapa_exploradores.py aplicar
```
Enviar `ferramentas/mapa-exploradores/nascimentos.json` e `fichas/` e rodar o workflow "Mapa: exploradores". Govindoo, Freire e Hopkins ficam sem ponto: a cidade natal não é conhecida.

## 9. Linha do tempo e Neste dia
```
python3 -B $P/aplicar-eventos.py mostrar
python3 -B $P/aplicar-eventos.py aplicar     # 32 fatos com dia, 5 links em fatos antigos
```
Enviar `v1/linha-do-tempo`, `v1/neste-dia` e `v1/globo-tempo/lugares-fatos.json`. Os fatos deixados de fora, e por quê, estão no começo de `eventos.py`.

## 10. Nomes para o ligador
```
python3 -B $P/variantes.py aplicar
```
Enviar `v1/links/grupos.json`.

## 11. Cartões das reportagens
1. Rodar o workflow "Índice da busca" (ou esperar: ele roda a cada 3 horas) e `git pull`. Sem isso o `ligar.py` diz "sem página".
2. **Antes de montar**, corrigir o ano do Staurikosaurus em `TEXTO-{PT,EN,ES,FR}.md` de `origem-da-vida-2026-12-28`, linhas 122 e 164: "1936" vira "1936 ou 1937" (or, o, ou). O texto está em `../pessoas-das-reportagens-2026-12-29/CORRECOES.md`.
3. ```
   python3 -B ferramentas/reportagens/regra-de-ouro/ligar.py           # mostra
   python3 -B ferramentas/reportagens/regra-de-ouro/ligar.py --liga    # as 5 passam de 1.1.0 para 1.1.1
   ```
4. Copiar só os arquivos `*1.1.1*` de cada `publicar/` para a pasta de `v1/reportagens/` da tabela, e enviar.
5. `worker/corpos.js`, linha 4: em cada uma, `corpo-1.1.0-` vira `corpo-1.1.1-`.
6. Webflow, em cada página: `1.1.0` vira `1.1.1` no css e na imagem `og-` (head) e no js (footer).

| Página | Pasta em `v1/reportagens/` | Quem ganha link |
|---|---|---|
| `/world/from-the-first-elements-to-the-stars` | `primeiros-elementos` | Janssen, Morize |
| `/world/the-origin-of-life` | `origem-da-vida` | Walcott, Clack, Price, Mary Leakey, Kimeu |
| `/world/the-great-extinctions` | `grandes-extincoes` | Brown |
| `/world/languages-in-contact` | `linguas-em-contato` | Yeda |
| `/world/physics-and-mathematics-of-travel` | `fisica-da-viagem` | Lambton, Sullivan |

O id destas 5 páginas não está no repositório: pegar na lista de páginas do Webflow.
**Everest sem oxigênio** (Ang Rita): a pasta só tem pauta e pesquisa. O link entra quando a reportagem for montada.

## 12. Registro
Somar as linhas de `entradas.txt` a `ENTRADAS-NO-SITE.md`.

## Para decidir
- **Mapa dos 10 artistas:** os mapas estão na v154, mas não aparecem. O molde de Heróis Invisíveis não tem figura de mapa no corpo. Para aparecerem, é preciso somar a figura aos 40 corpos.
- **Retrato de Mary Leakey na reportagem "A origem da vida":** o cartão usa a foto do Smithsonian que o `FOTOS.md` dos perfis recusou por não ter licença livre. Sugiro trocar pelas iniciais, tirando `f`, `r` e `c` da linha dela em `regra-de-ouro/gente.py` e pondo `i='ML'`, antes do passo 11.
- **Morize e a Chapada dos Veadeiros; Yeda e Ouro Preto:** fora da lista dos guias. O perfil não diz que eles foram lá. O perfil de Yeda já grava Ouro Preto no campo de lugares.
- **Sullivan, 7 de junho de 2020:** é o dia no local do mergulho; nos Estados Unidos ainda era dia 6. O perfil conta isso, o fato não.

## Desfazer
- Rodapé: v153. Scripts de categoria: 1.0.7 (leem a `cat-9`). Os arquivos novos podem ficar.
- `herois.py desfazer`, `mapa_exploradores.py desfazer`, `aplicar-eventos.py desfazer`, `variantes.py desfazer`, e enviar.
- Guias: gravar a cópia do passo 4, de `backup-webflow/cms-gravar/`. Perfis: itens de volta a rascunho.
- Reportagens: `1.1.0` de volta no `worker/corpos.js`, no head e no footer.

## Conferido
- `conferir.py`: sem erro. Mini-mapa: tirando os 22 mapas e o cabeçalho, é a v153 letra por letra. Categorias: ninguém sumiu nem mudou.
- Ensaio numa cópia: instalar, aplicar e desfazer. Repetir os eventos não duplica. O desfazer devolve tudo ao que era, menos traduções soltas nos dois dicionários de francês, sem efeito.
- Reportagens, na mesma cópia, com os perfis postos no índice à mão: as 5 montaram, "OK" nas 4 línguas.
- Os 22 mapas foram desenhados com `ver_mapas.py` e olhados.

## Não conferido
- As páginas e o mapa interativo na tela. O endereço do Worker não abre daqui.
- Mapas, fatos e fichas não tiveram leitura de outra pessoa. As coordenadas dos artistas são minhas, aproximadas.
