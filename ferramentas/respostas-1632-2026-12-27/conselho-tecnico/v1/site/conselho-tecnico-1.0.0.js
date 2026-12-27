/* WAS conselho-tecnico 1.0.0 (27/12/2026; o Alberto disse SIM às 16h32): mostra o Conselho Técnico em Quem somos, logo depois do Conselho honorário, nas 4 línguas.
   Ele só existia no bloco antigo e escondido da página. Este script copia o desenho dos quadros do Conselho honorário (mesmas classes, mesmos temas) e acrescenta o atalho no topo.
   Os nomes saem de ferramentas/respostas-1632-2026-12-27/conselho-tecnico/gerar.py. Nunca editar: fazer versão nova. Desfazer: tirar a linha deste script da página. */
(function(){
var d=document;if(window.__wasConsTec)return;window.__wasConsTec=1;
var L={pt:0,en:1,es:2,fr:3}[(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[0,'pt'])[1]];
var T=['Conselho Técnico','Technical Council','Consejo Técnico','Conseil technique'][L];
var D=[["Aeroespacial","Aerospace","Aeroespacial","Aérospatial","Marcos Palhares"],["Audiovisual","Audiovisual","Audiovisual","Audiovisuel","Alberto Andrich, Alexandre Socci, Celso Cavallini, Cristian Dimitrius, Kai Niedermair, Lucas Euler, Sanner Moraes"],["Base jump","BASE jumping","Salto BASE","Base jump","Luiza Ferrari"],["Canoagem","Canoeing and kayaking","Piragüismo","Canoë-kayak","Alexandre Socci, Fernando Barros, Rodrigo Mindé, Tania Brotto"],["Canionismo","Canyoning","Barranquismo","Canyoning","Bruno Vargas, Kelson Rodrigues, Sanner Moraes"],["Cicloturismo","Bicycle touring","Cicloturismo","Cyclotourisme","Arthur Simões, Israel Coifman"],["Clima","Climate","Clima","Climat","Milton Nogueira"],["Comunicação","Communications","Comunicación","Communication","Breno Takahashi, Marcella Montenegro"],["Editorial","Editorial","Editorial","Éditorial","Alberto Andrich, Fred Furtado, Marcella Montenegro, Marlon Macarini"],["Escalada em rocha e indoor","Rock and indoor climbing","Escalada en roca e indoor","Escalade en falaise et en salle","Ale Dupont, Gean Ouriques, Mike O’Shea, Pati Antunes, Silvio Martins"],["Espeleologia","Caving","Espeleología","Spéléologie","Ale Dupont, Alexandre Lobo, Rafael Balestieri"],["Expedições","Expeditions","Expediciones","Expéditions","Alberto Andrich, Ale Dupont, Alexandre Socci, Celso Cavallini, Israel Coifman, Marco Brotto, Mike O’Shea, Ronaldo Alves do Nascimento"],["Fotografia e cinematografia","Photography and cinematography","Fotografía y cinematografía","Photographie et image de film","Alberto Andrich, Alexandre Socci, Celso Cavallini, Cristian Dimitrius, Daniel Rosa, Henrique Mourão, Marcio Lisa, Marco Brotto, Pedro Paulo Cunha, Valter Patrial"],["Inclusão","Inclusion","Inclusión","Inclusion","Adriana Berti, Alberto Andrich, Alexandre Socci, Baruc Venditto, Junior Zamariolli, Marcella Montenegro, Marianna Menato, Ronaldo Alves do Nascimento, Tania Brotto, Vicente Albanez"],["Marketing","Marketing","Marketing","Marketing","Carol Oliveira, Freddy Duclerc, Luiz Trivelatto, Sandro Abreu"],["Medicina de aventura","Adventure medicine","Medicina de aventura","Médecine d’aventure","Coronel Teixeira, Ivan Zornoff, Lemuel Araújo, Maria Fernanda May, Walbert Alcoforado"],["Mergulho","Diving","Buceo","Plongée","Ale Dupont, Alexandre Socci, Allan Piccinin, Alvanir “Jornada” Oliveira, Carolina Schrappe, João Paulo “Johnny” Pavani, Karol Meyer, Pedro Paulo Cunha"],["Montanhismo","Mountaineering","Montañismo","Alpinisme","Ale Dupont, Gean Ouriques, Julianu Lorne, Mike O’Shea, Pati Antunes, Pedro Hauck, Sabrina Paschoal, Silvio Martins"],["Náutica","Boating","Náutica","Nautisme","Guilherme Kodja"],["Parapente","Paragliding","Parapente","Parapente","Junior Zamariolli, Roy Rudnick"],["Paraquedismo","Skydiving","Paracaidismo","Parachutisme","Luiza Ferrari, Roy Rudnick, Tiago Santa Ritta"],["Rafting","Rafting","Rafting","Rafting","Alexandre Socci, Fernando Barros, Rodrigo Mindé, Tania Brotto"],["Rapel","Abseiling","Rápel","Rappel","Coronel Teixeira, Iversen Boscoli, Kelson Rodrigues"],["Busca e resgate","Search and rescue","Búsqueda y rescate","Recherche et sauvetage","Emanoel Carvalho, Ivan Zornoff, Iversen Boscoli, Kelson Rodrigues, Lemuel Araújo, Marcio Prates, Maria Fernanda May, Puanã Queiroz, Walbert Alcoforado, Vitor Braga"],["Seguros","Insurance","Seguros","Assurances","José Caldeira"],["Sobrevivência","Survival","Supervivencia","Survie","Celso Cavallini, Coronel Leite, Coronel Teixeira, Reinaldo Figueiredo"],["Sustentabilidade","Sustainability","Sostenibilidad","Développement durable","Marianna Menato, Milton Nogueira, Simão Felipe"],["Trekking e caminhada","Trekking and hiking","Trekking y senderismo","Trek et randonnée","Julianu Lorne, Priscilla Suelen, Reinaldo Figueiredo"],["Turismo","Tourism","Turismo","Tourisme","Jaime Rios, Pamela Salinas, Romina Cultrera, Stella Kleinrath"],["Vela","Sailing","Vela","Voile","Beto Pandiani, Igor Bely"]];
var LEAD=[[/o conselho honorário e os embaixadores/,'o conselho honorário, o conselho técnico e os embaixadores'],[/the honorary council and the ambassadors/,'the honorary council, the technical council and the ambassadors'],[/el consejo honorario y los embajadores/,'el consejo honorario, el consejo técnico y los embajadores'],[/le Conseil d.honneur et les ambassadeurs/,'le Conseil d’honneur, le Conseil technique et les ambassadeurs']][L];
var H=/^(conselho honorário|honorary council|consejo honorario|conseil d.honneur)$/i;
function visivel(e){for(;e&&e!==d.documentElement;e=e.parentElement)if(getComputedStyle(e).display==='none')return false;return true}
function monta(){
 var feitos=0;
 [].forEach.call(d.querySelectorAll('h2.dw-h2'),function(h){
  if(!H.test(h.textContent.trim()))return;
  var s=h;while(s&&!s.querySelector('.eq-names'))s=s.parentElement; /* menor caixa com o título e os nomes */
  var c=h.closest('section');if(c&&c.contains(s))s=c;
  if(!s||s===d.body||s.querySelectorAll('h2.dw-h2').length>1)return;
  var n=s.cloneNode(true),t=n.querySelector('.eq-place,.eq-item-t');if(!t)return;
  var it=t.parentElement,li=it.parentElement;
  if(!it.querySelector('.eq-names'))return;
  [].slice.call(it.querySelectorAll('.eq-role')).forEach(function(x){x.parentNode.removeChild(x)});
  var ps=it.querySelectorAll('.eq-names');for(var i=ps.length-1;i>0;i--)ps[i].parentNode.removeChild(ps[i]);
  [].slice.call(li.children).forEach(function(x){if(x!==it&&x.querySelector('.eq-names'))li.removeChild(x)});
  D.forEach(function(a){var q=it.cloneNode(true);q.querySelector('.eq-place,.eq-item-t').textContent=a[L];q.querySelector('.eq-names').textContent=a[4];li.insertBefore(q,it)});
  li.removeChild(it);
  n.querySelector('h2.dw-h2').textContent=T;
  n.removeAttribute('id');[].forEach.call(n.querySelectorAll('[id]'),function(x){x.removeAttribute('id')});
  n.classList.add('was-ct');s.parentNode.insertBefore(n,s.nextSibling);feitos++;
 });
 if(!feitos)return;
 var cs=[].slice.call(d.querySelectorAll('.was-ct')),v=cs.filter(visivel)[0]||cs[0];v.id='conselho-tecnico';
 var a=d.querySelector('.dw-nav-a[href="#conselho"]');
 if(a){var b=a.cloneNode(true);b.removeAttribute('id');b.setAttribute('href','#conselho-tecnico');b.textContent=T;a.parentNode.insertBefore(b,a.nextSibling)}
 var p=d.querySelector('.dw-lead');if(p&&!p.children.length&&LEAD[0].test(p.textContent))p.textContent=p.textContent.replace(LEAD[0],LEAD[1]);
 if(location.hash==='#conselho-tecnico')v.scrollIntoView();
}
if(d.readyState==='loading')d.addEventListener('DOMContentLoaded',monta);else monta();
})();
