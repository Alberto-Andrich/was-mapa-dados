const fs=require('fs');const l=fs.readFileSync(process.argv[2],'utf8').split('\n').find(x=>x.startsWith('const CFG='));
const CFG=new Function(l+';return CFG')();fs.writeFileSync('/tmp/cfg.json',JSON.stringify(CFG));
const c=Object.keys(CFG);console.log(c.length);
