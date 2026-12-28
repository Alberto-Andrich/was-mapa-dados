"""28/12/2026, regra do Alberto (10h38): "Nunca vamos deixar nada sem imagem". Diz quais notas do Plantão estão sem foto e sem pedido de foto.
Uso: python3 ferramentas/plantao/sem-foto.py   (sai com erro se faltar; o envia.sh chama sozinho quando o notas.json vai junto)
Conserto: pôr "<id>": "File:Nome exato.jpg" (foto livre do Wikimedia Commons, 1000 px ou mais, do lugar, da região ou do assunto) em ilustrar-termos.json, com alt nas 4 línguas na nota, e enviar os dois juntos."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); J = lambda p: json.load(open(os.path.join(R, p), encoding='utf8'))
T = J('ferramentas/plantao/ilustrar-termos.json'); f = [n for n in J('v1/plantao/notas.json')['notas'] if not n.get('img') and not n.get('img_src') and not T.get(n['id'])]
for n in f: print('SEM FOTO:', n['id'], '|', n['t']['pt']['titulo'][:90])
if f: sys.exit('Toda nota do Plantão tem de ter imagem livre (regra de 28/12/2026). Ver ferramentas/plantao/sem-foto.py')
print('todas as notas têm foto ou pedido de foto')
