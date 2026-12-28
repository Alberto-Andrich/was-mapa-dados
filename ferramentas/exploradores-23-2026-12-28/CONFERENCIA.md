# O que foi conferido, e o que não foi (28/12/2026)

## Programas
- `conferir_fila.py`: 92 itens (23 perfis, 4 línguas). Links existem no site ou entre os 23; quem deve apontar para quem aponta, nas 4 línguas; dados para o Google lidos como JSON; título até 60 letras, descrição de 120 a 160; sem travessão longo; maior corpo, 20 KB.
- **Ensaio numa cópia, com ids e 3 fotos inventados, antes de chegarem os verdadeiros:** recortes, ids, categorias, mini-mapa, eventos, instalar, guias e nomes passaram. Repetir os eventos não duplica; o "desfazer" volta os dados ao que eram, menos traduções soltas nos dicionários de francês, sem efeito.
- Mapa dos exploradores, numa segunda cópia: `aplicar` grava os 3 arquivos (356 registros) e `desfazer` os deixa idênticos aos originais. Só a conferência do fim parou, por falta de arquivos na cópia. Na segunda leitura, numa cópia completa, foi até o fim, "sem erro".
- Mini-mapa v153: tirando os 23 mapas e o cabeçalho, é o v152 letra por letra. `node --check` passou.
- Categorias: ninguém da `cat-8` sumiu da `cat-9`.

## Mapas
Os 23 foram desenhados com `ver_mapas.py` e olhados. Pontos no mar em desenho simples são litoral ou ilha pequena. Uma data não está no perfil de Meggers: rio Napo, 1956. Fonte: resumo do livro de Evans e Meggers no [repositório do Smithsonian](https://repository.si.edu/items/7270e7a7-9b8e-42d4-90e3-0484d99600f6), visto em resultado de busca.

## Fotos
As 46 fotos que vão ao ar foram abertas em v1/leves-h. Nenhuma mostra pessoa nua, crânio ou doente. Autor e licença: li na API do Commons 23 dos 46 arquivos; os outros valem pelo FOTOS.md de cada pasta.

| Perfil | O que se decidiu |
|---|---|
| Hooker | As duas de origem são pequenas (328 x 454 e 512 x 606). Trocadas por desenho de George Richmond, 1855, e gravura de Butterworth & Heath (Wellcome) |
| Chagas, segunda | Com Einstein: 364 x 300. Trocada por `Moléstia "Carlos Chagas".jpg` (O Malho, 1911). Ampliada 4 vezes: nenhum doente na sala; há cartazes atrás dele, com manchas em que não se reconhece ninguém |
| Müller | As da segunda leitura: 1877 (a do duelo) e 1891, na mata. Vistas, servem |
| Agassiz, segunda | Cartão cinza e margem recortados; fica só a litografia |
| Bretz, segunda | Vista: paredão de lava em camadas, campo na frente. O texto alternativo combina |
| Ivens, segunda | Vista: a carta do Zaire de 1883. Margem recortada |
| Uhle | Retrato mantido: o Commons traz as marcas PD-Peru-photo e PD-US |
| Kellas, principal | Kampa Dzong confirmada pela legenda da página do livro. Moldura recortada |
| La Condamine, principal | Boa, mas só 400 x 446. Reserva maior, não vista: `Profile portrait of C. M. De La Condamine Wellcome M0001313.jpg` (2874 x 3812, CC BY 4.0) |

Cartões 3:2: os 23 foram olhados, com a cabeça inteira em todos os retratos. No de Kane, o cabelo encosta na borda de cima porque a gravura de origem já é assim.

## Datas
Os 28 fatos usam dia que está no perfil. Ficaram fora os dias em disputa (ver o começo de `eventos.py`).

## Não conferido
- A página montada e o mapa interativo na tela, claro e escuro, celular e computador.
- Os textos dos 23 não foram relidos inteiros nas 4 línguas: li o português; as outras valem pelas LEITURA.md. As frases dos mapas, fatos e fichas tiveram segunda leitura em 28/12 (`LEITURA.md`).
