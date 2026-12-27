"""Rotas do mapa completo de Leonardo Papini (26/12/2026): python3 -B rotas_viagens.py -> rotas-viagens.json {chave: [[lng,lat],...]}.
Usa o mesmo cálculo de rota_mar.py (caminho mais curto na água, no mar do próprio mapa). As paradas têm fonte ou são relato dele; o caminho entre elas é APROXIMADO.
Fora do mar, só por água: canal do Panamá e Lagoa dos Patos. A moto (Atibaia-Uyuni) é por terra, em linha de ligação: o caminho não é conhecido.
Depois do antimeridiano a longitude continua para oeste (menor que -180), como nos mapas de Belov."""
import json, math, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import rota_mar as r
LAG = [(-52.10, -32.17), (-52.06, -32.02), (-51.98, -31.80), (-51.62, -31.42), (-51.28, -30.95), (-51.12, -30.55), (-51.05, -30.33), (-51.20, -30.20), (-51.25, -30.04)]  # barra do Rio Grande -> Porto Alegre, pela lagoa
def perto(x, y, ps, d): return any(math.hypot(x - a, y - b) < d for a, b in ps)
def denso(ps): return [(a[0] + (b[0] - a[0]) * i / 20, a[1] + (b[1] - a[1]) * i / 20) for a, b in zip(ps, ps[1:]) for i in range(21)]
LD = denso(LAG)
def terra(c, livre=()):  # pontos em terra na curva desenhada, fora as exceções e as pontas nos portos
    return [p for p in r.terra(c) if not perto(*p, LD, .22) and not perto(*p, livre, .30)]
def trecho(vias, cx, longe=100, folga=.12, livre=()):
    cru = r.caminho(vias, cx, longe); ig = [vias[0], vias[-1]] + list(livre)
    for w in (30, 15, 8, 4, 2, 0):
        c = r.media(cru, w) if w else cru
        if not terra(c, ig): break
    e = r.enxuga(c, [vias[0], vias[-1]], folga)
    while terra(r.suave(e), ig) and folga > .003: folga /= 2; e = r.enxuga(c, [vias[0], vias[-1]], folga)
    t = terra(r.suave(e), ig); print('  ', vias[0], '->', vias[-1], len(e), 'pontos, em terra:', len(t), t[:4]); global RUIM; RUIM += len(t)
    e[0] = list(vias[0]); e[-1] = list(vias[-1]); return e
RUIM = 0
def junta(*ts):
    o = []
    for t in ts: o += [list(p) for p in (t if not o or math.hypot(o[-1][0] - t[0][0], o[-1][1] - t[0][1]) > .3 else t[1:])]
    return o
def oeste(t): return [[x - 360, y] for x, y in t]
SSA = (-38.53, -13.0); NAT = (-35.17, -5.76); GND = (-61.80, 12.02); COL = (-79.92, 9.42); PAN = (-79.53, 8.86); COCO = (-87.03, 5.58); GAL = (-90.31, -0.78); NUK = (-140.10, -8.95); HNL = (-157.88, 21.27); SEW = (-149.40, 60.05); SIT = (-135.42, 57.0)
MEX = (-110.2, 22.7); MAJ = (171.2, 7.0); PAK = (157.81, 7.12); LAM = (146.35, 7.42); DIL = (125.57, -8.52); BAL = (115.25, -8.78); DUR = (31.10, -29.87); MOS = (22.16, -34.2); CPT = (18.40, -33.88)
USH = (-68.28, -54.85); HOR = (-67.25, -56.15); MEL = (-62.98, -64.30); LOC = (-63.52, -64.80); VER = (-64.30, -65.24); PWI = (-67.62, -54.93); ILH = (-45.40, -23.83); RIO = (-43.15, -23.0); PTY = (-44.64, -23.18)
VIX = (-40.22, -20.36); TRI = (-29.36, -20.50); MDP = (-57.48, -38.04); ITJ = (-48.61, -26.90); BAR = LAG[0]
ATL = r.ATL; PAC = (-180, -75, -16, 66, .1, .1); SUL = (-70, -28, -57, -10, .1, .1); COSTA = (-60, -38, -40, -10, .06, .06); ANT = (-72, -58, -66.5, -54, .04, .02); IND = (28, 126, -42, 0, .1, .1); AFS = (-45, 34, -42, -8, .12, .12); MIC = (112, 180, -13, 18, .1, .1); BEA = (-72, -58, -57.5, -50, .02, .02)
if __name__ != '__main__': trecho = junta = oeste = lambda *a, **k: []  # importado: só as funções de conferência
R = {}
print('volta'); R['volta'] = junta(trecho([SSA, NAT], ATL, 90), trecho([NAT, (-50, 6), GND], ATL, 120), trecho([GND, (-70, 13.6), COL], ATL, 90), [COL, (-79.75, 9.18), PAN], trecho([PAN, (-79.6, 7.3), COCO], PAC, 90, .1), trecho([COCO, GAL], PAC, 60, .1), trecho([GAL, NUK], PAC, 150, .2), trecho([NUK, HNL], PAC, 150, .2), trecho([HNL, (-151, 45), SEW], PAC, 90, .1), trecho([SEW, (-146, 58.3), SIT], PAC, 60, .08), trecho([SIT, (-137.5, 50), (-126, 36), MEX], PAC, 160, .15), trecho([MEX, (-130, 21), HNL], PAC, 150, .2), trecho([HNL, (-170, 15), (-179.9, 10.5)], PAC, 120, .2),
    oeste(trecho([(179.9, 10.5), MAJ], MIC, 60, .1)), oeste(trecho([MAJ, PAK], MIC, 60, .1)), oeste(trecho([PAK, LAM], MIC, 50, .1)), oeste(trecho([LAM, (131, 3.5), DIL], MIC, 60, .06)), oeste(trecho([DIL, (120, -9.9), BAL], IND, 40, .05)), oeste(trecho([BAL, (100, -15), (60, -26), DUR], IND, 150, .2)), oeste(trecho([DUR, MOS], AFS, 60, .08)), oeste(trecho([MOS, (19, -35.3), CPT], AFS, 60, .08)), oeste(trecho([CPT, (0, -26), (-28, -18), SSA], AFS, 150, .2)))
print('antartica'); R['antartica'] = junta(trecho([USH, (-66.6, -55.05), (-66.55, -55.6), HOR], BEA, 6, .02, [(-67.6, -54.9)]), trecho([HOR, MEL], ANT, 30, .05), trecho([MEL, LOC], ANT, 6, .02, [(-63.3, -64.6)]), trecho([LOC, VER], ANT, 6, .02, [(-64, -65)]), trecho([VER, (-66.2, -64.6), (-66.2, -57), (-66.5, -55.5), (-66.6, -55.05), USH], ANT, 20, .03, [(-67.6, -54.9), (-66.9, -55)]))
print('williams'); R['williams'] = junta(trecho([PWI, (-66.6, -55.05), (-64.6, -55.1), (-62, -50)], BEA, 6, .03, [(-67.2, -54.95)]), trecho([(-62, -50), (-50, -35), (-46, -26), ILH], SUL, 100, .15), trecho([ILH, RIO], COSTA, 25, .06), trecho([RIO, (-41.2, -23.6), (-38.2, -18.5), SSA], SUL, 60, .1))
print('trindade'); R['trindade'] = trecho([VIX, TRI], SUL, 40, .1)
print('mardelplata'); R['mardelplata'] = junta(trecho([MDP, (-53.6, -35.4), BAR], COSTA, 50, .08), [list(p) for p in LAG])
print('entregas'); R['entregas'] = junta([list(p) for p in LAG[::-1]], trecho([BAR, (-48.2, -28.4), (-45.6, -24.4), PTY], COSTA, 45, .06, [(-44.6, -23.25)]))
print('trimara'); R['trimara'] = junta(trecho([LAG[1], BAR, (-51.3, -32.6), (-48.0, -28.5), ITJ], COSTA, 25, .05), trecho([ITJ, (-45.9, -24.5), PTY], COSTA, 25, .05, [(-44.6, -23.25)]))
R['moto'] = [[-46.55, -23.12], [-57.03, -21.9], [-67.5, -20.2]]  # só ligação reta: o caminho não é conhecido
if __name__ == '__main__':
    for k in R: R[k] = [[round(x, 3), round(y, 3)] for x, y in R[k]]; print(k, len(R[k]))
    json.dump(R, open(os.path.join(AQ, 'rotas-viagens.json'), 'w')); print('EM TERRA:', RUIM)
