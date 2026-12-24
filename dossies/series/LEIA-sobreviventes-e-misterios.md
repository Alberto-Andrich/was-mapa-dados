# Séries Sobreviventes e Mistérios sem Resposta (pedido do Alberto, 23/12/2026 21h33)
Documento completo (texto das séries, 50 + 50 casos, cuidados, estreia): https://claude.ai/artifact/TpGcbZFZexUENU797u27ej
APROVADAS pelo Alberto em 23/12/2026 23h12: as duas listas, "para serem feitas imediatamente".

## Regras
- Sobreviventes: o que deu errado; o que a pessoa fez; o que fica (ligar a um serviço). Mortos têm nome. Crianças sem rosto nem dado pessoal. Canibalismo com sobriedade. Já nos Perrengues, não repetir: Selkirk, Isabel Godin, Bligh, Manjiro, Mungo Park.
- Mistérios: o que se sabe; o que se supõe; o que já caiu; o que resolveria. Selo em aberto, quase resolvido ou em disputa. Sem sobrenatural. Obra de um povo é daquele povo.
- Antes de publicar: 2 fontes fortes por caso. 94 casos só têm uma página aberta (quase todas, Wikipédia).

## Sobreviventes (50)
Poon Lim; Alvarenga; Callahan; família Robertson; casal Bailey; Tami Ashcraft; jovens de ʻAta (Tonga); Velasco; 3 pescadores mexicanos; Harrison Okene*; Rose-Noëlle; Bullimore; Essex; Wager; Tromelin; Grafton; Violet Jessop; Endurance*; Ada Blackjack; Juana Maria; Marguerite de La Rocque; Polaris; Karluk; Mawson; Nansen e Johansen*; Daikokuya Kōdayū; Andes 1972; Joe Simpson; Doug Scott no Ogro*; Beck Weathers; Lincoln Hall; Élisabeth Revol; Juliane Koepcke; Yossi Ghinsberg; 4 crianças da Colômbia; Antônio Sena; irmãos mura de Manicoré; Varig 254; Annette Herfkens; Cabeza de Vaca e Estevanico; John King; James Riley; Saint-Exupéry e Prévot*; Mauro Prosperi; Hugh Glass; Aron Ralston; Jan Baalsrud; mineiros do Chile; Tham Luang; Apollo 13.

## Mistérios (50)
Vivaldi; frota do Mali; Cabot; Corte-Real; La Pérouse; Leichhardt; Andrée; Mallory e Irvine; Fawcett; Nungesser e Coli (100 anos em 8/5/2027); Paul Redfern (100 anos em 8/2027); Hyde; Amundsen; Ruess; Earhart; Rockefeller; Peng Jiamu; Flor de la Mar; Franklin; Mary Celeste; Waratah; Cyclops; Baychimo; Voo 19; Varig 967; MH370; Roanoke; nórdicos da Groenlândia; Punt; Gengis Khan; Alexandre; Paititi; Manuscrito 512; escrita do Indo; rongorongo; Linear A; disco de Festo; Voynich; Göbekli Tepe; Stonehenge; Nazca; moais; Planície dos Jarros; esferas da Costa Rica; geoglifos do Acre; Pedra do Ingá; Dyatlov; Sinal Wow! (50 anos em 15/8/2027); enguias; Hessdalen*.
(*) ainda não conferido em nenhuma página.

## CORREÇÃO (23/12/2026 23h15): 13 casos de Sobreviventes JÁ têm página em /mishaps (Perrengues)
Poon Lim (poon-lim-raft); Callahan (callahan-adrift); Endurance, parcial (shackleton-remember-me); Ada Blackjack (ada-blackjack-wrangel); Mawson (mawson-double-sole); Nansen e Johansen (nansen-small-world); Joe Simpson (simpson-siula-grande); Koepcke (koepcke-amazon-walk); Cabeza de Vaca (cabeza-de-vaca-doctor); John King, parcial (burke-wills-dig-tree); Prosperi (prosperi-sahara); Tham Luang (tham-luang-rescue); Apollo 13 (apollo-13-square-filter).
- NÃO criar segunda página (as duas brigariam na busca). A série aponta para a página que existe; se valer, a página cresce no mesmo endereço.
- Casos realmente novos: 37. Estreia corrigida: jovens de Tonga; Antônio Sena; Tromelin; Tami Ashcraft; Alvarenga.
- Mistérios com página parecida, de outro ângulo: Andrée (mishaps/andree-balloon-photos), Göbekli Tepe, geoglifos do Acre e Terror/Franklin (accidental-discoveries). Fazer só a pergunta em aberto e ligar uma à outra.
- Tromelin e outros casos de escravidão NÃO entram na coleção Perrengues: pedem coleção própria.

## Casa das séries no Webflow (criada 23/12/2026, ainda vazia e não publicada)
- Sobreviventes: coleção 6b2c800d7b43ded2a36bdc8b (/survivors), modelo 6b2c800e7b43ded2a36bdce7. Campos: chapeu, resumo, titulo-seo, descricao-seo, corpo, quando, onde, foto-do-worker (link), atualizado-em.
- Mistérios: coleção 6b2c800ee0488ff0c5f956ec (/unsolved-mysteries), modelo 6b2c800ee0488ff0c5f956f2. Os mesmos campos, mais selo.
- Modelos montados pela API: menu, H1 ligado ao Name, CSS, corpo ligado, rodapé; título e descrição SEO ligados aos campos. Receita: criar o elemento e só depois ligar ao campo (ligar na criação dá "not inside a CMS context").
- FALTA: imagem de compartilhamento (ligar foto-do-worker), datas (was-datas) e assinatura, script sem-ampliar no rodapé, conferir com um item de teste nos dois temas e nas 4 línguas, páginas de entrada /survivors e /unsolved-mysteries, menu, busca.

## Primeira história no espelho (24/12/2026 00h10)
- Os seis de ʻAta: /survivors/six-tongans-ata-island, item 6b2c89ed9feb926023104049, 4 línguas. Fonte: ferramentas/series/sobreviventes/ata.py. Montar: python3 -B ferramentas/series/monta.py sobreviventes ata; gravar: dispara.sh serie-ata.json fim.
- Modelo conferido nos dois temas. FALTA no modelo: ícone no quadrado vermelho (está vazio), imagem de compartilhamento, script sem-ampliar.
- Próximas: Tami Ashcraft e Alvarenga (pesquisa em conta2/serie-sobreviventes-1.md); depois Tromelin e Antônio Sena (conta 2 ainda pesquisa).

## Situação em 24/12/2026, 8h15 (chat 74)
- NO AR (espelho e oficial escondido): páginas de entrada /survivors (6b2ce9e2b8c0808bb6630fde) e /unsolved-mysteries (6b2ce9ed36a23c8c19255c08), menu 3.53, busca 1.1.3. 9 Sobreviventes (ata, ashcraft, alvarenga, tromelin, robertson, bailey, okene, bullimore, essex) e 13 Mistérios (fawcett, varig967, everest1924, manuscrito512, enguias, oiseaublanc, redfern, geoglifos, inga, cyclops, earhart, latham47, laperouse).
- Todos passaram por 2a leitura: dossies/conferencia-seguranca/SERIES-2026-12-24.md, com a lista do que não se confirmou.
- Receita: escrever .py; 2a leitura por outro; foto em commons-capas-2.txt e olhar a imagem; criar item no CMS; pôr id e chave; monta.py; juntar as filas; dispara.sh; publicar.
- Pesquisa pronta, falta escrever: lote 5, caso 4 (Corte-Real). Faltam do ChatGPT os casos 5 a 10. Conta 2: serie-sobreviventes-3.md. Antônio Sena: NÃO escrever (réu em ação penal, sem sentença conhecida).
