"""python3 -B gerar-mapa-v2.py : v1/mini/mini-mapa-aventureiros-v1.js -> v2 (só o código que põe o mapa de borda a borda no celular). Para se algum trecho não bater. Não toca na v1."""
import base64, hashlib
V = '/home/claude/was-mapa-dados/v1/mini/mini-mapa-aventureiros-'
t = open(V + 'v1.js', encoding='utf-8').read()
def tr(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:90]); t = t.replace(a, b)
tr("vw>600){box.style.marginLeft='';box.style.width='';box.classList.remove('wmm-sangra');lado(box);return}",
   "vw>600){box.style.marginLeft=box.style.marginRight='';box.style.width='';box.classList.remove('wmm-sangra');lado(box);return}")
tr("const l=Math.round(fig.getBoundingClientRect().left);box.style.marginLeft=(-l)+'px';box.style.width=vw+'px';box.classList.add('wmm-sangra');lado(box)};",
   "/* aventureiros-v2: antes de medir, zera a largura do mapa e da ficha (com largura automática, a altura mínima de 300 px já pede 450); a margem direita negativa compensa a largura, para o mapa largo não esticar a coluna (o texto perdia a margem) */\n"
   "    const fw=box.__fw;[box,fw].forEach(e=>{if(e){e.style.marginLeft=e.style.marginRight='';e.style.width='0px'}});\n"
   "    const r=fig.getBoundingClientRect(),l=Math.round(r.left);box.style.marginLeft=(-l)+'px';box.style.width=vw+'px';box.style.marginRight=(l+r.width-vw)+'px';box.classList.add('wmm-sangra');lado(box)};")
tr("fw.style.marginLeft=sg?box.style.marginLeft:'';fw.style.width=sg?box.style.width:''}",
   "fw.style.marginLeft=sg?box.style.marginLeft:'';fw.style.marginRight=sg?box.style.marginRight:'';fw.style.width=sg?box.style.width:''}")
tr("montar(M)}).catch(()=>{M.box.remove();fig.classList.remove('wmm-on')})}",
   "montar(M)}).catch(()=>{M.box.remove();if(M.box.__fw) M.box.__fw.remove();fig.classList.remove('wmm-on')})}")
t = ("/* mini-mapa-aventureiros-v2 (26/12/2026): SÓ para o modelo Aventureiros. = v1 + conserto do celular (até 600 px): quando o mapa carregava, esticava a coluna do perfil e todo o texto, a Linha do tempo e as fotos colavam nas bordas. "
     "E, se o mapa não carregar, a faixa escura vazia da ficha também sai. Dados iguais. Gerador e guia: ferramentas/perfil-livros-2026-12-26/ (gerar-mapa-v2.py, LEIA-106.md). Desfazer: voltar o rodapé do modelo para mini-mapa-aventureiros-v1.js. */\n") + t
open(V + 'v2.js', 'w', encoding='utf-8').write(t)
print('sha384-' + base64.b64encode(hashlib.sha384(t.encode()).digest()).decode())
