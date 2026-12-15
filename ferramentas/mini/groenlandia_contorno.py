# Contorno do Parque Nacional do Nordeste da Groenlândia, tirado do mapa WAS antigo (groenlandia-mapa-was.svg, caminho verde,
# dados OpenStreetMap). Pixel -> km por ajuste afim com os 7 círculos dos lugares; km -> lon/lat pela projeção de Lambert
# azimutal (30° O, 77° N) já usada nos pontos. Saída: lista [lon,lat] para cfg.ar.
import re, math, numpy as np
D = open(__file__.replace('groenlandia_contorno.py', 'groenlandia_contorno.txt')).read()
PX = [(693.5,1158.5),(645.4,1037),(711.6,851.1),(706.7,639.1),(652.1,231.9),(456.4,75.2)]
KM = [(298.13,-703.21),(206.14,-519.63),(292.99,-275.84),(286.52,2.11),(214.96,535.97),(-41.55,741.34)]
A = np.array([[x,y,1] for x,y in PX]); B = np.array(KM)
T, res, *_ = np.linalg.lstsq(A, B, rcond=None)
def inv(x, y, l0=-30.0, p0=77.0, R=6371.0):
    rho = math.hypot(x, y); c = 2*math.asin(rho/(2*R)); f0 = math.radians(p0)
    lat = math.asin(math.cos(c)*math.sin(f0) + y*math.sin(c)*math.cos(f0)/rho)
    lon = math.radians(l0) + math.atan2(x*math.sin(c), rho*math.cos(f0)*math.cos(c) - y*math.sin(f0)*math.sin(c))
    return [round(math.degrees(lon), 3), round(math.degrees(lat), 3)]
pts = [tuple(map(float, m)) for m in re.findall(r'([\d.]+),([\d.]+)', D)]
ERRO = float(np.abs(A@T - B).max())
CONTORNO = [inv(*(np.array([x, y, 1])@T)) for x, y in pts]
CONTORNO.append(CONTORNO[0])
if __name__ == '__main__': print('erro km', round(ERRO, 1)); print(len(CONTORNO), CONTORNO[:5])
