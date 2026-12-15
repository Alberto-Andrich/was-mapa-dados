
## v77 (15/12/2026) — mapa da WAS no lugar dos mapas desenhados
- = v76 + configs novas: 10 grandes exploradores que tinham mapa SVG desenhado (Langsdorff, J. Piccard, Ellsworth, Pizarro, Torres, Walsh, Johansen, Roosevelt, Weddell, Bonpland) e Darwin (figsvg) passam a ter o mapa interativo da WAS.
- Nordeste da Groenlândia: os 2 mapas desenhados (grade em km) viram UM mapa da WAS em lon/lat (projeção de Lambert 30° O / 77° N invertida, erro < 1 km), vistas "O parque inteiro" / "Os fiordes do sul", legenda nova nas 4 línguas; o 2º mapa fica oculto. Contorno verde do parque (cfg.ar) tirado do SVG antigo (ferramentas/mini/groenlandia_contorno.py), erro ~16 km.
- Usado pelos rodapés dos modelos Grandes exploradores e Destinos. Desfazer: voltar o rodapé para v76 (exploradores) e v75 (destinos).
- Gerador: ferramentas/mini/gerar_v77.py
