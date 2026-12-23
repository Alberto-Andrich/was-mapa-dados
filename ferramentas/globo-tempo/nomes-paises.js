const W=require('world-countries');const fs=require('fs');
const LG=['pt-BR','en','es','fr'],D=LG.map(l=>new Intl.DisplayNames([l],{type:'region'}));
const fix={US:[-100,39.5],CA:[-105,58],RU:[96,62],CL:[-70.6,-28],NO:[9.2,61.2],PT:[-8,39.6],ID:[114,-1],MY:[102.2,4.2],JP:[138.2,36.4],NZ:[171,-43.6],FR:[2.4,46.8],HR:[16.2,45.3],VN:[108,14.2],AU:[134,-25],GB:[-1.8,53],IT:[12.3,43],GR:[22,39.3],DK:[9.2,56],SE:[15,62],FI:[26.5,63.5],PH:[122.5,12.5],EC:[-78.5,-1.5],MZ:[37.5,-14],SO:[46,5.5],CG:[15.4,0.8],CD:[23.5,-3],BR:[-52,-10],AR:[-65,-35],PE:[-75,-9.5],TH:[101.2,15.8],MM:[96,21.5],LA:[103,19.3],KH:[105,12.6],IL:[34.9,31.4],PS:[35.25,31.95],KI:[-157.4,1.9],FJ:[178,-17.8],TZ:[34.8,-6.3],PG:[143.6,-6.4],SB:[160,-9.4],BA:[17.8,44.2]};
const out=[];
for(const c of W){ if(!(c.unMember||['VA','PS'].includes(c.cca2)))continue;
 const a=c.area; const z=a>2.4e6?1.2:a>9e5?1.8:a>3.5e5?2.4:a>1e5?3:a>2.5e4?3.7:a>3000?4.5:5;
 let n=D.map(d=>d.of(c.cca2).replace(/ \(.*\)$/,'')); if(c.cca2==='CG')n=['República do Congo','Republic of the Congo','República del Congo','République du Congo']; if(c.cca2==='CD')n=['Rep. Dem. do Congo','DR Congo','Rep. Dem. del Congo','RD Congo']; if(c.cca2==='PS')n=['Palestina','Palestine','Palestina','Palestine'];if(c.cca2==='CZ')n[0]='República Tcheca';
 const p=fix[c.cca2]||[c.latlng[1],c.latlng[0]];
 out.push({c:c.cca2,k:'p',z,p,n,a});}
out.sort((x,y)=>y.a-x.a);out.forEach((o,i)=>{o.s=i;delete o.a});
const C=[[[-101,47],['América do Norte','North America','América del Norte','Amérique du Nord']],[[-60,-16],['América do Sul','South America','América del Sur','Amérique du Sud']],[[18,51],['Europa','Europe','Europa','Europe']],[[19,9],['África','Africa','África','Afrique']],[[90,46],['Ásia','Asia','Asia','Asie']],[[150,-14],['Oceania','Oceania','Oceanía','Océanie']],[[30,-81],['Antártica','Antarctica','Antártida','Antarctique']]];
C.forEach((x,i)=>out.push({k:'c',z:0,p:x[0],n:x[1],s:i}));
console.log(out.length, out.slice(0,200).map(o=>o.c+' '+o.n[0]).join(', '));
fs.writeFileSync('/home/claude/was-mapa-dados/v1/globo-tempo/nomes-paises-1.json',JSON.stringify(out));
// v2: oceanos para o globo visto de longe (o mapa só os mostra a partir do zoom 1,2)
const O=[[[-38,30],['Atlântico Norte','North Atlantic','Atlántico Norte','Atlantique Nord']],[[-15,-28],['Atlântico Sul','South Atlantic','Atlántico Sur','Atlantique Sud']],[[-155,27],['Pacífico Norte','North Pacific','Pacífico Norte','Pacifique Nord']],[[-125,-30],['Pacífico Sul','South Pacific','Pacífico Sur','Pacifique Sud']],[[78,-20],['Oceano Índico','Indian Ocean','Océano Índico','Océan Indien']],[[-150,80],['Oceano Ártico','Arctic Ocean','Océano Ártico','Océan Arctique']],[[90,-61],['Oceano Antártico','Southern Ocean','Océano Antártico','Océan Austral']]];
O.forEach((x,i)=>out.push({k:'o',z:0,p:x[0],n:x[1],s:i}));
fs.writeFileSync('/home/claude/was-mapa-dados/v1/globo-tempo/nomes-paises-2.json',JSON.stringify(out));
