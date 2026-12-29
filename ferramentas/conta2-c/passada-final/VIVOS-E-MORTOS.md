# Vivos e mortos nas 11 páginas de área dos exploradores (29/12/2026)
Conta 2 G. Só a lista: o desenho das páginas é da Conta 1. Dados em `VIVOS-E-MORTOS.json`, a partir de `v1/exploradores/cat-11/` (o que a galeria 1.0.9 lê; as mesmas 378 pessoas de cat a cat-10).

**343 cartões nas 11 áreas: 29 vivos, 311 mortos, 3 a confirmar.** Quem está em mais de uma área conta em cada uma. Outros 35 aparecem só em Heróis invisíveis, todos mortos, e vão à parte no JSON.

| Área | Cartões | Vivos | Mortos | A confirmar | Quem está vivo |
|---|---|---|---|---|---|
| Aviação | 25 | 2 | 23 | 0 | Bertrand Piccard, Brian Jones |
| Cavernas e mundo subterrâneo | 14 | 1 | 12 | 1 | Bill Stone (a confirmar: Anna Curtenius Roosevelt) |
| Ciência | 98 | 4 | 93 | 1 | Bill Stone, Daniel Janzen, Sylvia Earle, Yeda Pessoa de Castro (a confirmar: Anna Curtenius Roosevelt) |
| Desertos e grandes travessias | 67 | 0 | 66 | 1 | ninguém (a confirmar: Flávio Leão) |
| Espaço e estratosfera | 16 | 8 | 8 | 0 | Alan Eustace, Bill Stone, Buzz Aldrin, Kathryn Sullivan, Marcos Pontes, Oleg Kononenko, Valentina Tereshkova, Victor Vescovo |
| Montanhas | 54 | 5 | 49 | 0 | Chris Bonington, Kristin Harila, Peter Habeler, Reinhold Messner, Victor Vescovo |
| Oceanos e navegação | 90 | 12 | 77 | 1 | Ahmed Gabr, Aleixo Belov, Alexey Molchanov, Amyr Klink, Beto Pandiani, François Gabart, Igor Bely, Kathryn Sullivan, Lynne Cox, Maya Gabeira, Sylvia Earle, Victor Vescovo (a confirmar: Oleg e Sophie Bely) |
| Polos | 68 | 5 | 62 | 1 | Aleixo Belov, Amyr Klink, Børge Ousland, Felicity Aston, Victor Vescovo (a confirmar: Oleg e Sophie Bely) |
| Rios e grandes descidas | 30 | 0 | 30 | 0 | ninguém |
| Selvas e florestas tropicais | 34 | 1 | 32 | 1 | Daniel Janzen (a confirmar: Anna Curtenius Roosevelt) |
| Sertão e povos indígenas | 36 | 2 | 34 | 0 | Sydney Possuelo, Yeda Pessoa de Castro |

## Como foi feito
- **Vivos:** uma fonte aberta e recente para cada um, no JSON. Quase todas são de 2026. De 2025: Ahmed Gabr, Børge Ousland, Igor Bely, Lynne Cox, Maya Gabeira, Sydney Possuelo, Yeda Pessoa de Castro. Fontes mais fracas: Chris Bonington (texto de 11/2026 que fala dele no presente), Amyr Klink (anúncio de evento), Brian Jones (vídeo sem data de filmagem).
- **Mortos desde 1990:** o ano do cartão e mais uma fonte aberta hoje. Kalpana Chawla, Sally Ride, Neil Armstrong, o casal Krafft, Gertrude Ederle e os irmãos Villas-Bôas ficaram só com o cartão. Nirmal Purja, Jane Goodall, Niède Guidon e Michel Siffre têm duas fontes cada; as duas de Purja citam a mesma empresa.
- **Mortos antes de 1990:** ano do cartão da WAS, sem nova pesquisa.
- **Sem ano de morte no cartão:** 12 navegadores e viajantes antigos ganharam o ano ou o confirmaram, com uma fonte cada (Colombo, Vespúcio, Magalhães, Drake, Gama e outros).
- **12 mortos sem ano conhecido ou sem ano no cartão:** Enrique de Malaca, Evliya Çelebi, Faxian, Felipe Guaman Poma de Ayala, Hyecho, Ibn Fadlan, Khaemwaset, Leão, o Africano, Luís Vaz de Torres, Ootah, Egingwah, Seegloo e Ooqueah, Pedro João Baptista, York (Lewis e Clark). A época não deixa dúvida; o ano fica `null`.

## Dúvidas
1. **Oleg e Sophie Bely, um cartão para dois.** Oleg morreu em 2016 (Mar Sem Fim e Carmelo Portal; um documento de 2017 no site do Tratado Antártico também o dá como falecido). Sophie caiu ao mar em março de 2019 e não foi achada, segundo as mesmas duas páginas. **Não pôr entre os vivos.** Ficou `null` porque não abri confirmação formal da morte dela. O cartão não diz que Oleg morreu: conferir o perfil antes de separar.
2. **Anna Curtenius Roosevelt e Flávio Leão:** nenhuma fonte recente, nenhuma notícia de morte. `null`.
3. **Amir Mehdi:** 1999 só em fonte fraca, além do cartão.
4. **Wanda Rutkiewicz** desapareceu em 1992, e **Steve Fossett** em 2007 (declarado morto em 2008).
5. **José Joaquim Freire:** o cartão diz "1840s"; uma fonte dá 1847. Só está em Heróis invisíveis.
6. Ano incerto: Giovanni Caboto (1498?) e Pedro Álvares Cabral (c. 1520).
7. **Buzz Aldrin, Bertrand Piccard e Brian Jones** têm o ano de nascimento seguido de traço no cartão ("1930–"); os outros vivos usam "nascido em". Vale igualar.
