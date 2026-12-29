"""Os 3 infográficos da reportagem "Física e matemática da viagem", desenhados aqui (SVG e HTML próprios). Cores e tamanhos em base.css (.wnfm-i). As contas estão em contas.py."""
from html import escape as E
from math import sin,cos,radians,sqrt,pi
L=['pt','en','es','fr']
def q(*a): return dict(zip(L,a))
FUNDO='#0b1020'; LA,AZ,VD,AM,CL='#ff9d8a','#8ecbff','#8fe3b0','#ffd166','#e8ecf4'
def moldura(i,k,t,s,corpo,nota,fontes,rf):
    fs='; '.join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(n,quote=False)}</a>' for n,u in fontes)
    return f'<figure class="wnfm-i" id="wnfm-{i}" role="group" aria-labelledby="wnfm-{i}-t"><p class="wnfm-ik">{E(k)}</p><h3 id="wnfm-{i}-t">{E(t,quote=False)}</h3><p class="wnfm-is">{E(s,quote=False)}</p>{corpo}<p class="wnfm-in">{E(nota,quote=False)}</p><div class="wnfm-ir"><details><summary>{rf}</summary>{fs}.</details><strong>World Adventure Society</strong></div></figure>'
K=q('Infográfico','Infographic','Infografía','Infographie'); RF=q('Fontes','Sources','Fuentes','Sources')
def P(x,y): return f'{x:.1f} {y:.1f}'
def num(n,x,y,c,r=25): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" stroke="{FUNDO}" stroke-width="3"/><text x="{x:.0f}" y="{y:.0f}" dy=".35em" text-anchor="middle">{n}</text>'
def linha(x1,y1,x2,y2,c,w=5,d=''): return f'<path d="M{P(x1,y1)}L{P(x2,y2)}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"{d}/>'
def seta(x1,y1,x2,y2,c,w=8,p=26):
    n=sqrt((x2-x1)**2+(y2-y1)**2); u,v=(x2-x1)/n,(y2-y1)/n; bx,by=x2-u*p,y2-v*p; h=p*.55
    return linha(x1,y1,bx,by,c,w)+f'<path d="M{P(x2,y2)}L{P(bx-v*h,by+u*h)}L{P(bx+v*h,by-u*h)}Z" fill="{c}"/>'
def lista(l,it): return '<ol class="wnfm-nu">'+''.join(f'<li><i style="background:{c}">{n}</i><div><b>{E(a[l],quote=False)}</b><span>{E(b[l],quote=False)}</span></div></li>' for n,c,a,b in it)+'</ol>'
def svg(h,alt,x,w=1000): return f'<svg class="wnfm-ch" viewBox="0 0 {w} {h}" role="img" aria-label="{E(alt)}"><rect width="{w}" height="{h}" fill="{FUNDO}"/>{x}</svg>'

# ---- 1. a sombra de Eratóstenes (ângulo aumentado para caber no desenho) ----
def cena_sombra():
    R=430; cx,cy=345,585; t=radians(24); pt=lambda a,r:(cx-r*sin(a),cy-r*cos(a))
    sx,sy=pt(0,R); ax,ay=pt(t,R); tx,ty=pt(t,R+95)              # Siena, Alexandria, ponta da vareta
    gx=tx; gy=cy-sqrt(R*R-(gx-cx)**2)                              # onde o raio que passa pela ponta toca o chão
    x=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#2b5788"/>'
    x+=f'<path d="M{P(cx,cy)}L{P(sx,sy)}A{R} {R} 0 0 0 {P(ax,ay)}Z" fill="#4377b0"/>'
    for xx in (60,520,650): x+=seta(xx,22,xx,120,AM,5,20)
    x+=seta(sx,22,sx,sy-2,AM,5,20)+seta(tx,22,gx,gy-1,AM,5,20)
    x+=linha(cx,cy,sx,sy,CL,4,' stroke-dasharray="3 12"')+linha(cx,cy,ax,ay,CL,4,' stroke-dasharray="3 12"')
    x+=f'<path d="M{P(*pt(t,R-8))}A{R-8} {R-8} 0 0 0 {P(gx,gy+9)}" stroke="#04060b" stroke-width="16" fill="none"/>'
    x+=linha(ax,ay,tx,ty,CL,9)+f'<path d="M{P(ax,ay)}A{R} {R} 0 0 1 {P(sx,sy)}" stroke="{VD}" stroke-width="9" fill="none"/>'
    r=66; x+=f'<path d="M{P(tx,ty+r)}A{r} {r} 0 0 0 {P(tx+r*sin(t),ty+r*cos(t))}" stroke="{LA}" stroke-width="7" fill="none"/>'
    r=150; x+=f'<path d="M{P(cx,cy-r)}A{r} {r} 0 0 0 {P(cx-r*sin(t),cy-r*cos(t))}" stroke="{LA}" stroke-width="7" fill="none"/>'
    m=pt(t/2,R-48)
    x+=num(1,sx+52,sy+34,CL)+num(2,ax-62,ay+62,CL)+num(3,tx+50,ty+34,LA)+num(3,cx-12,cy-206,LA)+num(4,m[0]+8,m[1],VD)
    # as 50 fatias
    X,Y,r=878,410,100; f=lambda i,rr:(X+rr*sin(2*pi*i/50),Y-rr*cos(2*pi*i/50))
    x+=f'<circle cx="{X}" cy="{Y}" r="{r+16}" fill="{FUNDO}"/><circle cx="{X}" cy="{Y}" r="{r}" fill="#1c3454"/>'
    a,b=f(0,r),f(1,r); x+=f'<path d="M{X} {Y}L{P(*a)}A{r} {r} 0 0 1 {P(*b)}Z" fill="{VD}"/>'
    x+='<path d="'+''.join(f'M{P(*f(i,r-22))}L{P(*f(i,r))}' for i in range(50))+f'" stroke="{CL}" stroke-width="2.5"/><circle cx="{X}" cy="{Y}" r="{r}" fill="none" stroke="{CL}" stroke-width="3"/>'
    return x+num(5,X,Y-r-34,VD)
SOMBRA=[(1,CL,q('Siena (Assuã)','Syene (Aswan)','Siena (Asuán)','Syène (Assouan)'),q('Ao meio-dia do solstício de verão, o Sol fica no alto. Sem sombra.','At noon on the summer solstice the Sun is overhead. No shadow.','Al mediodía del solsticio de verano, el Sol está en lo alto. Sin sombra.','À midi, au solstice d’été, le Soleil est au zénith. Pas d’ombre.')),
(2,CL,q('Alexandria','Alexandria','Alejandría','Alexandrie'),q('Na mesma hora, a vareta em pé faz uma sombra curta.','At the same hour, an upright stick casts a short shadow.','A la misma hora, la vara de pie da una sombra corta.','À la même heure, le bâton droit fait une ombre courte.')),
(3,LA,q('Dois ângulos iguais','Two equal angles','Dos ángulos iguales','Deux angles égaux'),q('O ângulo da sombra é o mesmo que separa as cidades no centro da Terra: 7,2 graus.','The angle of the shadow is the same one that separates the cities at the centre of the Earth: 7.2 degrees.','El ángulo de la sombra es el mismo que separa las ciudades en el centro de la Tierra: 7,2 grados.','L’angle de l’ombre est le même que celui qui sépare les villes au centre de la Terre : 7,2 degrés.')),
(4,VD,q('A distância','The distance','La distancia','La distance'),q('De Siena a Alexandria: 5.000 estádios.','From Syene to Alexandria: 5,000 stadia.','De Siena a Alejandría: 5000 estadios.','De Syène à Alexandrie : 5 000 stades.')),
(5,VD,q('Uma fatia de 50','One slice in 50','Una porción de 50','Une part sur 50'),q('7,2 graus cabem 50 vezes no círculo de 360.','7.2 degrees fits 50 times into a circle of 360.','7,2 grados caben 50 veces en el círculo de 360.','7,2 degrés entrent 50 fois dans le cercle de 360.'))]
def sombra(l,fo):
    x=svg(600,q('Desenho: raios de Sol paralelos chegam a duas cidades numa Terra redonda. A explicação está na lista abaixo.','Drawing: parallel rays of sunlight reach two cities on a round Earth. The explanation is in the list below.','Dibujo: rayos de Sol paralelos llegan a dos ciudades en una Tierra redonda. La explicación está en la lista de abajo.','Dessin : des rayons de Soleil parallèles atteignent deux villes sur une Terre ronde. L’explication est dans la liste ci-dessous.')[l],cena_sombra())
    x+=lista(l,SOMBRA)+f'<p class="wnfm-ig">{q("50 × 5.000 = 250.000 estádios","50 × 5,000 = 250,000 stadia","50 × 5000 = 250 000 estadios","50 × 5 000 = 250 000 stades")[l]}</p>'
    return moldura('sombra',K[l],q('Como medir a Terra com uma sombra','How to measure the Earth with a shadow','Cómo medir la Tierra con una sombra','Comment mesurer la Terre avec une ombre')[l],q('Um ângulo, uma distância e uma multiplicação.','One angle, one distance and one multiplication.','Un ángulo, una distancia y una multiplicación.','Un angle, une distance et une multiplication.')[l],x,
      q('Fora de escala: no desenho, o ângulo aparece com 24 graus, para dar para ver.','Not to scale: in the drawing the angle is 24 degrees, so that it can be seen.','Fuera de escala: en el dibujo, el ángulo aparece con 24 grados, para que se vea.','Pas à l’échelle : sur le dessin, l’angle est de 24 degrés, pour qu’on le voie.')[l],[fo[i] for i in('aps','walkup')],RF[l])

# ---- 2. as forças no barco à vela, visto de cima ----
def cena_vela():
    c=sqrt(.5); h=(c,-c); s=(c,c); O=(330,330); p=lambda a,b:(O[0]+h[0]*a+s[0]*b,O[1]+h[1]*a+s[1]*b)  # a = para a frente, b = para sotavento
    x='<rect width="1000" height="600" fill="#12304f"/>'
    for xx in (70,170,400,630): x+=seta(xx,24,xx,120,CL,6,22)
    P0=lambda a,b:P(*p(a,b))
    x+=f'<path d="M{P0(170,0)}C{P0(110,52)} {P0(-40,62)} {P0(-140,40)}L{P0(-140,-40)}C{P0(-40,-62)} {P0(110,-52)} {P0(170,0)}Z" fill="#c9a06a" stroke="#7d5a30" stroke-width="5"/>'
    x+=linha(*p(-70,0),*p(60,0),'#5b8fd0',13)
    m=p(80,0); t=radians(20); k=lambda d,b:p(80-d*cos(t)-b*sin(t),d*sin(t)-b*cos(t)*-1)
    e=k(215,0); q1=k(95,38); x+=f'<path d="M{P(*m)}Q{P(*q1)} {P(*e)}" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="{m[0]:.0f}" cy="{m[1]:.0f}" r="9" fill="#5b3b1a"/>'
    F=(68,187); a=p(0,0)
    x+=seta(*p(8,46),*p(8+F[0],46+F[1]),LA,11,32)+seta(*p(0,-20),*p(0,-20-F[1]),AZ,11,32)+seta(*p(176,0),*p(176+F[0]*1.5,0),VD,13,36)
    # zigue-zague
    x+=f'<path d="M690 0V600" stroke="{CL}" stroke-width="2" stroke-dasharray="4 12"/>'
    z=[(820,560),(920,460),(740,280),(880,140),(840,100)]; x+=f'<path d="M'+'L'.join(P(*i) for i in z)+f'" stroke="{AM}" stroke-width="8" fill="none" stroke-linejoin="round" stroke-dasharray="2 16" stroke-linecap="round"/>'+f'<circle cx="840" cy="70" r="16" fill="none" stroke="{AM}" stroke-width="6"/><circle cx="840" cy="70" r="5" fill="{AM}"/>'
    x+=seta(955,24,955,110,CL,6,22)
    n1=p(8+F[0]+4,46+F[1]+42); n2=p(0,-20-F[1]-36); n3=p(176+F[0]*1.5+36,0)
    return x+num(1,120,72,CL)+num(2,*n1,LA)+num(3,*n2,AZ)+num(4,*n3,VD)+num(5,800,400,AM)
VELA=[(1,CL,q('O vento','The wind','El viento','Le vent'),q('Vem de cima, no desenho. O barco aponta a uns 45 graus dele.','It comes from the top of the drawing. The boat points about 45 degrees away from it.','Viene de arriba, en el dibujo. El barco apunta a unos 45 grados de él.','Il vient du haut du dessin. Le bateau pointe à environ 45 degrés de lui.')),
(2,LA,q('A força na vela','The force on the sail','La fuerza en la vela','La force sur la voile'),q('A vela desvia o ar, e o ar a empurra: muito para o lado, um pouco para a frente.','The sail turns the air aside, and the air pushes it: a lot sideways, a little forward.','La vela desvía el aire, y el aire la empuja: mucho de lado, un poco hacia delante.','La voile dévie l’air, et l’air la pousse : beaucoup de côté, un peu vers l’avant.')),
(3,AZ,q('A força na quilha','The force on the keel','La fuerza en la quilla','La force sur la quille'),q('Debaixo da água, a lâmina resiste e devolve o empurrão de lado.','Under the water, the blade resists and pushes back sideways.','Bajo el agua, la lámina resiste y devuelve el empujón de lado.','Sous l’eau, la lame résiste et rend la poussée de côté.')),
(4,VD,q('O que sobra','What is left','Lo que queda','Ce qui reste'),q('As forças de lado se cancelam. O barco vai para a frente.','The sideways forces cancel out. The boat goes forward.','Las fuerzas laterales se anulan. El barco va hacia delante.','Les forces latérales s’annulent. Le bateau avance.')),
(5,AM,q('O zigue-zague','The zigzag','El zigzag','Le zigzag'),q('Para chegar a um ponto de onde vem o vento, o barco muda de lado várias vezes.','To reach a point the wind is blowing from, the boat changes side several times.','Para llegar a un punto de donde viene el viento, el barco cambia de lado varias veces.','Pour atteindre un point d’où vient le vent, le bateau change de côté plusieurs fois.'))]
def vela(l,fo):
    x=svg(600,q('Desenho de um barco à vela visto de cima, com setas para o vento e as forças. A explicação está na lista abaixo.','Drawing of a sailing boat seen from above, with arrows for the wind and the forces. The explanation is in the list below.','Dibujo de un velero visto desde arriba, con flechas para el viento y las fuerzas. La explicación está en la lista de abajo.','Dessin d’un voilier vu d’en haut, avec des flèches pour le vent et les forces. L’explication est dans la liste ci-dessous.')[l],cena_vela())+lista(l,VELA)
    return moldura('vela',K[l],q('Por que a vela leva o barco contra o vento','Why a sail takes a boat against the wind','Por qué la vela lleva el barco contra el viento','Pourquoi la voile mène le bateau contre le vent')[l],q('Um barco visto de cima. Duas forças de lado se anulam, e sobra a que puxa para a frente.','A boat seen from above. Two sideways forces cancel out, and the one that pulls forward is left.','Un barco visto desde arriba. Dos fuerzas laterales se anulan, y queda la que tira hacia delante.','Un bateau vu d’en haut. Deux forces latérales s’annulent, et il reste celle qui tire vers l’avant.')[l],x,
      q('Desenho simplificado, para um barco que já não ganha velocidade de lado. A água também freia o casco, e o tamanho das setas é só para dar ideia.','Simplified drawing, for a boat that is no longer picking up speed sideways. The water also slows the hull, and the length of the arrows is only a guide.','Dibujo simplificado, para un barco que ya no gana velocidad de lado. El agua también frena el casco, y el tamaño de las flechas es solo orientativo.','Dessin simplifié, pour un bateau qui n’accélère plus de côté. L’eau freine aussi la coque, et la longueur des flèches n’est qu’indicative.')[l],[fo[i] for i in('unsw','aipsail')],RF[l])

# ---- 3. pressão, do fundo do mar à estratosfera (altura em escala; a largura não) ----
def cena_pressao():
    S=26; Z=lambda km:492-km*S   # 26 px por km; nível do mar em y=492
    x=f'<rect width="600" height="{Z(0)}" fill="#1a3a63"/><rect width="600" height="{Z(11)}" fill="#0d1c38"/>'
    x+=f'<path d="M0 {Z(0)}L70 {Z(1.2)}L130 {Z(4.298)}L175 {Z(2.2)}L225 {Z(5)}L300 {Z(8.849)}L352 {Z(5.6)}L400 {Z(3)}L440 {Z(0)}Z" fill="#6d7686"/><path d="M300 {Z(8.849)}L352 {Z(5.6)}L322 {Z(6.6)}L300 {Z(5.9)}L280 {Z(6.8)}L262 {Z(6.9)}Z" fill="#eef2f7"/>'
    x+=f'<rect y="{Z(0)}" width="600" height="{Z(-12.2)-Z(0)}" fill="#0e4a73"/><rect y="{Z(-4)}" width="600" height="{Z(-12.2)-Z(-4)}" fill="#08304f"/>'
    x+=f'<path d="M0 {Z(0)}V{Z(-12.2)}H600V{Z(-4)}L520 {Z(-4.1)}L470 {Z(-6)}L432 {Z(-10.916)}L418 {Z(-10.916)}L380 {Z(-5.5)}L300 {Z(-4)}L120 {Z(-4)}L60 {Z(-.3)}Z" fill="#3b3226"/><path d="M0 {Z(0)}H600" stroke="{CL}" stroke-width="3"/>'
    x+=f'<circle cx="470" cy="{Z(15.781)-34:.0f}" r="24" fill="{AM}"/><path d="M455 {Z(15.781)-14:.0f}L466 {Z(15.781)-4:.0f}M485 {Z(15.781)-14:.0f}L474 {Z(15.781)-4:.0f}" stroke="{CL}" stroke-width="3"/><circle cx="470" cy="{Z(15.781):.0f}" r="8" fill="{CL}"/>'
    x+=f'<rect x="408" y="{Z(-10.916)-22:.0f}" width="34" height="13" rx="6" fill="{CL}"/><circle cx="425" cy="{Z(-10.916)-6:.0f}" r="6" fill="{CL}"/>'
    lead=lambda xx,y,x2,y2,c:linha(xx,y,x2,y2,c,3)
    x+=lead(480,Z(15.781),540,Z(15.781),AM)+lead(300,Z(8.849),362,Z(8.849)-24,CL)+lead(130,Z(4.298),92,Z(4.298)-30,CL)
    return x+num(1,552,Z(15.781),AM,23)+num(2,378,Z(8.849)-30,CL,23)+num(3,80,Z(4.298)-46,CL,23)+num(4,540,Z(0)-30,VD,23)+num(5,200,Z(-4)-32,AZ,23)+num(6,520,Z(-10.916)+4,LA,23)
PRES=[(1,AM,q('Balão de Piccard, 1931','Piccard’s balloon, 1931','Globo de Piccard, 1931','Ballon de Piccard, 1931'),('15.781 m','15,781 m','15 781 m','15 781 m'),('0,1','0.1','0,1','0,1')),
(2,CL,q('Topo do Everest','Top of Everest','Cima del Everest','Sommet de l’Everest'),('8.849 m','8,849 m','8849 m','8 849 m'),('0,33','0.33','0,33','0,33')),
(3,CL,q('Pikes Peak, Colorado','Pikes Peak, Colorado','Pikes Peak, Colorado','Pikes Peak, Colorado'),('4.298 m','4,298 m','4298 m','4 298 m'),('0,6','0.6','0,6','0,6')),
(4,VD,q('Nível do mar','Sea level','Nivel del mar','Niveau de la mer'),('0 m',)*4,('1',)*4),
(5,AZ,q('Fundo médio do Pacífico','Average floor of the Pacific','Fondo medio del Pacífico','Fond moyen du Pacifique'),('4.000 m abaixo','4,000 m down','4000 m abajo','4 000 m sous l’eau'),('400',)*4),
(6,LA,q('Trieste, nas Marianas, 1960','Trieste, Mariana Trench, 1960','Trieste, en las Marianas, 1960','Trieste, aux Mariannes, 1960'),('10.916 m abaixo','10,916 m down','10 916 m abajo','10 916 m sous l’eau'),('1.100','1,100','1100','1 100'))]

def pressao(l,fo):
    i=L.index(l); um=lambda v:v in('1','0,1','0.1','0,33','0.33','0,6','0.6')
    li=''.join(f'<li><i style="background:{c}">{n}</i><div><b>{E(a[l],quote=False)}</b><span>{h[i]}</span></div><em>{v[i]}<small>{q("atmosfera","atmosphere","atmósfera","atmosphère")[l] if um(v[i]) else q("atmosferas","atmospheres","atmósferas","atmosphères")[l]}</small></em></li>' for n,c,a,h,v in PRES)
    x='<div class="wnfm-pr">'+svg(809,q('Corte da Terra em escala de altura: balão, Everest, Pikes Peak, mar e fossa das Marianas. Os valores estão na lista.','Cross-section to vertical scale: balloon, Everest, Pikes Peak, sea and Mariana Trench. The values are in the list.','Corte de la Tierra a escala de altura: globo, Everest, Pikes Peak, mar y fosa de las Marianas. Los valores están en la lista.','Coupe de la Terre à l’échelle des hauteurs : ballon, Everest, Pikes Peak, mer et fosse des Mariannes. Les valeurs sont dans la liste.')[l],cena_pressao(),600)+f'<ol class="wnfm-nu">{li}</ol></div>'
    return moldura('pressao',K[l],q('Do fundo do mar à estratosfera','From the sea floor to the stratosphere','Del fondo del mar a la estratosfera','Du fond de la mer à la stratosphère')[l],q('Quanto o ar e a água apertam. Uma atmosfera é a pressão do ar ao nível do mar. Bastam 10 metros de água para somar outra.','How hard air and water press. One atmosphere is the pressure of the air at sea level. It takes only 10 metres of water to add another.','Cuánto aprietan el aire y el agua. Una atmósfera es la presión del aire al nivel del mar. Bastan 10 metros de agua para sumar otra.','À quel point l’air et l’eau appuient. Une atmosphère, c’est la pression de l’air au niveau de la mer. Il suffit de 10 mètres d’eau pour en ajouter une.')[l],x,
      q('Alturas em escala; larguras, não. O valor do Everest foi medido em 1981. Os outros são contas nossas, com a atmosfera padrão e a fórmula da Unesco para a água do mar. No fundo das Marianas, muitas páginas dão 1.071 atmosferas; a nossa conta dá 1.112.','Heights are to scale; widths are not. The Everest value was measured in 1981. The others are our own sums, using the standard atmosphere and the Unesco formula for sea water. For the bottom of the Mariana Trench many pages give 1,071 atmospheres; our sum gives 1,112.','Alturas a escala; anchuras, no. El valor del Everest se midió en 1981. Los otros son cuentas nuestras, con la atmósfera estándar y la fórmula de la Unesco para el agua de mar. Para el fondo de las Marianas, muchas páginas dan 1071 atmósferas; nuestra cuenta da 1112.','Hauteurs à l’échelle, pas les largeurs. La valeur de l’Everest a été mesurée en 1981. Les autres sont nos propres calculs, avec l’atmosphère standard et la formule de l’Unesco pour l’eau de mer. Pour le fond des Mariannes, beaucoup de pages donnent 1 071 atmosphères ; notre calcul donne 1 112.')[l],[fo[i] for i in('pizzo','navy','fai','fitz','wadeep')],RF[l])
