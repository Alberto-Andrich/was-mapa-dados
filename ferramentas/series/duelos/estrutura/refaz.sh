#!/bin/sh
# Refaz tudo a partir de textos/, mapas-*.json, fichas-*.txt e das fotos em v1/leves-h. Não usa rede, git nem Webflow. Na raiz: sh ferramentas/series/duelos/estrutura/refaz.sh [--data=AAAA-MM-DD] [--ver=1.1.1]
set -e
T=ferramentas/series/duelos/estrutura
python3 -B $T/mapas-junta.py
python3 -B $T/recorta.py
python3 -B $T/fichas.py
python3 -B $T/montar.py --gera "$@" | grep -vE 'palavras, fim|fonte sem endereço'
V=$(python3 -c "import json,re;print(re.search(r'duelos-([0-9.]+)\.css',json.load(open('$T/webflow.json'))['modelo']['head'])[1])")
python3 -B $T/confere-arquivos.py $V
python3 -B $T/porteiro/gera.py $V
