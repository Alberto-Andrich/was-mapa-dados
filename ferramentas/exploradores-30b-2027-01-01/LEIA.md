# Os 35 exploradores de 1/1/2027 (16h): montagem, de 470 para 505
Nada foi enviado, gravado no Webflow nem publicado. Mesma receita de `ferramentas/exploradores-29-2027-01-01/`. O que se gera fica em `saida/`; quem copia para o lugar é `instalar.py`. Os `.py` dos textos não mudam: são relidos a cada comando, e os ajustes ficam em `ajustes.py`.

| Lote | Textos | Perfis |
|---|---|---|
| **A** (9) | `lote10` | Eugenie Clark, Anna Mani, Wangari Maathai, Sophia Hinerangi, Gan Ying, Otto Lilienthal, Nuno Tristão, Aziz Ab’Sáber, Guilherme de Rubruck |
| **B** (9) | `lote11` | Coimbra-Filho, Raimondi, Moitessier, Ella Deloria, Heródoto, Barbosa Rodrigues, Katsuko Saruhashi, Marie Dorion, Proskouriakoff |
| **C** (12) | `lote12` | Nikitin, Finlay, Delia Akeley, Steller, Staden, Maria Czaplicka, Baudin, Vanzolini, Salim Ali, Shen Kuo, Tevake, Victor Hess |
| **D** (4) | `lote4`, `8`, `9`, `11` | Orundellico, Yuranigh, Patyegarang, Tommy Windich. Aprovados pelo dono, segundo recado da conversa principal |
| **E** (1) | `lote10` | Cristina Calderón. Aprovada e conferida |

**Sem letra valem os cinco: 35 perfis, 505 no total.** Para uma parte, pôr as letras no fim de cada comando; cada envio separado gasta um número de mini-mapa, de `cat-N` e de cada script.

## Passos, em ordem (na raiz do repositório)
```
cp -r /home/claude/montagem-exp30/repo/ferramentas/exploradores-30b-2027-01-01 ferramentas/
P=ferramentas/exploradores-30b-2027-01-01; rm -rf $P/saida
python3 -B $P/montar.py mudou                # texto mudou? rever mapas.py, eventos.py e mapa_exploradores.py; depois "lidos"
```
**1. Gerar:**
```
python3 -B $P/recortes30.py fazer
python3 -B $P/montar.py ids                  # recusa se faltar OK, id, foto ou recorte visto
python3 -B $P/categorias.py                  # cat-16 e os 2 scripts, com o retrato novo da Anésia
python3 -B $P/mapas_json.py                  # mapas-30.json
python3 -B $P/eventos.py
rm -rf $P/saida/v1/mini
python3 -B ferramentas/mini/leve/somar.py $P/mapas-30.json --mini v1/mini --saida $P/saida/v1/mini --guia $P --data 2027-01-01
python3 -B $P/conferir.py                    # tem de terminar em "sem erro"
python3 -B $P/instalar.py ver
python3 -B $P/instalar.py copiar
```
Se outro mini-mapa ou outra `cat-N` tiver entrado antes, `instalar.py` para: repetir `somar.py` ou `categorias.py` e usar os números e o `integrity` que eles mostrarem.

**2. Enviar** com `ferramentas/envia.sh` a pasta `$P` e os arquivos da lista. Esperar 200 no Worker em `v1/mini/mini-mapa-v160.js`, num arquivo novo de `v1/mini/dados-1/`, nos `textos-*` novos, em `cat-16/ciencia.json` e numa foto `-cartao-800.webp`. **Só depois** trocar o Webflow.

**3. Gravar os perfis** (4 línguas de cada, 3 filas; a gravação tira do rascunho):
```
bash ferramentas/cms/dispara.sh exploradores-30b-abcde-1.json fim     # e -2, -3
```
Hora em `lote.json`: 16h00 a 16h34.

**4. Trocas no Webflow** (tabela abaixo). Só quem cuida da publicação publica.

**5. Guias de destino, nos dois sentidos** (17 guias). A ida já está nos textos:
```
bash ferramentas/cms/dispara.sh exploradores-30b-abcde-lugares-ler.json teste     # NUNCA gravar este arquivo
python3 -B $P/montar.py lugares && python3 -B $P/instalar.py copiar              # depois de trazer o backup; enviar
bash ferramentas/cms/dispara.sh exploradores-30b-abcde-lugares.json fim
```
**6. Com os perfis no ar:**
```
python3 -B $P/mapa_exploradores.py aplicar     # depois, o workflow "Mapa: exploradores"
python3 -B $P/aplicar-eventos.py mostrar
python3 -B $P/aplicar-eventos.py aplicar       # 47 fatos, todos com dia, e 7 links em fatos antigos
python3 -B $P/variantes.py aplicar             # outros nomes, para o ligador
```
**7. Registro:** somar `entradas.txt` a `ENTRADAS-NO-SITE.md`.

## O que trocar no Webflow
Ler antes o que está lá e guardar cópia. Os `integrity` valem para os 35 juntos, com os textos de agora. **Se texto, recorte ou letra mudar, vale o que os scripts mostrarem.**

| Onde | Sai | Entra |
|---|---|---|
| Rodapé do modelo dos exploradores, `6b0837c0a87db1ef502abea0` | `v1/mini/mini-mapa-v159.js` | `v1/mini/mini-mapa-v160.js` · `sha384-hNn6pEI+lrUtF8ct6zUnA/irXLUNQhPLK1+n35UGQ91Kj3zxhI/VGF/7r0UT0PsT` |
| `wascatgaleria`, só no índice `6b06eba4a94eb08bc36d10e3` | 1.0.13 (cat-15) | 1.0.14 · `v1/exploradores/catgaleria-1.0.14.js` · `sha384-VID5AGuZCruCAUnydf0h2WsSPqf6yY8saZQ4P7ojwZleQXKFQqWqmcob69Kz7ehh` |
| `wascatexploradores`, nas 11 páginas de categoria | 1.0.12 (cat-15) | 1.0.13 · `v1/exploradores/categorias-exploradores-1.0.13.js` · `sha384-vjrpI2mzQgNesBqRNM+OlOsKw8mbCZbC7gMD0Ccsen9lGImZCbepN6D8g+qtxZd5` |

Os ids das 11 páginas estão no passo 6 de `ferramentas/integra-perfis-2026-12-29/APLICAR.md`. Não usar `set_page_scripts`: `register_hosted_script`, `remove_page_script` da velha e `add_page_script` da nova, em `footer`. Ganham gente: Ciência 16, Desertos 8, Oceanos 6, Sertão 6, Selvas 4, Montanhas 2, Aviação 1, Espaço 1.

## Anésia Pinheiro Machado
`anesia/anesia.json` é a cópia de `quatro-perfis/fora-do-cms.json`. Foto, texto alternativo e crédito entram na cat-16. **No mapa dos exploradores não há o que gravar:** o workflow lê a primeira figura do corpo no CMS. Gravar antes a fila de `quatro-perfis`; senão o Caudron volta. O mapa mostra o busto do corpo, e não o cartão 3:2.

## O que os scripts mudam nos textos
**Lote D e E:**
- **Orundellico:** sai a litografia com os três rostos; fica a aquarela de Martens, como única foto. Entrou o aviso no começo.
- **Yuranigh:** sai a foto do túmulo e, do aviso, "e a imagem do lugar onde está enterrado". Os parágrafos sobre o túmulo continuam.
- **Patyegarang:** saem as duas frases finais da seção "A língua que volta", com a fala de Richard Green. Continua dito que ele ensinou a língua em escolas.
- **Tommy Windich:** saem as duas fotos, que são retratos, e "e a imagem" do aviso. Entra o deserto de Gibson (`tommy-windich-gibson`, recortado do original), na abertura e no cartão.
- **Cristina Calderón:** nada; o aviso já vem no texto e nunca houve retrato.

**Os outros:**
- **Victor Hess:** sai a foto de 1915, com o crédito; a vista do Hafelekar abre a página. Cartão com iniciais. **Tevake:** cartão com a inicial; a te puke continua na página.
- **Links que faltavam:** Ab’Sáber e Vanzolini, um para o outro; e para Istambul, Cusco, Titicaca, Tiwanaku, Chichén Itzá, Havana e Kamchatka.
- **Lote11:** o terceiro cartão vinha como "lenda", chave que o gerador não conhece. O título dele vira "Lenda", no lugar de "Especulação".
- **Categorias que não existem no site:** "Viajantes" (Heródoto) virou Desertos e grandes travessias; "Povos indígenas" (Windich), Sertão e povos indígenas.
- **Datas para o Google:** saem ou encurtam as que o próprio perfil diz serem incertas (`DATAS`, em `ajustes.py`). A ficha mostra o texto.
- **Busca:** título em espanhol de Lilienthal (61 letras) e descrição em inglês de Ella Deloria (119). **Fotos cortadas:** "Recorte da WAS." na legenda e no crédito.

## Para decidir
- **Salim Ali:** o cartão é o grupo de 1976. O busto teria só 630 px no original.
- **Steller, Staden, Nikitin, Shen Kuo e os seis sem retrato do lote B:** a conferência fala em iniciais; ficou a foto do lugar ou do objeto, como nos lotes anteriores.
- **Yuranigh:** a conferência sugeria também, sem a resposta da comunidade, manter só a frase da anciã Alice Williams sobre as árvores. O parágrafo ficou inteiro.
- **Guias fora da lista**, com o motivo: `lote.json`, "duvida". **Fatos deixados de fora:** começo de `eventos.py`. Do lote D e de Cristina, nenhum fato novo. Nomes ambíguos fora do ligador: `ajustes.py`.
- Mapas, fatos e fichas foram escritos a partir dos perfis e não tiveram leitura de outra pessoa.

## Testado
`python3 -B $P/ensaio.py /pasta/nova` refaz tudo numa cópia, com ids fictícios e OK fictício para quem não tem (uns 3 minutos; apagar a pasta depois). Em 1/1/2027 foi até o fim: os cinco lotes juntos; só o A, sem os textos de B e C; depois os outros, com o mesmo resultado; aplicar duas vezes sem duplicar; desfazer. O desfazer devolve tudo, menos traduções soltas nos dois dicionários de francês e listas de links vazias em fatos antigos, sem efeito.
Os recortes e os 35 mapas (`ver_mapas.py`) foram olhados. **Não testado:** a página montada e o mapa interativo na tela (claro, escuro, celular) e qualquer coisa no Webflow.

## Desfazer
- Rodapé: voltar para `mini-mapa-v159.js`. Scripts: `wascatgaleria` 1.0.13 e `wascatexploradores` 1.0.12. Os arquivos novos podem ficar.
- `aplicar-eventos.py desfazer`, `mapa_exploradores.py desfazer`, `variantes.py desfazer`, e enviar.
- Guias: gravar a cópia do passo 5, de `backup-webflow/cms-gravar/`. Perfis: itens de volta a rascunho.
