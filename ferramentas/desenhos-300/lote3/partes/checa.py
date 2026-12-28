import importlib,sys,re,base
for m in sys.argv[1:]: importlib.import_module(m)
L=base.L
def n(s): return len([w for w in re.split(r"\s+",s.strip()) if re.search(r"\w",w)])
bad=["—","–","obra-prima","icônic","fascinant","masterpiece","iconic","obra maestra","icónic","chef-d’œuvre","iconique"]
for x in base.OB:
    e=[]
    for l in L:
        a,b=n(x["legenda"][l]),n(x["importa"][l])
        if not 35<=a<=60: e.append(f"leg {l} {a}")
        if not 20<=b<=40: e.append(f"imp {l} {b}")
        for c in ("titulo","legenda","importa","alt","data","lugar","acervo","autor"):
            for t in bad:
                if t in x[c][l]: e.append(f"{c} {l} '{t}'")
            if "'" in x[c][l]: e.append(f"{c} {l} apostrofo reto")
    print(x["id"],"OK" if not e else e)
print(len(base.OB))
