# Desenhos e ilustrações 2.0.0 (28/12/2026)
Ainda não publicada. Junta as 60 e os lotes 1 a 6. Nada aqui escreve em `v1/` nem em `worker/`.

## Gerar (um comando; repetir quando chegarem mais imagens em `v1/leves-h`)
`python3 -B ferramentas/desenhos-300/pagina/gera.py`
Refaz os 4 corpos, as 4 cabeças e `relatorio.txt`: total, tamanho em gzip, repetidas, licença por conferir, problemas e imagens que faltam. O total no texto muda sozinho. Conferir: `python3 -B testa.py` (Chrome local, 4 línguas, claro e escuro, 390 e 1280).
Medir com todas, mesmo sem imagem: `python3 -B gera.py --todas /tmp/medida` (**nunca publicar essa pasta**).

- `complemento.py`: técnica, artista e povo das 60, e acertos nos lotes (mosaico, tecido). É aqui que se corrige uma obra.
- `textos.py`: abertura, filtros, nomes de povos, técnicas e artistas, nas 4 línguas.
- **Licença por conferir:** a obra fica fora até entrar em `AJUSTES`, por exemplo `'rei-ur-nanshe':{'licenca':'CC BY 3.0','foto':'Jastrow'}`.

## Publicar
1. Copiar para `v1/acervo/desenhos/`: `corpo-2.0.0-pt.html`, `-en`, `-es`, `-fr`, `desenhos-2.0.0.css`, `desenhos-2.0.0.js`.
2. `worker/corpos.js`, linha 4 (`CORPOS`): trocar `/v1/acervo/desenhos/corpo-1.1.0-` por `/v1/acervo/desenhos/corpo-2.0.0-`.
3. Webflow, configurações da página, head: trocar a folha de estilo por
   `<link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev/v1/acervo/desenhos/desenhos-2.0.0.css">`
4. Rodapé da página: trocar o script por
   `<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/acervo/desenhos/desenhos-2.0.0.js" defer></script>`
   Se a linha atual tiver `integrity`, tirar ou calcular o novo.
5. Título, descrição e og de `cabeca-XX.html`, em cada língua (a descrição diz o total).
6. Publicar 1 e 2 antes de 3 e 4. Voltar atrás: repor 1.1.0 nos três lugares.

Mais imagens depois da publicação: gerar de novo, subir o número da versão (`V` no `gera.py`, nomes do css e do js, e `corpo-2.0.0-` dentro do js) e repetir os passos, por causa do cache.

## Endereços
`?e=` época, `r=` região, `t=` tema, `c=` técnica, `p=` povo, `a=` artista, `q=` busca. `#epoca-s16` leva à época; `#id-da-obra`, à obra.
