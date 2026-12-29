import math,json,subprocess
def hexa(cx,cy,r):
    return "M"+"L".join(f"{cx+r*math.cos(math.radians(60*k)):.1f} {cy+r*math.sin(math.radians(60*k)):.1f}" for k in range(6))+"z"
def helix():
    a=[];b=[]
    for i in range(0,41):
        y=6+i*52/40; x=13*math.sin(2*math.pi*(y-6)/52*1.0+math.pi/2)
        a.append(f"{32+x:.1f} {y:.1f}"); b.append(f"{32-x:.1f} {y:.1f}")
    return '<path d="M'+"L".join(a)+'"/><path d="M'+"L".join(b)+'"/><path d="M21 11h22M25 25.500h0M21 53h22M20 32h24M23 25h18M23 39h18"/>'
def amon():
    p=[]
    for i in range(0,121):
        t=i/120*2.4*2*math.pi; r=2.5+22*(i/120)**1.25
        p.append(f"{31+r*math.cos(t):.1f} {31+r*math.sin(t):.1f}")
    s='<path d="M'+"L".join(p)+'"/>'
    for i in range(72,121,6):
        t=i/120*2.4*2*math.pi; r=2.5+22*(i/120)**1.25
        s+=f'<path d="M{31+(r-5)*math.cos(t+.12):.1f} {31+(r-5)*math.sin(t+.12):.1f}L{31+r*math.cos(t):.1f} {31+r*math.sin(t):.1f}"/>'
    return s
webb="".join(f'<path d="{hexa(32+dx,24+dy,8)}"/>' for dx,dy in [(0,0),(0,-13.9),(0,13.9),(12,-6.9),(12,6.9),(-12,-6.9),(-12,6.9)])
O={
1:("Dos primeiros elementos às estrelas",[
 ("Luneta no tripé",'<path d="M9 31L44 13l6 11-35 18z"/><path d="M44 13l5-3 8 16-7-2M9 31l-3 2 4 7 5 2"/><path d="M31 34v7M31 41L19 58M31 41l12 17M31 41v13"/>'),
 ("Observatório",'<path d="M12 36a20 20 0 0 1 40 0z"/><path d="M8 36h48M13 36v21h38V36M27 57V46h10v11"/><path d="M34 17L48 5l6 7-13 11"/>'),
 ("Telescópio espacial",webb+'<path d="M8 54h48M14 48l-6 6 7 5h34l7-5-6-6"/>')]),
2:("A origem da vida",[
 ("DNA",helix()),
 ("Célula se dividindo",'<path d="M32 21c-3-6-8-9-13-9C11 12 5 21 5 32s6 20 14 20c5 0 10-3 13-9 3 6 8 9 13 9 8 0 14-9 14-20s-6-20-14-20c-5 0-10 3-13 9z"/><circle cx="19" cy="32" r="5.500"/><circle cx="45" cy="32" r="5.500"/>'),
 ("Fonte quente no mar",'<path d="M7 58h50M15 58c5-6 7-13 8-23h16c1 10 4 17 10 23M23 35c3 2 13 2 16 0"/><path d="M31 28c-5-5 5-8 0-14"/><circle cx="43" cy="20" r="4"/><circle cx="20" cy="17" r="3"/><circle cx="36" cy="7" r="2"/>')]),
3:("As grandes extinções",[
 ("Meteoro sobre a Terra",'<path d="M5 57c7-10 17-15 28-15s20 5 26 15"/><circle cx="25" cy="27" r="8"/><path d="M33 21L54 5M35 28l16-11M26 17L38 7"/>'),
 ("Amonite, fóssil",amon()),
 ("Pegada de dinossauro",'<path d="M24 58c-3-6-2-11-5-16C15 36 9 31 7 23c7 1 12 5 16 9 0-10 3-19 9-27 6 8 9 17 9 27 4-4 9-8 16-9-2 8-8 13-12 19-3 5-2 10-5 16-4-3-12-3-16 0z"/>')]),
4:("Línguas em contato",[
 ("Dois balões",'<path d="M43 23V12a5 5 0 0 0-5-5H11a5 5 0 0 0-5 5v17a5 5 0 0 0 5 5h2v9l9-9"/><path d="M27 23h26a5 5 0 0 1 5 5v17a5 5 0 0 1-5 5h-2v8l-9-8H27a5 5 0 0 1-5-5V28a5 5 0 0 1 5-5z"/><path d="M31 33h18M31 41h11"/>'),
 ("Dois rostos conversando",'<path d="M6 56V47C2 38 4 17 16 15c6 0 8 5 8 10l4 7-4 2v7c0 3-3 4-7 3v12"/><path d="M58 56V47c4-9 2-30-10-32-6 0-8 5-8 10l-4 7 4 2v7c0 3 3 4 7 3v12"/><path d="M32 6v6M25 7l2 5M39 7l-2 5"/>'),
 ("Letras de dois alfabetos",'<path d="M6 38L16 10l10 28M10 28h12"/><path d="M34 27h24M46 21v6M53 27c-2 12-9 21-19 26M39 27c2 12 9 21 19 26"/><path d="M10 47c1 6 5 9 12 9M18 51l5 5-5 4M54 16c-1-6-5-8-11-8M47 4l-5 4 5 4"/>')]),
5:("Física e matemática da viagem",[
 ("Compasso e rota",'<circle cx="32" cy="12" r="5"/><path d="M32 7V3M29 16L15 52M35 16l14 36M23 33h18"/><path d="M6 50c12 11 40 11 52 0"/>'),
 ("Sextante",'<path d="M32 9L9 45M32 9l23 36M9 45c13 13 33 13 46 0M17 33h30"/><path d="M32 9l6 45"/><circle cx="32" cy="9" r="4"/>'),
 ("Órbita calculada",'<circle cx="22" cy="40" r="10"/><path d="M6 24C16 8 46 6 55 22c5 9 1 21-9 30"/><path d="M29 33L51 15"/><circle cx="53" cy="17" r="4" fill="#fff"/><path d="M22 40h34"/>')]),
6:("A exploração do espaço",[
 ("Satélite",'<path d="M25 32l7-7 9 9-7 7z"/><path d="M8 19L19 8l11 11-11 11zM36 47l11-11 11 11-11 11zM13.500 13.500l11 11M41.500 41.500l11 11"/><path d="M41 25l5-5M44 14a8 8 0 0 1 8 8M45 6a15 15 0 0 1 14 14"/>'),
 ("Planeta com anéis",'<circle cx="32" cy="32" r="14"/><path d="M19 38C9 45 4 50 6 53c3 4 18-3 32-14S61 15 58 11c-2-3-9 0-18 5"/><path d="M12 9v8M8 13h8M52 47v6M49 50h6"/>'),
 ("Capacete de astronauta",'<path d="M9 30a23 23 0 0 1 46 0c0 9-4 15-10 19H19C13 45 9 39 9 30z"/><rect x="17" y="19" width="30" height="21" rx="10"/><path d="M15 49v8h34v-8M25 26c1-1 3-2 5-2"/>')]),
7:("Guia: onças de Porto Jofre",[
 ("Cara de onça",'<path d="M14 22C9 18 9 9 15 8c4 0 7 2 9 5 5-2 11-2 16 0 2-3 5-5 9-5 6 1 6 10 1 14 3 6 3 13 1 19-3 9-11 15-19 15s-16-6-19-15c-2-6-2-13 1-19z"/><path d="M28 39h8l-4 5zM32 44v4M32 48c-2 3-6 3-8 1M32 48c2 3 6 3 8 1M22 29l5 2M42 29l-5 2M29 19h0M35 19h0M32 24h0M17 39h0M47 39h0"/>'),
 ("Pegada",'<path d="M32 32c8 0 16 9 16 17 0 6-5 8-9 7-5-2-9-2-14 0-4 1-9-1-9-7 0-8 8-17 16-17z"/><ellipse cx="11" cy="29" rx="4.500" ry="6.500"/><ellipse cx="24" cy="15" rx="5" ry="7.500"/><ellipse cx="40" cy="15" rx="5" ry="7.500"/><ellipse cx="53" cy="29" rx="4.500" ry="6.500"/>'),
 ("Rosetas da pelagem",'<path d="M13 24c-5-5-1-14 6-14M25 12c5 4 4 11-1 14M41 9c-6 1-7 8-3 11M46 9c8 0 12 7 8 13M50 26c-3 2-6 2-8 0M16 37c-7 1-10 9-6 14M15 55c5 3 11 0 12-5M27 43c0-3-2-5-5-6M43 36c-7 1-10 8-6 13M42 53c7 3 14-2 14-9M53 38c-1-1-2-2-4-2"/><path d="M19 19h0M47 17h0M18 46h0M46 45h0M31 31h0" stroke-width="5"/>')]),
8:("Guia: chimpanzés de Gombe",[
 ("Rosto de chimpanzé",'<path d="M15 26C15 14 22 7 32 7s17 7 17 19"/><path d="M15 24c-5-3-10 0-10 6s5 10 11 8M49 24c5-3 10 0 10 6s-5 10-11 8"/><path d="M32 23c-4-5-14-4-14 4 0 4 2 6 2 9-4 3-5 7-5 9 0 8 8 12 17 12s17-4 17-12c0-2-1-6-5-9 0-3 2-5 2-9 0-8-10-9-14-4z"/><path d="M25 29h0M39 29h0" stroke-width="5"/><path d="M30 38h0M34 38h0M23 46c5 4 13 4 18 0"/>'),
 ("Mão no galho",'<path d="M4 20h56M4 29h9M51 29h9"/><path d="M16 35V16a3.500 3.500 0 0 1 7 0v14M23 16v-2a3.500 3.500 0 0 1 7 0v16M30 14a3.500 3.500 0 0 1 7 0v16M37 16a3.500 3.500 0 0 1 7 0v18"/><path d="M16 34c0 8 5 9 5 15v10M44 33c0 10-5 10-5 16v10M44 38c5-1 6-4 6-8"/>')]),
9:("Guia: indri de Andasibe",[
 ("Rosto de indri",'<path d="M17 25c-7 1-12-4-11-12 7-3 13 0 15 6M47 25c7 1 12-4 11-12-7-3-13 0-15 6"/><path d="M21 19c6-5 16-5 22 0 5 5 6 13 3 19-2 5-6 7-8 12-2 4-4 7-6 7s-4-3-6-7c-2-5-6-7-8-12-3-6-2-14 3-19z"/><circle cx="24.500" cy="30" r="4"/><circle cx="39.500" cy="30" r="4"/><path d="M29 46h6l-3 4z"/>'),
 ("Indri no tronco",'<path d="M45 4v56M55 4v56"/><circle cx="27" cy="15" r="7.500"/><path d="M20 11l-4-5M33 9l3-5"/><path d="M21 21c-8 6-11 15-9 24 1 6 6 9 12 9M32 21l13 4M31 29l14 3M24 54c-1-8 2-14 9-15l12 9M24 54h12l9 2"/>')]),
10:("Mestres",[
 ("Esfera armilar",'<circle cx="32" cy="27" r="20"/><ellipse cx="32" cy="27" rx="20" ry="7"/><ellipse cx="32" cy="27" rx="8" ry="20"/><path d="M45 6L19 48M32 47v9M20 58h24"/>'),
 ("Livro e estrela",'<path d="M32 33c-6-5-15-6-26-5v26c11-1 20 0 26 5 6-5 15-6 26-5V28c-11-1-20 0-26 5zM32 33v26"/><path d="M32 4l3 7 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1z"/>'),
 ("Átomo",'<ellipse cx="32" cy="32" rx="27" ry="10"/><ellipse cx="32" cy="32" rx="27" ry="10" transform="rotate(60 32 32)"/><ellipse cx="32" cy="32" rx="27" ry="10" transform="rotate(120 32 32)"/><circle cx="32" cy="32" r="3" fill="#fff"/>')]),
}
if __name__=="__main__":
    W=1080;RH=262;T=150;H=T+RH*10+10
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Helvetica,Arial,Liberation Sans,sans-serif"><rect width="100%" height="100%" fill="#fff"/><text x="40" y="66" font-size="42" font-weight="700" fill="#111">Ícones: escolha uma letra por número</text><text x="40" y="110" font-size="26" fill="#555">Exemplo: 1A, 2C, 3B. O quadrado pequeno mostra o tamanho reduzido.</text>'
    for n,(t,ops) in O.items():
        y=T+(n-1)*RH
        s+=f'<path d="M40 {y}h1000" stroke="#ddd" stroke-width="2"/><text x="40" y="{y+38}" font-size="28" font-weight="700" fill="#111">{n}. {t}</text>'
        for i,(nm,p) in enumerate(ops):
            x=40+i*345;L="ABC"[i]
            for (xx,yy,q) in ((x,y+56,140),(x+152,y+148,48)):
                k=q*.68/64;m=q*.16
                s+=f'<rect x="{xx}" y="{yy}" width="{q}" height="{q}" fill="#b90000"/><g transform="translate({xx+m} {yy+m}) scale({k})" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">{p}</g>'
            s+=f'<text x="{x+152}" y="{y+104}" font-size="50" font-weight="700" fill="#b90000">{n}{L}</text><text x="{x}" y="{y+228}" font-size="24" fill="#333">{nm}</text>'
    open("opcoes.svg","w").write(s+"</svg>")
    subprocess.run(["rsvg-convert","opcoes.svg","-o","icones-opcoes.png"],check=True)
