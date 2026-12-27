# Sobreviventes, lote 2: 6 histórias novas (27/12/2026)
**Nada foi gravado no Webflow, publicado nem enviado ao GitHub.** A série passa de 9 para 15 histórias (28 cartões na entrada, com as 13 de /mishaps). Escritas e conferidas pela Conta 2 C (`ferramentas/conta2-c/sobreviventes/`, intocada).

| Ordem | História | Endereço | Foto de abertura |
|---|---|---|---|
| 1 | Violet Jessop | /survivors/violet-jessop | Britannic, horizontal, inteira |
| 2 | A deriva do Polaris | /survivors/polaris-ice-floe-drift | Grupo de 1873, com as crianças (o Alberto autorizou), inteira |
| 3 | Os náufragos do Wager | /survivors/hms-wager | Golfo de Penas, NASA, inteira |
| 4 | O Grafton e o Invercauld | /survivors/grafton-and-invercauld | **Cortar** a borda preta e o letreiro de baixo |
| 5 | O Karluk | /survivors/karluk-wrangel-island | Costa de Wrangel, inteira. CC BY-SA |
| 6 | Daikokuya Kōdayū | /survivors/daikokuya-kodayu | **Vertical**: cortar, ou usar a reserva (mapa horizontal) |

As 3 primeiras ficam no topo da home, com foto; as outras 3 vão nos cartões só de texto, junto com 3 das antigas. A ordem vem da `hora` de cada história (12:06 a 12:01). Para mudar, trocar a `hora` no `.py`. Se publicar em outro dia, trocar também `publicado`.

## Passos (na raiz do repositório)
`sobe.sh` leva tudo o que estiver na pasta. Há outros assistentes trabalhando: usar `git add` só com os caminhos abaixo.

**1. Pedir as fotos.** Ver antes se `ferramentas/buscar-commons/consultas.txt` não está em uso por outro lote.
```
S=ferramentas/series/sobreviventes
python3 -B $S/lote2.py confere
cp $S/consultas-lote2.txt ferramentas/buscar-commons/consultas.txt
grep -vxFf ferramentas/fotos-leves/commons-capas-2.txt $S/fotos-lote2-lista.txt >> ferramentas/fotos-leves/commons-capas-2.txt
git add ferramentas/series ferramentas/buscar-commons/consultas.txt ferramentas/fotos-leves/commons-capas-2.txt
git commit -m "Sobreviventes lote 2: 6 histórias e pedido das fotos" && git pull --rebase --autostash && git push origin HEAD:main
gh run list -R Alberto-Andrich/was-mapa-dados -L 4      # esperar "Buscar Commons" e "Fotos leves"
git pull --rebase --autostash
python3 -B $S/lote2.py confere                          # "foto LxA" no lugar de "falta baixar"
```
**2. Olhar e cortar.** Licença e autor em `ferramentas/buscar-commons/resultados.json`; as 7 fotos em `v1/leves-h/`, com as chaves que já estão nas histórias. Comparar cada uma com a legenda e o alt.
```
python3 -B $S/lote2.py corta grafton x0,y0,x1,y1        # frações de 0 a 1 da foto baixada; medir olhando a borda e o letreiro
python3 -B $S/lote2.py corta kodayu 0,0,1,y1            # as duas cabeças e a medalha têm de aparecer inteiras
python3 -B $S/lote2.py reserva kodayu 1                 # só se o corte ficar ruim: abre com o mapa
```
`corta` grava uma foto nova (`…-recorte-was-1600.webp` e `-800.webp`), troca a chave e a largura na história e pode ser repetido. O cartão da entrada corta em 16:9 pelo meio: no Kōdayū, conferir as cabeças também ali. No Polaris, conferir as pessoas das pontas.

**3. Itens no CMS.** `data_cms_tool` > `create_collection_items` com `criar-itens-lote2.json`, uma chamada. Coleção `6b2c800d7b43ded2a36bdc8b`, rascunho, 4 línguas. Pôr os 6 ids em `ids-lote2.json`.

**4. Fila.**
```
python3 -B $S/lote2.py ids                              # põe os ids nas histórias e grava ferramentas/cms/fila/sobreviventes-lote2.json
git add ferramentas/series ferramentas/cms/fila/sobreviventes-lote2.json v1/leves-h
git commit -m "Sobreviventes lote 2: fila" && git pull --rebase --autostash && git push origin HEAD:main
bash ferramentas/cms/espera-worker.sh
bash ferramentas/cms/dispara.sh sobreviventes-lote2.json fim
```
Esperado: 24 vezes "igual".

**5. Espelho.** Publicar só o espelho. Ver 2 histórias (Polaris em pt, Kōdayū em fr), claro e escuro, computador e celular; a entrada /survivors, com 28 cartões; a home, 3 + 6. A entrada e a home leem a coleção: nada a mudar nelas.

**6. Oficial.**

**7. Busca.** Registrar as 6 em `ENTRADAS-NO-SITE.md` (o envio dispara o índice) ou:
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/busca-indice.yml/dispatches -f ref=main -f 'inputs[forcar]=/survivors'
```
**8. Ligações de volta**, com as 6 no ar (textos em `LIGAR-LOTE2.md`):
```
python3 -B $S/ligar-lote2.py filas
git add ferramentas/cms/fila/lig-sob2-*.json && git commit -m "Sobreviventes lote 2: ligações" && git pull --rebase --autostash && git push origin HEAD:main
for f in exploradores destinos mishaps; do bash ferramentas/cms/dispara.sh lig-sob2-$f.json fim; done
```
Esperado: 20, 8 e 8 vezes "igual". O livro The Wager não tem `corpo`, e a trava só olha o `corpo`. Por isso, ler primeiro, sem gravar:
```
gh api -X POST repos/Alberto-Andrich/was-mapa-dados/actions/workflows/cms-gravar.yml/dispatches -f ref=main -f 'inputs[arquivo]=ferramentas/cms/fila/lig-sob2-livro-ler.json' -f 'inputs[modo]=teste'
git pull --rebase --autostash                           # depois que terminar
python3 -B $S/ligar-lote2.py livro $(ls -t backup-webflow/cms-gravar/lig-sob2-livro-ler-*.json.gz | head -1)
```
Enviar `lig-sob2-livro.json`, disparar com `dispara.sh` (4 vezes "igual") e publicar o espelho e o oficial.
**Nunca** disparar `lig-sob2-livro-ler.json` com `dispara.sh`: ele grava.

## Desfazer
- História: pôr o item em rascunho no CMS e publicar. Tirar antes as ligações de volta, para não dar erro 404.
- Ligações: gravar de volta a cópia que o `gravar.py` guarda em `backup-webflow/cms-gravar/lig-sob2-*`.
- Fotos: tirar as linhas de `commons-capas-2.txt`. Os arquivos podem ficar.
- Programas: em `monta.py`, tirar `d.get('hora','12:00')`. As 23 histórias antigas saem idênticas com ou sem ele.

## O que mudou em relação às cópias da Conta 2 C
Lidas inteiras nas 4 línguas. Nenhum fato mudou.
- Data 27/12/2026 e `hora`; marcador de id; chaves das fotos.
- "1.100 kilómetros" virou "1100 kilómetros" (Karluk, es), como nas outras histórias.
- "&" virou `&amp;` no nome King & Winge (Karluk) e em duas fontes (Grafton e Polaris).

`monta.py` aceita `D['hora']`. As 23 filas das duas séries, refeitas antes e depois, são idênticas.

Testado: regras da Conta 2 C (6 OK, sem travessão, títulos até 65 e descrições até 160); montagem nas 4 línguas (`modelo-fila-lote2.json`, 24 itens): ligações com o prefixo da língua, etiquetas fechadas, dados estruturados. `corta`, `reserva`, `ids` e as filas de ligação rodaram numa cópia, com fotos e ids de mentira.

## Contradições com o resto do site
| Onde | O que diz | Situação |
|---|---|---|
| /destinations/wrangel-island | Náufragos do Karluk "nove meses na ilha" | **Erro no guia.** Foram menos de seis (12/3 a 7/9/1914). A troca vai na fila das ligações |
| /explorers/taqulittuq e /explorers/charles-francis-hall | Deriva de 1.900 a 2.900 km e cerca de 2.900 km; a história diz 2.000 a 3.000 | Compatível; as fontes variam |
| /explorers/charles-francis-hall | Morreu "provavelmente envenenado"; o de Taqulittuq diz que ninguém provou se foi crime, erro ou remédio | Já existia. A história só diz que ele morreu. Não mexi |
| Suersaq, Taqulittuq, Ada Blackjack, Manjirō | Nomes, datas, 19 pessoas, 5 crianças, quem costurava, quem voltou | Batem |

## Para decidir ou olhar
1. **Polaris, bloco das versões:** diz que, segundo Tyson, Ipiirvik temia que os marinheiros famintos matassem as famílias inuítes para comer, e que isso não aconteceu. O Alberto tirou o canibalismo do Invercauld; sobre este trecho não há decisão dele registrada. Para tirar: apagar, nas 4 línguas, de "E só Tyson conta" até o fim do bloco.
2. **Fotos:** o Commons não abre desta sessão. Licença e imagem foram vistas só pela Conta 2 C.
3. **Karluk:** o aviso de viagem à Rússia é o do Canadá, de novembro de 2026. Conferir no dia.
4. **Leitura:** nenhuma fonte foi reaberta aqui, e nenhum falante nativo leu o inglês, o espanhol e o francês.
