"""mini-mapa-destinos-v86 -> v87: dicionário pt -> en/es/fr aplicado só na hora de desenhar. Uso: python3 gerar_v87.py (lê dicionario.json)."""
import json,os,hashlib,base64
A=os.path.dirname(os.path.abspath(__file__));R=os.path.join(A,'..','..')
s=open(R+'/v1/mini/mini-mapa-destinos-v86.js',encoding='utf8').read()
D=json.load(open(A+'/dicionario.json'))
def t(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
s="/* mini-mapa-destinos-v87 (26/12/2026): = mini-mapa-destinos-v86 + (1) dicionário único DX: nome de ponto, rota, rótulo e legenda que ainda estava em português sai em en, es ou fr na hora de desenhar (o português não muda; nome próprio fica); (2) em en, es e fr o mapa estático antigo (.svg com texto em português) não aparece mais antes do mapa nem no lugar dele. Gerador: ferramentas/mapas-linguas-2026-12-26/gerar_v87.py. Desfazer: voltar para mini-mapa-destinos-v86.js. */\n"+s
# 1. dicionário e lo()
t("const lo=v=>v&&typeof v==='object'&&!Array.isArray(v)?(v[L]||v.pt||''):(v||'');",
"// v87: texto que veio só em português: [en, es, fr], 0 = igual ao português. 'guia#texto' vale só naquele guia\nconst DX="+json.dumps(D,ensure_ascii=False,separators=(',',':'))+";\n"
"const LI=['en','es','fr'].indexOf(L),dx=s=>{if(LI<0||typeof s!=='string') return s;const k=s.trim(),h=o=>Object.prototype.hasOwnProperty.call(DX,o)?DX[o]:null,r=h(PSLUG+'#'+k)||h(k);return r&&r[LI]||s};\n"
"const lo=v=>{if(v&&typeof v==='object'&&!Array.isArray(v)){const x=v[L]||v.pt||'';return x===v.pt?dx(x):x}return dx(v||'')};")
# 2. camadas: o que os dicionários dados-v4 e i18n das cavernas não têm (continentes, Antártida)
t("const v=tt[x.trim()];return v||x}return x}","const v=tt[x.trim()];return v||dx(x)}return x}")
# 3. nome do lugar da página sem ponto na camada
t("S.pts.push({d:{n:cfg.c[2]||'',x:cfg.c[0],y:cfg.c[1]}","S.pts.push({d:{n:lo(cfg.c[2]),x:cfg.c[0],y:cfg.c[1]}")
# 4. mapa estático em português fora do pt
t("FIGS.forEach(f=>{const im=f.querySelector('img');if(im&&!ehMapa(im)) f.classList.add('wmm-espera')});",
"// v87: em en, es e fr o .svg antigo tem os textos em português; vale a mesma regra da foto (quadro liso e, sem mapa, a caixa com o botão). Arquivo com a língua no nome (-en.svg) continua\n"
"const svgPt=img=>L!=='pt'&&[img.getAttribute('src'),img.getAttribute('data-orig')].some(u=>{const n=String(u||'').split(/[?#]/)[0];return /\\.svg$/i.test(n)&&!n.toLowerCase().endsWith('-'+L+'.svg')});\n"
"FIGS.forEach(f=>{const im=f.querySelector('img');if(im&&(!ehMapa(im)||svgPt(im))) f.classList.add('wmm-espera')});")
os.makedirs(A+'/v1/mini',exist_ok=True)
o=A+'/v1/mini/mini-mapa-destinos-v87.js';b=s.encode();open(o,'wb').write(b)
print(len(b),'sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode())
