import math
I=[]
# 1 rosa dos ventos: 4 pontas longas + 4 curtas
def estrela(R,r,rot=0,n=4):
    p=[]
    for i in range(2*n):
        a=math.radians(rot-90+i*180/n); q=R if i%2==0 else r; p.append(f'{32+q*math.cos(a):.1f} {32+q*math.sin(a):.1f}')
    return 'M'+'L'.join(p)+'z'
I.append(('Rosa dos ventos',f'<path d="{estrela(27,7.5)}"/><path d="M20.7 20.7l-6-6M43.3 20.7l6-6M43.3 43.3l6 6M20.7 43.3l-6 6"/>'))
# 2 sextante: setor com arco graduado, braço, luneta
a=lambda ang,R:(32+R*math.cos(math.radians(ang)),12+R*math.sin(math.radians(ang)))
A,B=a(122,42),a(58,42); t=''.join('M%.1f %.1fL%.1f %.1f'%(*a(g,42),*a(g,36.5)) for g in (106,74))
C=a(90,47)
I.append(('Sextante',f'<path d="M32 12L{A[0]:.1f} {A[1]:.1f}A42 42 0 0 0 {B[0]:.1f} {B[1]:.1f}z"/><path d="M32 12L{C[0]:.1f} {C[1]:.1f}"/><path d="{t}"/><path d="M23 33h18"/><circle cx="32" cy="12" r="4.6" fill="#b90000"/>'))
# 3 esfera armilar
I.append(('Esfera armilar','<circle cx="32" cy="27" r="20"/><ellipse cx="32" cy="27" rx="20" ry="6.5" transform="rotate(-24 32 27)"/><ellipse cx="32" cy="27" rx="7.5" ry="20"/><path d="M32 47v9M22 57h20"/>'))
# 4 luneta em tripé
I.append(('Luneta','<g transform="rotate(-24 32 24)"><path d="M10 19h18v10H10zM28 16.5h22v15H28zM50 14h5v20h-5z"/></g><path d="M31 34L20 57M33 34l11 23M32 34v20"/>'))
# 5 teodolito
I.append(('Teodolito','<path d="M20 30V13h24v17"/><circle cx="32" cy="20" r="6.2"/><path d="M12 20h8M44 20h8M16 30h32v6H16zM26 36L16 58M38 36l10 22M32 36v18"/>'))
# 6 piolet e corda
I.append(('Piolets cruzados','<path d="M13 57L43 12M37 8.500c7 2.500 13 8 17 16.500M37 8.500l-7-1"/><path d="M51 57L21 12M27 8.500c-7 2.500-13 8-17 16.500M27 8.500l7-1"/>'))
# 7 bandeira no cume
I.append(('Bandeira no cume','<path d="M6 57L27 31l6 6 5-5 20 25z"/><path d="M27 31V7M27 8h20l-6 6.500 6 6.500H27"/>'))
# 8 caderno de campo e lápis
I.append(('Caderno de campo','<path d="M44 32V8H14v48h20"/><path d="M8 18h9M8 32h9M8 46h9M25 19h11M25 28h11"/><path d="M53 33l6 6-15 15-8 2 2-8z"/>'))
# 9 escafandro
I.append(('Escafandro','<path d="M14 47c-3-5-4-9-4-15a22 22 0 0 1 44 0c0 6-1 10-4 15"/><path d="M8 47h48v9H8z"/><circle cx="32" cy="30" r="10.500"/><path d="M32 19.500v21M21.500 30h21"/>'))
# 10 rota
I.append(('Rota','<circle cx="13" cy="50" r="5.500"/><path d="M19 50h22a8.500 8.500 0 0 0 0-17H25a8.500 8.500 0 0 1 0-17h10" stroke-dasharray="7 6"/><path d="M50 30S39.500 20.500 39.500 14a10.500 10.500 0 0 1 21 0C60.500 20.500 50 30 50 30z"/>'))
o=''
for i,(n,s) in enumerate(I):
    x,y=i%5*250+25,i//5*230+20
    o+=f'<g transform="translate({x},{y})"><rect width="200" height="150" fill="#b90000"/><g transform="translate(56,31) scale(1.375)" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{s}</g><g transform="translate(0,160)"><rect width="34" height="34" fill="#b90000"/><g transform="translate(6,6) scale(.34)" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{s}</g></g><text x="42" y="184" font-size="16" font-weight="bold" fill="#fff" font-family="Montserrat,DejaVu Sans,sans-serif">{i+1}. {n}</text></g>'
open('dez.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1270" height="470"><rect width="1270" height="470" fill="#0b0b0b"/>{o}</svg>')
