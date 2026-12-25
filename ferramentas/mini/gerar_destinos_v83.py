"""mini-mapa-destinos-v83 (24/12/2026) = destinos-v82 + mapa reserva honesto. Mais nada muda.
Nos guias novos a imagem reserva da figura do mapa é a FOTO da capa, com alt de mapa. A v83:
1. nunca mostra essa foto, nem enquanto o mapa carrega (e o navegador nem a baixa, se ainda não baixou);
2. se o mapa não abrir (sem WebGL, sem MapLibre, dados fora do ar), põe uma caixa com o aviso e o botão do Mapa da aventura, nas 4 línguas, claro e escuro;
3. sem WebGL, nem baixa o MapLibre.
Figura cuja reserva é mapa de verdade (svg ou "mapa"/"map" no nome) continua mostrando esse mapa. A imagem neutra dos guias futuros (reserva-*.svg) conta como não mapa.
Uso, na raiz: python3 -B ferramentas/mini/gerar_destinos_v83.py [pasta de saída]"""
import sys
base, nova = 'mini-mapa-destinos-v82', 'mini-mapa-destinos-v83'; saida = sys.argv[1] if len(sys.argv) > 1 else 'v1/mini'
s = open(f'v1/mini/{base}.js', encoding='utf8').read()
def t(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
t(" 'Carregando o mapa…':[", """ 'O mapa interativo não abriu neste aparelho.':['The interactive map did not open on this device.','El mapa interactivo no se abrió en este dispositivo.','La carte interactive ne s’est pas ouverte sur cet appareil.'],
 'Explore o Mapa da aventura':['Explore the Adventure Map','Explore el Mapa de la aventura','Explorez la Carte de l’aventure'],
 'Carregando o mapa…':[""")
t(".ds-fig-map.wmm-on>img,.dw-fig-map.wmm-on>img{display:none}\n", """.ds-fig-map.wmm-on>img,.dw-fig-map.wmm-on>img{display:none}
/* v83: a reserva que não é mapa (foto da capa) nunca aparece; no lugar, um quadro liso do tamanho do mapa e, se ele não abrir, a caixa .wmm-nao */
.wmm-espera>img,.wmm-espera>:not(.wmm) img,.wmm-falha>img,.wmm-falha>:not(.wmm) img,.wmm-falha>figcaption{display:none!important}
.wmm-espera:not(.wmm-on)::before{content:"";display:block;box-sizing:border-box;width:100%;aspect-ratio:3/2;max-height:82vh;min-height:300px;background:#0a1622;border:1px solid #1d2630}
@media (max-width:640px){.wmm-espera:not(.wmm-on)::before{aspect-ratio:4/5;max-height:78vh}}
.wmm-nao{box-sizing:border-box;padding:28px 24px;border:1px solid rgba(255,255,255,.18);border-radius:5px;background:#1a212b;text-align:center}
.wmm-nao p{margin:0 0 18px!important;font-size:17px;line-height:1.5;color:#e9ecef!important}
.wmm-nao a.wmm-ir{display:inline-flex;align-items:center;justify-content:center;min-height:44px;box-sizing:border-box;padding:8px 20px;border-radius:5px;background:#b90000!important;color:#fff!important;text-decoration:none!important;font-size:16px;font-weight:600;line-height:1.3}
.wmm-nao a.wmm-ir:hover{background:#d10000!important}.wmm-nao a.wmm-ir:focus-visible{outline:2px solid currentColor;outline-offset:3px;outline-color:#64aaff}
html[data-tema="claro"] .wmm-nao{background:#fff;border-color:#cfc8bc}html[data-tema="claro"] .wmm-nao p{color:#1a1d21!important}html[data-tema="claro"] .wmm-nao a.wmm-ir:focus-visible{outline-color:#1a1d21}
""")
t("  if(img){const pi=document.createElement('img');pi.className='wmm-poster'", "  if(img&&!fig.classList.contains('wmm-espera')){const pi=document.createElement('img');pi.className='wmm-poster'")
t("if(img&&img.alt){const sr=document.createElement('span');sr.className='wmm-sr';sr.textContent=img.alt;", "const desc=img&&(img.getAttribute('data-mapa-alt')||img.alt);if(desc){const sr=document.createElement('span');sr.className='wmm-sr';sr.textContent=desc;")
t("const kk=M.fig.querySelector('.wmm-key');if(kk) kk.remove()});\n}", "const kk=M.fig.querySelector('.wmm-key');if(kk) kk.remove();falha(M.fig,cfg)});\n}")
t("function inicia(fig){let cfg;try{cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)}catch(e){return}", """// v83: a imagem reserva é um mapa? (svg, ou "mapa"/"map" no nome; reserva-*.svg é a imagem neutra)
const ehMapa=img=>[img.getAttribute('src'),img.getAttribute('data-orig')].some(u=>{const n=String(u||'').split(/[?#]/)[0].split('/').pop();return !/^reserva-/.test(n)&&(/\\.svg$|mapa/i.test(n)||/(^|[-_.])map[-_.]/i.test(n))});
const temGL=()=>{try{const c=document.createElement('canvas'),g=c.getContext('webgl2')||c.getContext('webgl');if(!g) return false;const x=g.getExtension('WEBGL_lose_context');if(x) x.loseContext();return true}catch(e){return false}};
// v83: o mapa não abriu. Reserva que é mapa volta a aparecer; reserva que não é vira a caixa com o aviso e o botão
function falha(fig,cfg){
  fig.querySelectorAll('.wmm-sr').forEach(e=>e.remove());
  if(!fig.classList.contains('wmm-espera')||fig.querySelector('.wmm-nao')) return;
  fig.classList.remove('wmm-espera');fig.classList.add('wmm-falha');
  // o botão da própria seção vem para dentro da caixa, para não haver dois iguais
  const sec=fig.closest('section')||fig.parentNode,vz=[...sec.querySelectorAll('a[href*="adventure-map"],a[href*="mapa-da-aventura"]')].find(a=>a.matches('.dw-btn')&&!fig.contains(a));
  const d=document.createElement('div');d.className='wmm-nao';const p=document.createElement('p');p.textContent=t('O mapa interativo não abriu neste aparelho.');
  const a=document.createElement('a');a.className='wmm-ir';a.textContent=vz?vz.textContent.trim():t('Explore o Mapa da aventura');
  let h=vz?vz.getAttribute('href'):'/world/adventure-map';if(PFX&&/^\\/(world|mundo-was)\\//.test(h)) h=PFX+h;const nm=cfg&&(cfg.p||(cfg.c&&cfg.c[2]));
  if(typeof nm==='string'&&nm&&!/lugar=/.test(h)) h+=(h.includes('?')?'&':'?')+'lugar='+slug(nm);
  a.href=h;d.append(p,a);fig.insertBefore(d,fig.firstChild);
  if(vz){const c=vz.parentNode;(c.matches('.dw-btns')&&c.children.length===1?c:vz).style.display='none'}
}
FIGS.forEach(f=>{const im=f.querySelector('img');if(im&&!ehMapa(im)) f.classList.add('wmm-espera')});
function inicia(fig){let cfg;try{cfg=fig.hasAttribute('data-mm')?JSON.parse(fig.getAttribute('data-mm')):cfgDe(fig.__mmi)}catch(e){falha(fig);return}""")
t("  if(!cfg||!cfg.k||!CAMF[cfg.k]) return;\n  const M=MiniMapa(fig,cfg);", "  if(!cfg||!cfg.k||!CAMF[cfg.k]||!temGL()){falha(fig,cfg);return}\n  const M=MiniMapa(fig,cfg);")
t("montar(M)}).catch(()=>{M.box.remove();fig.classList.remove('wmm-on')})}", "montar(M)}).catch(()=>{M.box.remove();fig.classList.remove('wmm-on');falha(fig,cfg)})}")
s = f'/* {nova} (24/12/2026): = {base} + mapa reserva honesto: a foto da capa nunca aparece no lugar do mapa; se ele não abrir, caixa com aviso e botão. Gerador: ferramentas/mini/gerar_destinos_v83.py. Desfazer: voltar o rodapé para {base}.js. */\n' + s
open(f'{saida}/{nova}.js', 'w', encoding='utf8').write(s); print(f'{saida}/{nova}.js', len(s.encode()))
