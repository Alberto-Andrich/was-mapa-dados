import subprocess
O=[("A","Caderno de expedição",'<path d="M14 7h32a4 4 0 0 1 4 4v42a4 4 0 0 1-4 4H14zM21 7v50"/><path d="M9 16h9M9 27h9M9 38h9M9 49h9"/><path d="M28 21h15M28 30h15M28 39h9"/>'),
("B","Fogueira, quem conta em volta",'<path d="M32 6c2 9 13 13 13 25a13 13 0 0 1-26 0c0-6 3-9 6-13 1 4 3 6 5 6 2-5-1-11 2-18z"/><path d="M11 58l42-10M53 58L11 48"/>'),
("C","Balão de fala com montanha",'<path d="M12 8h40a5 5 0 0 1 5 5v28a5 5 0 0 1-5 5H31L18 57V46h-6a5 5 0 0 1-5-5V13a5 5 0 0 1 5-5z"/><path d="M15 38l11-17 7 10 4-5 12 12"/>')]
s='<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="420" font-family="Liberation Sans,Arial,sans-serif"><rect width="100%" height="100%" fill="#fff"/><text x="40" y="62" font-size="36" font-weight="700" fill="#111">Ícone da série "Relatos"</text>'
for i,(l,n,p) in enumerate(O):
    x=40+i*345
    for xx,yy,q in((x,100,200),(x+215,240,60)):
        s+=f'<rect x="{xx}" y="{yy}" width="{q}" height="{q}" fill="#b90000"/><g transform="translate({xx+q*.16} {yy+q*.16}) scale({q*.68/64})" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{p}</g>'
    s+=f'<text x="{x+215}" y="165" font-size="64" font-weight="700" fill="#b90000">{l}</text><text x="{x}" y="345" font-size="22" fill="#333">{n}</text>'
open('rel.svg','w').write(s+'</svg>');subprocess.run(['rsvg-convert','rel.svg','-o','icone-relatos.png'],check=True)
