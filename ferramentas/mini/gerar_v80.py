"""Gera v1/mini/mini-mapa-v80.js a partir da v78 (15/12/2026, pedido do Alberto às 18h54). A v79 (já publicada) tinha os itens 1 e 2; a v80 soma o 3.
1. "Ler na página" com o mapa em tela cheia: agora fecha a tela cheia e depois rola até o trecho
   (antes o mapa continuava aberto e a página rolava por trás).
2. "Ler na página" escolhia o primeiro parágrafo que cita o lugar, que costuma ser a abertura
   (ex.: São Bento do Sul em Mundo por Terra caía na abertura, ao lado da ficha do documentário).
   Agora prefere o primeiro parágrafo do corpo da reportagem (fora da seção de abertura #inicio
   e fora do cabeçalho); se só a abertura cita o lugar, usa a abertura.
3. Nome com sigla entre parênteses ("São Bento do Sul (SC)"): no texto da página procura também sem a sigla;
   antes só achava a frase da estreia do filme, que trazia "(SC)", e a página rolava até o documentário.
Desfazer = voltar o rodapé da página para a versão anterior.
"""
src = open('v1/mini/mini-mapa-v78.js', encoding='utf8').read()
n = 0
def troca(velho, novo):
    global src, n
    assert src.count(velho) == 1, (src.count(velho), velho[:80])
    src = src.replace(velho, novo); n += 1

# 1a. sai() aceita "não rolar de volta ao mapa" e fica acessível em M.sai
troca("const sai=()=>{M.fig.classList.remove('wmm-cheia');",
      "const sai=(ns)=>{ns=ns===1;M.fig.classList.remove('wmm-cheia');")
troca("rot();setTimeout(()=>{map.resize();try{M.fig.scrollIntoView({block:'center'})}catch(e){}},80)};",
      "rot();setTimeout(()=>{map.resize();if(!ns)try{M.fig.scrollIntoView({block:'center'})}catch(e){}},80)};M.sai=sai;")
# 1b. o botão "Ler na página" sai da tela cheia antes de rolar
troca("const ir=f.querySelector('.ir');if(ir) ir.onclick=e=>{e.preventDefault();info.alvo.scrollIntoView({behavior:'smooth',block:'center'});info.alvo.animate&&info.alvo.animate([{outline:'2px solid #b90000',outlineOffset:'6px'},{outline:'2px solid rgba(185,0,0,0)',outlineOffset:'6px'}],{duration:2600})};",
      "const ir=f.querySelector('.ir');if(ir) ir.onclick=e=>{e.preventDefault();const vai=()=>{info.alvo.scrollIntoView({behavior:'smooth',block:'center'});info.alvo.animate&&info.alvo.animate([{outline:'2px solid #b90000',outlineOffset:'6px'},{outline:'2px solid rgba(185,0,0,0)',outlineOffset:'6px'}],{duration:2600})};if(M.fig.classList.contains('wmm-cheia')&&M.sai){M.sai(1);setTimeout(vai,450)}else vai()};")
# 2. parágrafo do corpo antes do da abertura
troca("for(const p of document.querySelectorAll('section p, section figcaption, section li')){if(fora(p)) continue;const tx=p.textContent;if(!re.test(sem(tx))) continue;\n    const fr=tx.split(/(?<=[.!?])\\s+/).find(x=>re.test(sem(x)));if(fr&&fr.length>20) return {tx:fr.trim(),alvo:p}}",
      "let ab=null;const abre=el=>!!el.closest('#inicio,header,.dw-hero,.ds-hero,[class*=\"hero\"]');\n  for(const p of document.querySelectorAll('section p, section figcaption, section li')){if(fora(p)) continue;const tx=p.textContent;if(!re.test(sem(tx))) continue;\n    const fr=tx.split(/(?<=[.!?])\\s+/).find(x=>re.test(sem(x)));if(fr&&fr.length>20){const r={tx:fr.trim(),alvo:p};if(abre(p)){if(!ab) ab=r;continue}return r}}\n  if(ab) return ab;")
troca("for(const p of document.querySelectorAll('section p, section figcaption, section li')){if(fora(p)) continue;const tx=p.textContent;if(!re.test(sem(tx))) continue;\n    const fr=tx.split(/(?<=[.!?])\\s+/).find(x=>re.test(sem(x)));",
      "const n2=n.replace(/\\s*\\([^)]*\\)\\s*$/,'').trim(),re2=n2&&n2!==n&&n2.length>3?new RegExp('(^|[^a-z0-9])'+n2.replace(/[.*+?^${}()|[\\]\\\\]/g,'\\\\$&')+'($|[^a-z0-9])'):re;\n  for(const p of document.querySelectorAll('section p, section figcaption, section li')){if(fora(p)) continue;const tx=p.textContent;if(!re2.test(sem(tx))) continue;\n    const fr=tx.split(/(?<=[.!?])\\s+/).find(x=>re2.test(sem(x)));")
open('v1/mini/mini-mapa-v80.js', 'w', encoding='utf8').write(src)
print('trocas:', n)
