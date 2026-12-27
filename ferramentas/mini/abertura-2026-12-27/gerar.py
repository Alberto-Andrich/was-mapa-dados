#!/usr/bin/env python3
"""Mini-mapas: a abertura não é mais interrompida (27/12/2026).
Causa: o mapa abre no mundo inteiro, espera 1,3 s e aproxima. Rolar a página com a roda, o trackpad ou o dedo por cima
dele contava como "mexeu", e o globo ficava pequeno e parado. Outra mudança (tamanho, zoom mínimo) também cortava o voo.
Agora, até o fim da abertura, a roda e um dedo rolam a página; se algo cortar o voo, ele continua. Botões e pinça valem na hora."""
import sys,hashlib,base64
D='v1/mini/'
PARES=[('mini-mapa-v148.js','mini-mapa-v149.js'),('mini-mapa-destinos-v92.js','mini-mapa-destinos-v93.js'),
       ('mini-mapa-aventureiros-v8.js','mini-mapa-aventureiros-v9.js'),('mini-mapa-reportagens-v7.js','mini-mapa-reportagens-v8.js'),
       ('mini-mapa-expedicoes-v1.js','mini-mapa-expedicoes-v2.js')]
A1="map.touchZoomRotate.disableRotation();map.scrollZoom.setWheelZoomRate(1/300);"
N1=A1+"""
  // 27/12/2026 (Alberto: o globo ficou pequeno e parado): até o fim da abertura, a roda e um dedo rolam a página, não mexem no mapa
  M.abre=1;map.scrollZoom.disable();map.dragPan.disable();
  let ur=0;box.addEventListener('wheel',()=>{ur=Date.now()},{passive:true,capture:true});
  M.fimAb=()=>{if(!M.abre) return;M.abre=0;try{map.dragPan.enable()}catch(e){}const lib=()=>{const f=Date.now()-ur;if(f<350){setTimeout(lib,360-f);return}try{map.scrollZoom.enable()}catch(e){}};lib()};"""
A2="setTimeout(()=>{if(M.mexeu){garante();return}if(reduz){map.jumpTo(loc);autoSel();garante()}else{map.once('moveend',()=>setTimeout(()=>{autoSel();garante()},150));map.flyTo(Object.assign({},loc,{duration:3200,essential:true,curve:1.3}))}},reduz?0:1300);"
N2="""setTimeout(()=>M.fimAb&&M.fimAb(),12000);
    let nv=0;const alvoZ=()=>Math.max(map.getMinZoom(),Math.min(map.getMaxZoom(),loc.zoom));
    const fecha=()=>setTimeout(()=>{autoSel();garante();if(M.fimAb) M.fimAb()},150);
    const voa=ms=>{map.once('moveend',chega);map.flyTo(Object.assign({},loc,{duration:ms,essential:true,curve:1.3}))};
    const chega=()=>{if(M.mexeu||Math.abs(map.getZoom()-alvoZ())<0.12||nv>=3){fecha();return}nv++;setTimeout(()=>{if(M.mexeu){fecha();return}if(nv<3) voa(1600);else{map.jumpTo(loc);fecha()}},120)};
    setTimeout(()=>{if(M.mexeu){garante();if(M.fimAb) M.fimAb();return}if(reduz){map.jumpTo(loc);autoSel();garante();if(M.fimAb) M.fimAb()}else voa(3200)},reduz?0:1300);"""
def novo(a,b):
    s=open(D+a,encoding='utf-8',errors='surrogateescape').read()
    for x in (A1,A2):
        if s.count(x)!=1: sys.exit(f'{a}: trecho {s.count(x)} vezes: {x[:50]}')
    cab=f'/* {b[:-3]} (27/12/2026): = {a[:-3]} + a abertura não para mais no meio quando a página é rolada por cima do mapa. O resto idêntico. Gerador: ferramentas/mini/abertura-2026-12-27/gerar.py. Desfazer: voltar para {a}. */\n'
    n=cab+s.replace(A1,N1).replace(A2,N2)
    assert n[len(cab):].replace(N1,A1).replace(N2,A2)==s
    return n
if __name__=='__main__':
    for a,b in PARES:
        n=novo(a,b); open(D+b,'w',encoding='utf-8',errors='surrogateescape').write(n)
        print(b,len(n),'sha384-'+base64.b64encode(hashlib.sha384(open(D+b,'rb').read()).digest()).decode())
