cd /home/claude/w74/mapa99
timeout 1500 python3 t2.py
sed "s/(('pt','escuro',360).*:$/(('pt','claro',360),('en','escuro',360),('es','claro',390),('fr','escuro',360),('fr','claro',1440)):/" t1.py > t1b.py; timeout 1500 python3 t1b.py
for g in pt en; do VER=v99 timeout 900 python3 ../mapa96/t96.py $g escuro,claro 390,1440; done
VER=v99 timeout 900 python3 ../mapa96/extra.py
sed "s/'v97'/'v99'/" ../mapa96/ros.py > /tmp/ros99.py; PYTHONPATH=../mapa96 timeout 900 python3 /tmp/ros99.py
echo FIM
