#!/bin/sh
# Gera as páginas de teste (texto de teste) em teste/saida. Não toca em v1-novos nem no webflow.json. Na raiz: sh ferramentas/series/duelos/estrutura/teste/gera.sh
T=ferramentas/series/duelos/estrutura
python3 -B $T/montar.py --gera --textos=$T/teste/textos --imagens=$T/teste/imagens.json --mapas=$T/teste/mapas.json --sai=$T/teste/saida "$@"
