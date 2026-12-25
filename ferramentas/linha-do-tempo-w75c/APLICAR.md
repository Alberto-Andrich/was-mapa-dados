# Linha do tempo e Neste dia: 23 exploradores novos (24/12/2026)
Pronto, **não aplicado**. 35 fatos novos (11 nascimentos, 13 mortes, 11 feitos; ver `eventos.json`) nas 4 línguas e 9 fatos antigos que ganham o link do perfil novo.
Os textos curtos são novos e **precisam de segunda leitura**. Os textos longos são parágrafos dos perfis, já lidos por segunda pessoa.

1. `git pull`, com os perfis já publicados. `python3 -B ferramentas/linha-do-tempo-w75c/aplicar.py` só mostra o que muda.
2. `python3 -B ferramentas/linha-do-tempo-w75c/aplicar.py aplicar`. Soma ao conteúdo atual; rodar de novo não repete. Muda no lugar: dados, detalhes e fr da Linha do tempo; dados e fr do Neste dia; `v1/globo-tempo/lugares-fatos.json`. Não há versão nova: o endereço é fixo e outros programas reescrevem estes arquivos.
3. Fotos: `cat ferramentas/linha-do-tempo-w75c/fotos-commons.txt >> ferramentas/fotos-leves/commons-lista.txt` (ver antes se a lista termina em quebra de linha; `Lascaux_painting.jpg` já existe em leves-c). O workflow "Fotos leves" faz as cópias. Até lá as páginas usam o Commons.
4. Commit, push e olhar por amostra, nos dois temas: `/on-this-day#05-24-997` e `/#lt-lt-w04`.
5. Opcional, Globo do Tempo: `python3 ferramentas/globo_tempo.py` e versão nova do globo com outro DV. Nascimentos e mortes não entram no globo.

Desfazer: `aplicar.py desfazer` (tira só estes fatos e links; ficam no arquivo francês só nomes, sem efeito).

De fora, por falta de dia certo no perfil: Goneim (nascimento; morte só "1959", regra editorial), Hojeda, Pacheco Pereira, Khaemwaset, Ali; morte de Laming-Emperaire; nascimento de Odorico, Buck, Plaisted, Walikhanov, al-Biruni e Leão. O anúncio de 21/12/2026 em Saqqara é notícia, não feito de Khaemwaset. Morte de Ida Pfeiffer: já existia em 27/10 (o perfil diz noite de 27 para 28).
A conferir: 28/6/1858 (partida de Walikhanov) pode estar no calendário antigo russo; o perfil não diz.
