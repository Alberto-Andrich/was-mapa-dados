# Teaser 3.1.8 (24/12/2026, Alberto 17h17): números redondos com + e idiomas escritos. Gera a partir da 3.1.7.
import re
R='./'
s=open(R+'v1/teaser/teaser-3.1.7.js',encoding='utf-8').read(); c=open(R+'v1/teaser/teaser-3.1.7.css',encoding='utf-8').read()
def t(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
t('[[10500,"+"','[[10500,""'); t('[457,""','[499,""'); t('[246,""','[270,""'); t('[486,""','[506,""'); t('[300,"+"','[301,""'); 
t('"idiomas","languages","idiomas","langues"],""]]','"idiomas","languages","idiomas","langues"],"","Português · English · Español · Français"]]')
t("'\"':'')+'><span>0</span><i>'+n[1]+'</i></b><span>'+esc(x(n[2]))+'</span></div>'","'\"':'')+'><span>0</span><i></i></b><span>'+esc(x(n[2]))+'</span>'+(n[4]?'<small class=\"wt-lgs\">'+n[4]+'</small>':'')+'</div>'")
# regra dos números redondos (Alberto, 24/12/2026, 17h17): mostra a centena (ou o milhar) já passada, com "+"; destinos e exploradores mostram o número exato até passar de 500 e de 300
t("function countUp(b){var n=+b.getAttribute('data-n'),s=","/* 3.1.8: números redondos. 501 → 500+; 301 → 300+; acima de 1.000, milhares. O número real continua vindo do CMS. */\nvar ALVO={destinos:500,exploradores:300};\nfunction redondo(v,k){if(v<101||(ALVO[k]&&v<=ALVO[k]))return[v,''];var p=v>1000?1000:100;return[Math.floor((v-1)/p)*p,'+']}\nfunction countUp(b){var rd=redondo(+b.getAttribute('data-n'),b.getAttribute('data-k')),n=rd[0],s=")
t("function st(ts){if(!t0)","b.querySelector('i').textContent=rd[1];\nfunction st(ts){if(!t0)")
for a,b in (("Os telefones de emergência de 239 países e territórios","Os telefones de emergência de mais de 200 países e territórios"),("Emergency numbers for 239 countries and territories","Emergency numbers for more than 200 countries and territories")): t(a,b)
s=re.sub(r'(emergencia de )239( pa)',r'\1más de 200\2',s); s=re.sub(r'(d’urgence de )239( pays)',r'\1plus de 200\2',s)
print([s[m.start()-60:m.end()+40] for m in re.finditer(r'\b(239|243|457|486|246)\b',s)])
c+='\n/* 3.1.8: os nomes dos idiomas embaixo do 4 */\n.wt-num .wt-lgs{display:block;margin-top:6px;font-size:clamp(12px,.9vw,14px);line-height:1.5;color:var(--t2)}\n'
open(R+'v1/teaser/teaser-3.1.8.js','w',encoding='utf-8').write(s); open(R+'v1/teaser/teaser-3.1.8.css','w',encoding='utf-8').write(c)
for p in('head','footer'):
    h=open(R+f'ferramentas/teaser/{p}-3.1.7.html',encoding='utf-8').read(); open(R+f'ferramentas/teaser/{p}-3.1.8.html','w',encoding='utf-8').write(h.replace('3.1.7','3.1.8'))
