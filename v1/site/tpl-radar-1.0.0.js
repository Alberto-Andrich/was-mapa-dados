/* WAS tpl-radar 1.0.0 (21/12/2026, chat 70): código que ficava escrito no footer do modelo Radar (código de página do modelo), agora no Worker para cada página ficar mais leve. Conteúdo igual. Nunca editar: fazer versão nova. Desfazer: colar de volta backup-webflow/html-leve-2026-12-21/modelos/.
 * Histórico (comentários que estavam no código):
 * v2.1 04/12/2026: francês em /fr e datas de dezembro em PT/ES. Radar WAS: selo Em alta / Em baixa, intensidade, ritmo e datas (lê os campos do CMS nos atributos data-* do Corpo)
 */
(function(){
 var el=document.querySelector('[data-sinal]');if(!el)return;
 var p=location.pathname,L=/^\/en(\/|$)/.test(p)?1:/^\/es(\/|$)/.test(p)?2:/^\/fr(\/|$)/.test(p)?3:0;
 var n=function(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');};
 var s=n(el.getAttribute('data-sinal')),i=n(el.getAttribute('data-intensidade')),r=n(el.getAttribute('data-ritmo'));
 var S=s.indexOf('posit')==0?['▲',['Em alta','Rising','En alza','En hausse'],'#3ecf8e']:s.indexOf('negat')==0?['▼',['Em baixa','Falling','En baja','En baisse'],'#ff6b5e']:['●',['Neutro','Neutral','Neutro','Neutre'],'#b9c2cc'];
 var I=i.indexOf('alta')==0?3:i.indexOf('baixa')==0?1:2;
 var IN=[['baixa','low','baja','faible'],['média','medium','media','moyenne'],['alta','high','alta','forte']][I-1][L];
 var R=r.indexOf('diar')==0?['Atualização diária','Updated daily','Actualización diaria','Mise à jour quotidienne']:r.indexOf('seman')==0?['Atualização semanal','Updated weekly','Actualización semanal','Mise à jour hebdomadaire']:r.indexOf('mens')==0?['Atualização mensal','Updated monthly','Actualización mensual','Mise à jour mensuelle']:['Arquivado','Archived','Archivado','Archivé'];
 var M=[['janeiro','fevereiro','março','abril','maio','junho','julho','agosto','setembro','outubro','novembro','dezembro'],['January','February','March','April','May','June','July','August','September','October','November','December'],['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'],['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre']];
 function d(a){var v=el.getAttribute(a);if(!v)return '';var t=new Date(v);if(isNaN(t)||!/^\d/.test(v)){var w=n(v);[0,2,3].forEach(function(l){M[l].forEach(function(m,x){w=w.replace(new RegExp('\\b'+n(m)+'\\b'),M[1][x]);});});var t2=new Date(w);if(!isNaN(t2))t=new Date(Date.UTC(t2.getFullYear(),t2.getMonth(),t2.getDate()));}if(isNaN(t))return v;var dd=t.getUTCDate(),mm=t.getUTCMonth(),yy=t.getUTCFullYear();return L==1?dd+' '+M[1][mm]+' '+yy:L==3?(dd==1?'1er':dd)+' '+M[3][mm]+' '+yy:dd+' de '+M[L][mm]+' de '+yy;}
 el.querySelectorAll('.rd-selo,.rd-datas').forEach(function(x){x.remove();});
 el.querySelectorAll('#inicio p.dw-small').forEach(function(x){if(/^(Atualizado em|Updated|Actualizado el|Mis à jour le) /.test(x.textContent.trim()))x.remove();});
 var k=el.querySelector('.dw-kicker');if(!k)return;
 var b='';for(var j=0;j<3;j++)b+='<span class="rd-bar" style="height:'+(6+4*j)+'px'+(j<I?';background:'+S[2]:'')+'"></span>';
 var box=document.createElement('div');box.className='rd-selo';box.setAttribute('data-s',s);
 box.innerHTML='<span class="rd-chip" style="color:'+S[2]+'"><span aria-hidden="true">'+S[0]+'</span>'+S[1][L]+'</span><span class="rd-int">'+b+'<span>'+['Intensidade','Intensity','Intensidad','Intensité'][L]+' '+IN+'</span></span><span class="rd-rit">'+R[L]+'</span>';
 var pd=document.createElement('p');pd.className='dw-small rd-datas';
 var pu=d('data-pub'),at=d('data-atu');
 pd.textContent=(pu?['Publicado em','Published','Publicado el','Publié le'][L]+' '+pu:'')+(pu&&at?' · ':'')+(at?['Atualizado em','Updated','Actualizado el','Mis à jour le'][L]+' '+at:'');
 k.after(box,pd);
})();
