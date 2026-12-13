"""Gera v1/mini/mini-mapa-v68.js a partir da v66 (13/12/2026, pedido do Alberto às 15h02).
Mudanças: mapa na largura da coluna de conteúdo (igual a .dw-cards), ficha sempre aberta e fixa
à direita (altura toda do mapa), sem o x de fechar, botão de tela cheia no canto da ficha;
no celular (mapa < 640 px) a ficha fica embaixo do mapa, na largura toda."""
import sys
src = open('v1/mini/mini-mapa-v66.js', encoding='utf8').read()
cut = src.find('\n', src.find('const CFG='))
head, code = src[:cut], src[cut:]

def rep(old, new, n=1):
    global code
    c = code.count(old)
    if c != n:
        sys.exit(f'esperava {n} ocorrência(s), achei {c}: {old[:80]}')
    code = code.replace(old, new)

# 1. só sangra de borda a borda no celular
rep("if(fig.classList.contains('wmm-cheia')||vw>1440){", "if(fig.classList.contains('wmm-cheia')||vw>600){")
# 1b. a moldura acompanha a sangria do mapa no celular
rep("box.classList.remove('wmm-sangra');return}", "box.classList.remove('wmm-sangra');lado(box);return}")
rep("box.style.width=vw+'px';box.classList.add('wmm-sangra')};", "box.style.width=vw+'px';box.classList.add('wmm-sangra');lado(box)};")
# 2. moldura da ficha criada junto com o mapa; posição conforme a largura
rep("const estreito=()=>box.classList.toggle('estreito',box.clientWidth<640);estreito();",
    "const estreito=()=>box.classList.toggle('estreito',box.clientWidth<640);if(!box.__fw){const fw=document.createElement('div');fw.className='wmm-fw';box.__fw=fw}estreito();lado(box);")
rep("const estreitoM=()=>box.classList.toggle('estreito',box.clientWidth<640);",
    "const estreitoM=()=>{const a=box.classList.contains('wmm-lat');box.classList.toggle('estreito',box.clientWidth<640);lado(box);if(a!==box.classList.contains('wmm-lat')) setTimeout(()=>map.resize(),0)};")
# 3. ficha e botão de tela cheia dentro da moldura
rep("M.box.appendChild(M.f);M.f.addEventListener('click'", "(M.box.__fw||M.box).appendChild(M.f);M.f.addEventListener('click'")
rep("fs.className='wmm-bt wmm-fs';box.appendChild(fs);", "fs.className='wmm-bt wmm-fs';(box.__fw||box).appendChild(fs);")
# 4. a ficha não fecha mais
rep("function fecha(M){if(!M.f||M.f.hidden) return;", "function fecha(M){if(M.box&&M.box.__fw) return;if(!M.f||M.f.hidden) return;")
# 5. abre sempre com uma ficha (também no celular)
rep("||(M.f&&!M.f.hidden)||matchMedia('(max-width:767px)').matches) return;", "||(M.f&&!M.f.hidden)) return;")
rep("setTimeout(()=>{if(M.mexeu) return;if(reduz){map.jumpTo(loc);autoSel()}else{map.once('moveend',()=>setTimeout(autoSel,150));",
    "const garante=()=>{if(M.f&&!M.f.hidden) return;try{if(S.cit&&S.cit.length) abreC(M,0,false);else if(S.pts&&S.pts.length) abre(M,S.alvo&&S.alvo.i!=null?S.alvo.i:0,false)}catch(e){}};\n    setTimeout(()=>{if(M.mexeu){garante();return}if(reduz){map.jumpTo(loc);autoSel();garante()}else{map.once('moveend',()=>setTimeout(()=>{autoSel();garante()},150));")
# 6. a ficha não cobre mais o mapa: margens normais ao voar
rep("fh=M.f?M.f.offsetHeight:0,fw=M.f?M.f.offsetWidth:0;", "fh=0,fw=0;", 2)
rep("right:fw+28}", "right:28}", 2)
# 7. se o mapa falhar, a moldura sai junto
rep("box.remove();const kk=M.fig.querySelector('.wmm-key')", "box.remove();if(box.__fw) box.__fw.remove();const kk=M.fig.querySelector('.wmm-key')")
# 8. largura da coluna de conteúdo
rep(".dw-fig-map.wmm-on{max-width:1100px!important;margin-left:auto;margin-right:auto}",
    ".dw-fig-map.wmm-on,.ds-fig-map.wmm-on{max-width:none!important;margin-left:auto;margin-right:auto}")
# 9. estilos novos
css = r"""
/* v68 (Alberto 13/12 15h02): ficha fixa à direita, altura toda, sem fechar; tela cheia no canto da ficha; no celular a ficha vai para baixo do mapa */
.wmm{--wf:clamp(280px,32%,380px)}
.wmm.wmm-lat .wmm-c{right:var(--wf)}
.wmm.wmm-lat .wmm-car{left:calc((100% - var(--wf))/2)}
.wmm.wmm-lat .wmm-vs{right:calc(var(--wf) + 12px)}
.wmm.wmm-lat .wmm-leg{max-width:calc(100% - var(--wf) - 30px)}
.wmm.wmm-lat .wmm-av{max-width:min(360px,calc(100% - var(--wf) - 90px))}
.wmm-fw{position:absolute;z-index:5;top:0;right:0;bottom:0;width:var(--wf);background:#11161d;border-top:4px solid #b90000;border-left:1px solid #1d2630;box-sizing:border-box}
.wmm-fw .wmm-f{position:absolute;inset:0;width:auto;max-height:none;box-shadow:none;border-top:0;animation:none}
.wmm-fw .wmm-f .x{display:none!important}
.wmm-fw .wmm-fs{position:absolute;right:8px;top:8px;z-index:6;background:rgba(10,14,19,.82)}
.wmm-fw .wmm-f .kk,.wmm-fw .wmm-f .fguia{padding-right:56px}
.wmm-fw.baixo{position:relative;top:auto;right:auto;bottom:auto;width:auto;border-left:0;border:1px solid #1d2630;border-top:4px solid #b90000;min-height:60px}
.wmm-fw.baixo .wmm-f{position:relative;inset:auto;overflow:visible}
.wmm-fw.baixo .wmm-f .nv{position:static}
.wmm-fw{container-type:inline-size}
.wmm-fw .wmm-f .nv span{overflow:hidden;text-overflow:ellipsis}
@container (max-width:350px){.wmm-fw .wmm-f .nv .tl{display:none}.wmm-fw .wmm-f .nv button{min-width:46px;justify-content:center}.wmm-fw .wmm-f .nv{gap:6px}}
.wmm-fw.baixo.sangra{border-left:0;border-right:0}
.wmm-cheia>.wmm-fw{flex:none;max-height:46vh;overflow:auto}
.wmm-cheia>.wmm-fw .wmm-f .nv{position:sticky}
"""
anchor = "@media (prefers-reduced-motion:reduce){.wmm-alvo i{animation:none;"
if code.count(anchor) != 1:
    sys.exit('âncora do CSS não encontrada')
code = code.replace(anchor, css.strip() + "\n" + anchor)
# 10. função que posiciona a moldura
code = code.replace("\nfunction fecha(M){", "\nfunction lado(box){const fw=box.__fw;if(!fw) return;const est=box.classList.contains('estreito');box.classList.toggle('wmm-lat',!est);if(!est){if(fw.parentNode!==box) box.appendChild(fw);fw.classList.remove('baixo')}else{if(box.nextSibling!==fw) box.after(fw);fw.classList.add('baixo')}const sg=est&&box.classList.contains('wmm-sangra');fw.classList.toggle('sangra',sg);fw.style.marginLeft=sg?box.style.marginLeft:'';fw.style.width=sg?box.style.width:''}\nfunction fecha(M){", 1)

head = head.replace('/* WAS · mini mapa interativo', '/* WAS · mini mapa interativo · v68 (13/12/2026): ficha fixa à direita, mapa na largura da coluna, tela cheia no canto da ficha. Baseado na v66.\n   ', 1)
open('v1/mini/mini-mapa-v68.js', 'w', encoding='utf8').write(head + code)
print('ok', len(head + code))
